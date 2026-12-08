"""Dashboard KPI and chart data routes"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt
from app import db
from app.models import (AnalysisHistory, Recommendation, Notification,
                        Inventory, FinancialRecord, SalesRecord, Employee, RiskAssessment)
from sqlalchemy import func

dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/kpis', methods=['GET'])
@jwt_required()
def kpis():
    claims = get_jwt()
    org_id = request.args.get('org_id') or claims.get('org_id')

    def fq(Model):
        q = db.session.query(func.count(Model.id))
        if org_id and hasattr(Model, 'organization_id'):
            q = q.filter(Model.organization_id == int(org_id))
        return q.scalar() or 0

    # Analysis counts
    total_analyses = fq(AnalysisHistory)

    # Active problems: analyses with risk_level in high/critical (last 30 days)
    active_problems_q = AnalysisHistory.query.filter(
        AnalysisHistory.risk_level.in_(['high', 'critical'])
    )
    if org_id:
        active_problems_q = active_problems_q.filter_by(organization_id=int(org_id))
    active_problems = active_problems_q.count()

    # Recommendations
    total_recs = fq(Recommendation)

    # Inventory alerts: products below min_stock
    inv_alerts = 0
    if org_id:
        inv_alerts = db.session.query(func.count(Inventory.id)).filter(
            Inventory.organization_id == int(org_id),
            Inventory.current_stock < Inventory.min_stock
        ).scalar() or 0

    # Financial alerts: analyses in financial module with risk high/critical
    fin_alerts_q = AnalysisHistory.query.filter_by(module='financial').filter(
        AnalysisHistory.risk_level.in_(['high', 'critical'])
    )
    if org_id:
        fin_alerts_q = fin_alerts_q.filter_by(organization_id=int(org_id))
    fin_alerts = fin_alerts_q.count()

    # High/critical risk count
    risk_q = RiskAssessment.query.filter(RiskAssessment.classification.in_(['high', 'critical']))
    if org_id:
        risk_q = risk_q.filter_by(organization_id=int(org_id))
    high_risk = risk_q.count()

    return jsonify({
        'total_analyses': total_analyses,
        'active_problems': active_problems,
        'high_risk_situations': high_risk,
        'recommendations_generated': total_recs,
        'inventory_alerts': inv_alerts,
        'financial_alerts': fin_alerts,
    }), 200


@dashboard_bp.route('/charts', methods=['GET'])
@jwt_required()
def charts():
    claims = get_jwt()
    org_id = request.args.get('org_id') or claims.get('org_id')

    # Monthly sales trend (last 6 months from sales_records)
    sales_q = SalesRecord.query
    if org_id:
        sales_q = sales_q.filter_by(organization_id=int(org_id))
    sales_records = sales_q.order_by(
        SalesRecord.period_year, SalesRecord.period_month
    ).limit(12).all()

    sales_trend = [
        {
            'month': f"{r.period_year}-{r.period_month:02d}",
            'sales': r.current_sales,
            'marketing': r.marketing_expenses,
        }
        for r in sales_records
    ]

    # Revenue vs Expenses (last 6 months)
    fin_q = FinancialRecord.query
    if org_id:
        fin_q = fin_q.filter_by(organization_id=int(org_id))
    fin_records = fin_q.order_by(
        FinancialRecord.period_year, FinancialRecord.period_month
    ).limit(12).all()

    rev_vs_exp = [
        {
            'month': f"{r.period_year}-{r.period_month:02d}",
            'revenue': r.monthly_revenue,
            'expenses': r.monthly_expenses,
            'profit': r.monthly_revenue - r.monthly_expenses,
        }
        for r in fin_records
    ]

    # Inventory status distribution
    inv_q = Inventory.query
    if org_id:
        inv_q = inv_q.filter_by(organization_id=int(org_id))
    products = inv_q.all()

    low_stock = sum(1 for p in products if p.current_stock < p.min_stock)
    over_stock = sum(1 for p in products if p.current_stock > p.max_stock)
    normal = len(products) - low_stock - over_stock

    inventory_status = [
        {'name': 'Normal', 'value': normal},
        {'name': 'Low Stock', 'value': low_stock},
        {'name': 'Overstocked', 'value': over_stock},
    ]

    # Employee performance distribution
    emp_q = Employee.query.filter_by(is_active=True)
    if org_id:
        emp_q = emp_q.filter_by(organization_id=int(org_id))
    employees = emp_q.all()

    high_perf = sum(1 for e in employees if e.performance_score >= 80)
    mid_perf = sum(1 for e in employees if 50 <= e.performance_score < 80)
    low_perf = sum(1 for e in employees if e.performance_score < 50)

    employee_performance = [
        {'name': 'High (≥80)', 'value': high_perf},
        {'name': 'Medium (50-79)', 'value': mid_perf},
        {'name': 'Low (<50)', 'value': low_perf},
    ]

    # Risk distribution
    risk_q = RiskAssessment.query
    if org_id:
        risk_q = risk_q.filter_by(organization_id=int(org_id))
    risks = risk_q.all()

    risk_distribution = [
        {'name': 'Critical', 'value': sum(1 for r in risks if r.classification == 'critical')},
        {'name': 'High', 'value': sum(1 for r in risks if r.classification == 'high')},
        {'name': 'Medium', 'value': sum(1 for r in risks if r.classification == 'medium')},
        {'name': 'Low', 'value': sum(1 for r in risks if r.classification == 'low')},
    ]

    # Analysis by module
    module_counts = []
    for module in ['inventory', 'financial', 'employee', 'sales', 'risk']:
        q = AnalysisHistory.query.filter_by(module=module)
        if org_id:
            q = q.filter_by(organization_id=int(org_id))
        module_counts.append({'module': module, 'count': q.count()})

    return jsonify({
        'sales_trend': sales_trend,
        'revenue_vs_expenses': rev_vs_exp,
        'inventory_status': inventory_status,
        'employee_performance': employee_performance,
        'risk_distribution': risk_distribution,
        'analysis_by_module': module_counts,
    }), 200

