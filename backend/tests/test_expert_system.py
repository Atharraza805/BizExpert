"""Automated tests for BizExpert Expert System"""

import pytest
import json
import sys, os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app import create_app, db
from app.models import KnowledgeRule, RuleCondition, User, Organization


@pytest.fixture(scope='session')
def app():
    _app = create_app({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
        'JWT_SECRET_KEY': 'test-secret',
    })

    with _app.app_context():
        db.create_all()
        _seed_test_data()
        yield _app
        db.drop_all()


def _seed_test_data():
    """Seed minimal test data."""
    org = Organization(name='Test Org', industry='Testing', size='small')
    db.session.add(org)
    db.session.flush()

    admin = User(username='testadmin', email='admin@test.com',
                 full_name='Test Admin', role='admin', organization_id=org.id)
    admin.set_password('Admin@1234')
    db.session.add(admin)

    # INV01 rule
    rule = KnowledgeRule(
        rule_id='INV01', rule_name='Low Stock Alert', module='inventory',
        description='Stock below minimum', is_active=True,
        recommendation='Restock immediately.',
        explanation_template='Current stock {current_stock} < min {min_stock}.',
        priority='high', risk_level='high',
    )
    db.session.add(rule)
    db.session.flush()
    db.session.add(RuleCondition(rule_id_fk=rule.id, field_name='stock_deficit',
                                  operator='gt', value=0, logical_op='AND', sequence=0))

    # FIN01 rule
    r2 = KnowledgeRule(
        rule_id='FIN01', rule_name='Financial Loss', module='financial',
        description='Loss detected', is_active=True,
        recommendation='Cut costs.',
        explanation_template='Net profit {net_profit}.',
        priority='critical', risk_level='critical',
    )
    db.session.add(r2)
    db.session.flush()
    db.session.add(RuleCondition(rule_id_fk=r2.id, field_name='is_in_loss',
                                  operator='gt', value=0, logical_op='AND', sequence=0))

    db.session.commit()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def auth_header(client):
    res = client.post('/api/auth/login', json={
        'username': 'testadmin', 'password': 'Admin@1234'
    })
    token = res.get_json()['access_token']
    return {'Authorization': f'Bearer {token}'}


# ── Inference Engine Tests ──

class TestInferenceEngine:

    def test_low_stock_rule_fires(self, app):
        with app.app_context():
            from app.expert.inference_engine import InferenceEngine
            engine = InferenceEngine('inventory')
            # stock_deficit > 0 means current < min
            facts = {'stock_deficit': 30, 'current_stock': 20, 'min_stock': 50}
            fired = engine.run(facts)
            assert any(r['rule_id'] == 'INV01' for r in fired)

    def test_low_stock_rule_does_not_fire_when_adequate(self, app):
        with app.app_context():
            from app.expert.inference_engine import InferenceEngine
            engine = InferenceEngine('inventory')
            facts = {'stock_deficit': 0, 'current_stock': 80, 'min_stock': 50}
            fired = engine.run(facts)
            assert not any(r['rule_id'] == 'INV01' for r in fired)

    def test_financial_loss_rule_fires(self, app):
        with app.app_context():
            from app.expert.inference_engine import InferenceEngine
            engine = InferenceEngine('financial')
            facts = {'is_in_loss': 1, 'net_profit': -20000}
            fired = engine.run(facts)
            assert any(r['rule_id'] == 'FIN01' for r in fired)

    def test_inactive_rule_not_executed(self, app):
        with app.app_context():
            rule = KnowledgeRule.query.filter_by(rule_id='INV01').first()
            rule.is_active = False
            db.session.commit()

            from app.expert.inference_engine import InferenceEngine
            engine = InferenceEngine('inventory')
            facts = {'stock_deficit': 100}
            fired = engine.run(facts)
            assert not any(r['rule_id'] == 'INV01' for r in fired)

            rule.is_active = True
            db.session.commit()

    def test_and_condition_evaluation(self, app):
        with app.app_context():
            from app.expert.inference_engine import evaluate_condition, evaluate_rule
            rule = KnowledgeRule.query.filter_by(rule_id='INV01').first()
            # single condition gt 0: stock_deficit=5 → True
            facts = {'stock_deficit': 5}
            result = evaluate_rule(rule, facts)
            assert result is True

    def test_zero_value_safe_handling(self, app):
        with app.app_context():
            from app.expert.financial_module import analyze_financial
            result = analyze_financial({
                'monthly_revenue': 0,
                'monthly_expenses': 0,
                'operating_costs': 0,
                'outstanding_payments': 0,
                'prev_revenue': 0,
                'prev_expenses': 0,
            })
            assert 'recommendations' in result
            assert result['calculated_data']['net_profit'] == 0.0


# ── Inventory Module Tests ──

