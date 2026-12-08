"""
Seed the database with sample data for BizExpert demonstration.
Run once after creating the database schema:

    cd backend
    python seed.py
"""

import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from app import create_app, db
from app.models import (
    User, Organization, Department, Employee,
    Inventory, FinancialRecord, SalesRecord, Customer,
    KnowledgeRule, RuleCondition, AnalysisHistory, Recommendation,
    RiskAssessment, Notification, SystemSetting
)
from datetime import date, datetime

app = create_app()


def seed():
    with app.app_context():
        db.create_all()
        print("Tables created.")

        # ── Organization ──
        org = Organization.query.filter_by(name='Acme Business Solutions').first()
        if not org:
            org = Organization(
                name='Acme Business Solutions',
                industry='Retail & Distribution',
                size='medium',
                address='123 Business Avenue, Commerce City',
                phone='+1-555-0100',
                email='info@acmebusiness.com',
                website='https://acmebusiness.com',
                description='A mid-sized retail and distribution company.',
            )
            db.session.add(org)
            db.session.flush()
            print(f"  Organization created: {org.name}")

        # ── Departments ──
        dept_names = ['Sales & Marketing', 'Finance', 'Operations', 'Human Resources', 'IT']
        depts = {}
        for name in dept_names:
            d = Department.query.filter_by(name=name, organization_id=org.id).first()
            if not d:
                d = Department(name=name, organization_id=org.id,
                               description=f'{name} Department')
                db.session.add(d)
                db.session.flush()
            depts[name] = d
        print(f"  Departments: {len(depts)}")

        # ── Users ──
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            admin = User(username='admin', email='admin@bizexpert.com',
                         full_name='System Administrator', role='admin',
                         organization_id=org.id)
            admin.set_password('Admin@1234')
            db.session.add(admin)

        manager = User.query.filter_by(username='manager').first()
        if not manager:
            manager = User(username='manager', email='manager@bizexpert.com',
                           full_name='Alice Johnson', role='manager',
                           organization_id=org.id,
                           department_id=depts['Sales & Marketing'].id)
            manager.set_password('Manager@1234')
            db.session.add(manager)

        employee_user = User.query.filter_by(username='employee').first()
        if not employee_user:
            employee_user = User(username='employee', email='employee@bizexpert.com',
                                 full_name='Bob Smith', role='employee',
                                 organization_id=org.id,
                                 department_id=depts['Operations'].id)
            employee_user.set_password('Employee@1234')
            db.session.add(employee_user)

        db.session.flush()
        print("  Users created.")

        # ── Knowledge Base Rules ──
        rules_data = [
            # INVENTORY RULES
            {
                'rule_id': 'INV01',
                'rule_name': 'Low Stock Alert',
                'module': 'inventory',
                'description': 'Current stock is below the minimum stock level',
                'recommendation': 'Initiate a restocking order immediately to avoid stockouts and potential business disruption.',
                'explanation_template': 'The current stock level of {current_stock} units is below the configured minimum stock level of {min_stock} units. This creates a risk of stockout if demand continues.',
                'priority': 'high',
                'risk_level': 'high',
                'conditions': [
                    {'field_name': 'current_stock', 'operator': 'lt', 'value': 0, 'logical_op': 'AND', 'sequence': 0},
                ],
                # Note: for INV01, actual condition is current_stock < min_stock
                # We use stock_deficit > 0 as the fact
            },
            {
                'rule_id': 'INV02',
                'rule_name': 'Overstocking Alert',
                'module': 'inventory',
                'description': 'Current stock exceeds the maximum stock level',
                'recommendation': 'Reduce future purchase orders. Consider running promotions to clear excess inventory and free up capital.',
                'explanation_template': 'Current stock ({current_stock} units) exceeds the maximum stock level ({max_stock} units) by {stock_surplus} units. Overstocking ties up capital and increases storage costs.',
                'priority': 'medium',
                'risk_level': 'medium',
                'conditions': [
                    {'field_name': 'stock_surplus', 'operator': 'gt', 'value': 0, 'logical_op': 'AND', 'sequence': 0},
                ],
            },
            {
                'rule_id': 'INV03',
                'rule_name': 'Low Demand Warning',
                'module': 'inventory',
                'description': 'Inventory is high but product demand is low',
                'recommendation': 'Review purchasing strategy. Consider promotional pricing, bundling, or reducing reorder quantities to prevent excess stock accumulation.',
                'explanation_template': 'The low demand indicator has been triggered. Current stock ({current_stock}) is well above minimum ({min_stock}) but monthly sales ({monthly_sales}) are low relative to stock capacity.',
                'priority': 'medium',
                'risk_level': 'medium',
                'conditions': [
                    {'field_name': 'low_demand_indicator', 'operator': 'gt', 'value': 0, 'logical_op': 'AND', 'sequence': 0},
                ],
            },
            {
                'rule_id': 'INV04',
                'rule_name': 'Product Expiry Warning',
                'module': 'inventory',
                'description': 'Product is approaching its expiry date',
                'recommendation': 'Prioritize selling this product before expiry. Consider discounting or promotional campaigns to accelerate sales.',
                'explanation_template': 'Product will expire in {days_to_expiry} days. Immediate action is required to sell the product before the expiry date to avoid wastage losses.',
                'priority': 'high',
                'risk_level': 'high',
                'conditions': [
                    {'field_name': 'days_to_expiry', 'operator': 'lte', 'value': 30, 'logical_op': 'AND', 'sequence': 0},
                    {'field_name': 'days_to_expiry', 'operator': 'gte', 'value': 0, 'logical_op': 'AND', 'sequence': 1},
                ],
            },
            {
                'rule_id': 'INV05',
                'rule_name': 'High Demand Low Stock',
                'module': 'inventory',
                'description': 'High average daily demand combined with critically low stock',
                'recommendation': 'Mark this product as URGENT. Expedite restocking orders immediately to prevent stockout. Contact suppliers for emergency replenishment.',
                'explanation_template': 'The demand-to-stock ratio ({demand_stock_ratio:.1f}) is critically high. With avg daily demand of {avg_daily_demand} and only {current_stock} units remaining, stock will run out in approximately {days_of_stock:.0f} days.',
                'priority': 'critical',
                'risk_level': 'critical',
                'conditions': [
                    {'field_name': 'stock_deficit', 'operator': 'gt', 'value': 0, 'logical_op': 'AND', 'sequence': 0},
                    {'field_name': 'demand_stock_ratio', 'operator': 'gt', 'value': 1.5, 'logical_op': 'AND', 'sequence': 1},
                ],
            },

            # FINANCIAL RULES
            {
                'rule_id': 'FIN01',
                'rule_name': 'Financial Loss Detected',
                'module': 'financial',
                'description': 'Monthly expenses exceed monthly revenue resulting in a net loss',
                'recommendation': 'Conduct an immediate review of all operational expenses. Identify and eliminate unnecessary costs. Consider revenue enhancement strategies.',
                'explanation_template': 'Monthly revenue ({monthly_revenue:.2f}) is less than monthly expenses ({monthly_expenses:.2f}), resulting in a net loss of {net_profit:.2f}. Immediate cost management is critical.',
                'priority': 'critical',
                'risk_level': 'critical',
                'conditions': [
                    {'field_name': 'is_in_loss', 'operator': 'gt', 'value': 0, 'logical_op': 'AND', 'sequence': 0},
                ],
            },
            {
                'rule_id': 'FIN02',
                'rule_name': 'Low Profit Margin',
                'module': 'financial',
                'description': 'Profit margin is below the acceptable threshold',
                'recommendation': 'Review pricing strategies and cost structures. Identify high-cost areas and explore opportunities to increase operational efficiency.',
                'explanation_template': 'Current profit margin of {profit_margin:.2f}% is below the configured minimum threshold. Review pricing and cost management strategies.',
                'priority': 'high',
                'risk_level': 'high',
                'conditions': [
                    {'field_name': 'profit_margin', 'operator': 'lt', 'value': 10, 'logical_op': 'AND', 'sequence': 0},
                    {'field_name': 'is_in_loss', 'operator': 'eq', 'value': 0, 'logical_op': 'AND', 'sequence': 1},
                ],
            },
            {
                'rule_id': 'FIN03',
                'rule_name': 'High Outstanding Payments',
                'module': 'financial',
                'description': 'Outstanding payments are excessively high relative to revenue',
                'recommendation': 'Strengthen accounts receivable processes. Implement stricter payment terms, send payment reminders, and consider offering early payment discounts.',
                'explanation_template': 'Outstanding payments ({outstanding_payments:.2f}) represent {outstanding_ratio:.2f}% of monthly revenue ({monthly_revenue:.2f}). High outstanding payments affect cash flow.',
                'priority': 'high',
                'risk_level': 'high',
                'conditions': [
                    {'field_name': 'outstanding_ratio', 'operator': 'gt', 'value': 20, 'logical_op': 'AND', 'sequence': 0},
                ],
            },
            {
                'rule_id': 'FIN04',
                'rule_name': 'Rapidly Increasing Expenses',
                'module': 'financial',
                'description': 'Expenses are growing significantly month over month',
                'recommendation': 'Conduct a detailed cost audit. Identify categories with the highest expense growth and implement targeted cost control measures.',
                'explanation_template': 'Monthly expenses have increased by {expense_growth:.2f}% compared to the previous month. Expense growth rate exceeds the acceptable threshold.',
                'priority': 'medium',
                'risk_level': 'medium',
                'conditions': [
                    {'field_name': 'expense_growth', 'operator': 'gt', 'value': 15, 'logical_op': 'AND', 'sequence': 0},
                ],
            },
            {
                'rule_id': 'FIN05',
                'rule_name': 'Declining Revenue',
                'module': 'financial',
                'description': 'Revenue has declined significantly from the previous month',
                'recommendation': 'Review sales and marketing strategies. Analyze customer retention, product pricing, and market conditions to identify root causes of revenue decline.',
                'explanation_template': 'Revenue has declined by {revenue_growth:.2f}% from {prev_revenue:.2f} to {monthly_revenue:.2f}. Investigate the causes of this decline immediately.',
                'priority': 'high',
                'risk_level': 'high',
                'conditions': [
                    {'field_name': 'revenue_growth', 'operator': 'lt', 'value': -10, 'logical_op': 'AND', 'sequence': 0},
                ],
            },

            # EMPLOYEE RULES
            {
                'rule_id': 'EMP01',
                'rule_name': 'Low Attendance',
                'module': 'employee',
                'description': 'Employee attendance is below the acceptable threshold',
                'recommendation': 'Flag this employee record for managerial review. Conduct a one-on-one discussion to understand reasons for absenteeism and provide appropriate support.',
                'explanation_template': 'Employee attendance of {attendance_pct:.1f}% is below the minimum required threshold. Persistent absenteeism can affect team productivity and morale.',
                'priority': 'medium',
                'risk_level': 'medium',
                'conditions': [
                    {'field_name': 'attendance_pct', 'operator': 'lt', 'value': 75, 'logical_op': 'AND', 'sequence': 0},
                ],
            },
            {
                'rule_id': 'EMP02',
                'rule_name': 'Low Performance Score',
                'module': 'employee',
                'description': 'Employee performance score is below the acceptable level',
                'recommendation': 'Schedule a performance evaluation meeting. Identify skill gaps and create an individual development plan including relevant training programs.',
                'explanation_template': 'Employee performance score of {performance_score:.1f} is below the minimum required level. Performance improvement plan and targeted training are recommended.',
                'priority': 'medium',
                'risk_level': 'medium',
                'conditions': [
                    {'field_name': 'performance_score', 'operator': 'lt', 'value': 60, 'logical_op': 'AND', 'sequence': 0},
                ],
            },
            {
                'rule_id': 'EMP03',
                'rule_name': 'Low Task Completion Rate',
                'module': 'employee',
                'description': 'Task completion rate is consistently below the required standard',
                'recommendation': 'Review the employee\'s workload and task allocation. Assess whether tasks are clearly defined and achievable. Provide additional resources or adjust deadlines if needed.',
                'explanation_template': 'Task completion rate of {task_completion_rate:.1f}% is below the required threshold. This may indicate workload issues, unclear task assignments, or skill development needs.',
                'priority': 'medium',
                'risk_level': 'medium',
                'conditions': [
                    {'field_name': 'task_completion_rate', 'operator': 'lt', 'value': 70, 'logical_op': 'AND', 'sequence': 0},
                ],
            },
            {
                'rule_id': 'EMP04',
                'rule_name': 'Excellent Performance',
                'module': 'employee',
                'description': 'Employee demonstrates excellent performance across all metrics',
                'recommendation': 'Recognize and reward this employee\'s excellent performance. Consider them for mentorship roles, additional responsibilities, or career advancement opportunities.',
                'explanation_template': 'Employee performance score of {performance_score:.1f} with attendance of {attendance_pct:.1f}% and task completion of {task_completion_rate:.1f}% indicates excellent performance.',
                'priority': 'low',
                'risk_level': 'low',
                'conditions': [
                    {'field_name': 'performance_score', 'operator': 'gte', 'value': 85, 'logical_op': 'AND', 'sequence': 0},
                    {'field_name': 'attendance_pct', 'operator': 'gte', 'value': 90, 'logical_op': 'AND', 'sequence': 1},
                ],
            },

            # SALES RULES
            {
                'rule_id': 'SAL01',
                'rule_name': 'Declining Sales',
                'module': 'sales',
                'description': 'Monthly sales have declined significantly',
                'recommendation': 'Conduct an urgent sales performance review. Analyze product mix, pricing, customer feedback, and competitive landscape to identify root causes.',
                'explanation_template': 'Sales have declined by {sales_growth:.2f}% from {prev_sales:.2f} to {current_sales:.2f}. Immediate investigation of sales performance is recommended.',
                'priority': 'high',
                'risk_level': 'high',
                'conditions': [
                    {'field_name': 'sales_growth', 'operator': 'lt', 'value': -10, 'logical_op': 'AND', 'sequence': 0},
                ],
            },
            {
                'rule_id': 'SAL02',
                'rule_name': 'Ineffective Marketing',
                'module': 'sales',
                'description': 'Marketing spending has increased but sales performance has not improved',
                'recommendation': 'Conduct a marketing campaign effectiveness audit. Review targeting, channels, messaging, and ROI metrics. Redirect budget to higher-performing channels.',
                'explanation_template': 'Marketing expenses have increased (marketing_growth: {marketing_growth:.2f}%) but sales growth is {sales_growth:.2f}%. Marketing spend is not translating to sales results.',
                'priority': 'medium',
                'risk_level': 'medium',
                'conditions': [
                    {'field_name': 'marketing_ineffective', 'operator': 'gt', 'value': 0, 'logical_op': 'AND', 'sequence': 0},
                ],
            },
            {
                'rule_id': 'SAL03',
                'rule_name': 'Rising Customer Complaints',
                'module': 'sales',
                'description': 'Customer complaints have increased significantly',
                'recommendation': 'Investigate product or service quality issues immediately. Implement a customer feedback resolution process and conduct root cause analysis.',
                'explanation_template': 'Customer complaints have increased by {complaint_growth:.2f}%. Current complaints: {customer_complaints}. Rising complaints indicate quality or service issues.',
                'priority': 'high',
                'risk_level': 'high',
                'conditions': [
                    {'field_name': 'complaint_growth', 'operator': 'gt', 'value': 20, 'logical_op': 'AND', 'sequence': 0},
                ],
            },
            {
                'rule_id': 'SAL04',
                'rule_name': 'Low Conversion Rate',
                'module': 'sales',
                'description': 'Customer conversion rate is below the acceptable threshold',
                'recommendation': 'Review the sales process, lead qualification criteria, and sales team training. Analyze reasons for lead drop-off and improve conversion strategies.',
                'explanation_template': 'Conversion rate of {conversion_rate:.2f}% ({converted_customers} out of {total_customers} customers) is below the required minimum. Sales process improvement is needed.',
                'priority': 'medium',
                'risk_level': 'medium',
                'conditions': [
                    {'field_name': 'conversion_rate', 'operator': 'lt', 'value': 20, 'logical_op': 'AND', 'sequence': 0},
                ],
            },
            {
                'rule_id': 'SAL05',
                'rule_name': 'Declining Customer Satisfaction',
                'module': 'sales',
                'description': 'Customer feedback scores are deteriorating',
                'recommendation': 'Analyze customer feedback in detail. Identify specific areas of dissatisfaction and implement targeted improvements in product quality, delivery, or customer service.',
                'explanation_template': 'Customer feedback score has decreased by {feedback_change:.2f} points (from {prev_feedback_score:.1f} to {feedback_score:.1f}). Customer satisfaction is declining.',
                'priority': 'high',
                'risk_level': 'high',
                'conditions': [
                    {'field_name': 'feedback_change', 'operator': 'lt', 'value': -0.5, 'logical_op': 'AND', 'sequence': 0},
                ],
            },

            # RISK RULES
            {
                'rule_id': 'RISK01',
                'rule_name': 'Critical Risk Present',
                'module': 'risk',
                'description': 'One or more critical risks have been identified',
                'recommendation': 'Convene an emergency management review. Assign risk owners, define mitigation actions with deadlines, and implement immediate controls for critical risks.',
                'explanation_template': '{critical_risk_count} critical risk(s) identified with a maximum risk score of {max_risk_score:.2f}. Immediate executive attention and risk mitigation actions are required.',
                'priority': 'critical',
                'risk_level': 'critical',
                'conditions': [
                    {'field_name': 'critical_risk_count', 'operator': 'gt', 'value': 0, 'logical_op': 'AND', 'sequence': 0},
                ],
            },
            {
                'rule_id': 'RISK02',
                'rule_name': 'Multiple High Risks',
                'module': 'risk',
                'description': 'Multiple high-severity risks have been identified across the organization',
                'recommendation': 'Schedule a risk management meeting. Prioritize risks by business impact and develop mitigation plans with assigned owners and timelines.',
                'explanation_template': '{high_risk_count} high-severity risk(s) identified out of {total_risks} total risks. Risk exposure is significant.',
                'priority': 'high',
                'risk_level': 'high',
                'conditions': [
                    {'field_name': 'high_risk_count', 'operator': 'gte', 'value': 3, 'logical_op': 'AND', 'sequence': 0},
                ],
            },
        ]

        for rule_data in rules_data:
            existing = KnowledgeRule.query.filter_by(rule_id=rule_data['rule_id']).first()
            if not existing:
                rule = KnowledgeRule(
                    rule_id=rule_data['rule_id'],
                    rule_name=rule_data['rule_name'],
                    module=rule_data['module'],
                    description=rule_data['description'],
                    recommendation=rule_data['recommendation'],
                    explanation_template=rule_data['explanation_template'],
                    priority=rule_data['priority'],
                    risk_level=rule_data['risk_level'],
                    is_active=True,
                )
                db.session.add(rule)
                db.session.flush()

                for cond_data in rule_data.get('conditions', []):
                    cond = RuleCondition(
                        rule_id_fk=rule.id,
                        field_name=cond_data['field_name'],
                        operator=cond_data['operator'],
                        value=float(cond_data['value']),
                        logical_op=cond_data.get('logical_op', 'AND'),
                        sequence=cond_data.get('sequence', 0),
                    )
                    db.session.add(cond)

        # Fix INV01 condition to use stock_deficit > 0 (and not current_stock < 0)
        inv01 = KnowledgeRule.query.filter_by(rule_id='INV01').first()
        if inv01 and inv01.conditions:
            cond = inv01.conditions[0]
            cond.field_name = 'stock_deficit'
            cond.operator = 'gt'
            cond.value = 0

        print(f"  Knowledge rules seeded: {len(rules_data)}")

        # ── Inventory ──
        products = [
            {'product_name': 'Office Paper A4', 'category': 'Stationery', 'current_stock': 15, 'min_stock': 50, 'max_stock': 200, 'monthly_sales': 80, 'avg_daily_demand': 3},
            {'product_name': 'Laptop Model X', 'category': 'Electronics', 'current_stock': 8, 'min_stock': 10, 'max_stock': 50, 'monthly_sales': 5, 'avg_daily_demand': 0.3},
            {'product_name': 'Printer Ink Cartridge', 'category': 'Stationery', 'current_stock': 200, 'min_stock': 20, 'max_stock': 100, 'monthly_sales': 10, 'avg_daily_demand': 0.5},
            {'product_name': 'Wireless Mouse', 'category': 'Electronics', 'current_stock': 45, 'min_stock': 10, 'max_stock': 60, 'monthly_sales': 20, 'avg_daily_demand': 1},
            {'product_name': 'Office Desk Chair', 'category': 'Furniture', 'current_stock': 3, 'min_stock': 5, 'max_stock': 20, 'monthly_sales': 4, 'avg_daily_demand': 0.2},
            {'product_name': 'Hand Sanitizer 500ml', 'category': 'Health', 'current_stock': 25, 'min_stock': 30, 'max_stock': 150, 'monthly_sales': 60, 'avg_daily_demand': 2, 'expiry_date': date.today().replace(month=min(date.today().month+1, 12))},
        ]
        for pd in products:
            existing = Inventory.query.filter_by(product_name=pd['product_name'], organization_id=org.id).first()
            if not existing:
                inv = Inventory(organization_id=org.id, created_by=admin.id, **pd)
                db.session.add(inv)
        print(f"  Inventory items seeded: {len(products)}")

        # ── Financial Records ──
        fin_data = [
            (1, 2026, 850000, 920000, 150000, 180000, 920000, 850000),
            (2, 2026, 920000, 870000, 145000, 160000, 850000, 920000),
            (3, 2026, 980000, 890000, 140000, 140000, 920000, 870000),
            (4, 2026, 1050000, 910000, 155000, 100000, 980000, 890000),
            (5, 2026, 1120000, 950000, 160000, 90000, 1050000, 910000),
            (6, 2026, 1050000, 960000, 158000, 120000, 1120000, 950000),
        ]
        for m, y, rev, exp, op, out, prev_rev, prev_exp in fin_data:
            if not FinancialRecord.query.filter_by(period_month=m, period_year=y, organization_id=org.id).first():
                fr = FinancialRecord(
                    period_month=m, period_year=y,
                    monthly_revenue=rev, monthly_expenses=exp,
                    operating_costs=op, outstanding_payments=out,
                    prev_revenue=prev_rev, prev_expenses=prev_exp,
                    organization_id=org.id, created_by=admin.id,
                )
                db.session.add(fr)
        print("  Financial records seeded.")

        # ── Sales Records ──
        sales_data = [
            (1, 2026, 420000, 390000, 45000, 42000, 300, 65, 12, 8, 4.1, 4.3),
            (2, 2026, 450000, 420000, 48000, 45000, 320, 75, 10, 12, 4.3, 4.1),
            (3, 2026, 480000, 450000, 52000, 48000, 350, 85, 8, 10, 4.5, 4.3),
            (4, 2026, 520000, 480000, 55000, 52000, 380, 100, 7, 8, 4.6, 4.5),
            (5, 2026, 560000, 520000, 58000, 55000, 400, 110, 6, 7, 4.7, 4.6),
            (6, 2026, 510000, 560000, 65000, 58000, 420, 95, 15, 6, 4.2, 4.7),
        ]
        for m, y, cur, prev, mkt, prev_mkt, tot, conv, comp, prev_comp, fb, prev_fb in sales_data:
            if not SalesRecord.query.filter_by(period_month=m, period_year=y, organization_id=org.id).first():
                sr = SalesRecord(
                    period_month=m, period_year=y,
                    current_sales=cur, prev_sales=prev,
                    marketing_expenses=mkt, prev_marketing_expenses=prev_mkt,
                    total_customers=tot, converted_customers=conv,
                    customer_complaints=comp, prev_complaints=prev_comp,
                    feedback_score=fb, prev_feedback_score=prev_fb,
                    organization_id=org.id, created_by=admin.id,
                )
                db.session.add(sr)
        print("  Sales records seeded.")

        # ── Employees ──
        emp_data = [
            ('EMP001', 'Sarah Williams', 'sales@acme.com', 'Sales Executive', depts['Sales & Marketing'].id, 92, 85, 90, 'completed'),
            ('EMP002', 'Michael Brown', 'ops@acme.com', 'Operations Manager', depts['Operations'].id, 68, 55, 60, 'in_progress'),
            ('EMP003', 'Jennifer Davis', 'fin@acme.com', 'Financial Analyst', depts['Finance'].id, 95, 92, 95, 'completed'),
            ('EMP004', 'James Wilson', 'hr@acme.com', 'HR Specialist', depts['Human Resources'].id, 72, 45, 50, 'not_started'),
            ('EMP005', 'Mary Johnson', 'it@acme.com', 'IT Support', depts['IT'].id, 88, 78, 82, 'completed'),
            ('EMP006', 'Robert Taylor', 'sales2@acme.com', 'Sales Representative', depts['Sales & Marketing'].id, 55, 42, 48, 'not_started'),
        ]
        for eid, name, email, pos, dept_id, att, perf, task, training in emp_data:
            if not Employee.query.filter_by(employee_id=eid, organization_id=org.id).first():
                emp = Employee(
                    employee_id=eid, full_name=name, email=email,
                    position=pos, department_id=dept_id,
                    organization_id=org.id,
                    attendance_pct=att, performance_score=perf,
                    task_completion_rate=task, training_status=training,
                    hire_date=date(2022, 1, 15),
                )
                db.session.add(emp)
        print(f"  Employees seeded.")

        # ── System Settings ──
        default_settings = [
            ('profit_margin_threshold', '10', 'Minimum acceptable profit margin (%)'),
            ('outstanding_payment_threshold', '20', 'Outstanding payments threshold (% of revenue)'),
            ('expense_growth_threshold', '15', 'Acceptable expense growth (%)'),
            ('revenue_decline_threshold', '-10', 'Revenue decline trigger (%)'),
            ('attendance_threshold', '75', 'Minimum attendance percentage'),
            ('performance_threshold', '60', 'Minimum performance score'),
            ('task_completion_threshold', '70', 'Minimum task completion rate (%)'),
            ('sales_decline_threshold', '-10', 'Sales decline trigger (%)'),
            ('conversion_rate_threshold', '20', 'Minimum conversion rate (%)'),
            ('complaint_growth_threshold', '20', 'Complaint increase trigger (%)'),
            ('risk_low_max', '4', 'Risk score upper limit for LOW classification'),
            ('risk_medium_max', '9', 'Risk score upper limit for MEDIUM classification'),
            ('risk_high_max', '16', 'Risk score upper limit for HIGH classification'),
        ]
        for key, value, desc in default_settings:
            if not SystemSetting.query.filter_by(key=key, organization_id=None).first():
                db.session.add(SystemSetting(key=key, value=value, description=desc))
        print("  System settings seeded.")

        db.session.commit()
        print("\n✅ Seed complete!")
        print("   Demo credentials:")
        print("   Admin:    admin / Admin@1234")
        print("   Manager:  manager / Manager@1234")
        print("   Employee: employee / Employee@1234")


if __name__ == '__main__':
    seed()