class TestInventoryModule:

    def test_low_stock_detected(self, app):
        with app.app_context():
            from app.expert.inventory_module import analyze_inventory
            result = analyze_inventory({
                'current_stock': 20, 'min_stock': 50, 'max_stock': 200,
                'monthly_sales': 80, 'avg_daily_demand': 3,
            })
            assert result['calculated_data']['stock_deficit'] == 30
            assert any(r['rule_id'] == 'INV01' for r in result['fired_rules'])

    def test_overstock_detected(self, app):
        with app.app_context():
            from app.expert.inventory_module import analyze_inventory
            result = analyze_inventory({
                'current_stock': 300, 'min_stock': 50, 'max_stock': 200,
                'monthly_sales': 10, 'avg_daily_demand': 0.5,
            })
            assert result['calculated_data']['stock_surplus'] == 100

    def test_expiry_warning(self, app):
        with app.app_context():
            from app.expert.inventory_module import analyze_inventory
            from datetime import date, timedelta
            exp_date = (date.today() + timedelta(days=10)).isoformat()
            result = analyze_inventory({
                'current_stock': 100, 'min_stock': 20, 'max_stock': 200,
                'monthly_sales': 50, 'avg_daily_demand': 2,
                'expiry_date': exp_date,
            })
            assert result['calculated_data']['days_to_expiry'] == 10

    def test_days_of_stock_calculation(self, app):
        with app.app_context():
            from app.expert.inventory_module import analyze_inventory
            result = analyze_inventory({
                'current_stock': 60, 'min_stock': 10, 'max_stock': 100,
                'monthly_sales': 60, 'avg_daily_demand': 2,
            })
            assert result['calculated_data']['days_of_stock'] == 30.0


# ── Financial Module Tests ──

class TestFinancialModule:

    def test_net_profit_calculation(self, app):
        with app.app_context():
            from app.expert.financial_module import analyze_financial
            result = analyze_financial({
                'monthly_revenue': 100000, 'monthly_expenses': 70000,
                'operating_costs': 20000, 'outstanding_payments': 5000,
                'prev_revenue': 90000, 'prev_expenses': 65000,
            })
            assert result['calculated_data']['net_profit'] == 30000

    def test_profit_margin_calculation(self, app):
        with app.app_context():
            from app.expert.financial_module import analyze_financial
            result = analyze_financial({
                'monthly_revenue': 100000, 'monthly_expenses': 80000,
                'operating_costs': 10000, 'outstanding_payments': 0,
                'prev_revenue': 100000, 'prev_expenses': 80000,
            })
            assert result['calculated_data']['profit_margin'] == 20.0

    def test_revenue_growth_calculation(self, app):
        with app.app_context():
            from app.expert.financial_module import analyze_financial
            result = analyze_financial({
                'monthly_revenue': 110000, 'monthly_expenses': 80000,
                'prev_revenue': 100000, 'prev_expenses': 80000,
                'operating_costs': 0, 'outstanding_payments': 0,
            })
            assert abs(result['calculated_data']['revenue_growth'] - 10.0) < 0.01

    def test_financial_loss_triggers_rule(self, app):
        with app.app_context():
            from app.expert.financial_module import analyze_financial
            result = analyze_financial({
                'monthly_revenue': 50000, 'monthly_expenses': 80000,
                'operating_costs': 10000, 'outstanding_payments': 0,
                'prev_revenue': 50000, 'prev_expenses': 70000,
            })
            assert any(r['rule_id'] == 'FIN01' for r in result['fired_rules'])


# ── Authentication Tests ──

class TestAuth:

    def test_login_success(self, client):
        res = client.post('/api/auth/login', json={
            'username': 'testadmin', 'password': 'Admin@1234'
        })
        assert res.status_code == 200
        data = res.get_json()
        assert 'access_token' in data

    def test_login_wrong_password(self, client):
        res = client.post('/api/auth/login', json={
            'username': 'testadmin', 'password': 'wrongpassword'
        })
        assert res.status_code == 401

    def test_protected_route_without_token(self, client):
        res = client.get('/api/knowledge-base/')
        assert res.status_code == 401

    def test_protected_route_with_token(self, client, auth_header):
        res = client.get('/api/knowledge-base/', headers=auth_header)
        assert res.status_code == 200


# ── Knowledge Base Tests ──

class TestKnowledgeBase:

    def test_list_rules(self, client, auth_header):
        res = client.get('/api/knowledge-base/', headers=auth_header)
        assert res.status_code == 200
        data = res.get_json()
        assert 'items' in data
        assert len(data['items']) >= 2

    def test_filter_by_module(self, client, auth_header):
        res = client.get('/api/knowledge-base/?module=inventory', headers=auth_header)
        assert res.status_code == 200
        data = res.get_json()
        for item in data['items']:
            assert item['module'] == 'inventory'

    def test_toggle_rule(self, client, auth_header):
        # Get the first inventory rule id
        res = client.get('/api/knowledge-base/?module=inventory', headers=auth_header)
        rule_id = res.get_json()['items'][0]['id']

        # Toggle
        res = client.post(f'/api/knowledge-base/{rule_id}/toggle', headers=auth_header)
        assert res.status_code == 200
        toggled = res.get_json()['rule']['is_active']

        # Toggle back
        client.post(f'/api/knowledge-base/{rule_id}/toggle', headers=auth_header)

