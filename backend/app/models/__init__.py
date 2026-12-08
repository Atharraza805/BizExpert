"""Database Models - BizExpert"""

from datetime import datetime, timezone
from app import db
import bcrypt


def utcnow():
    return datetime.now(timezone.utc).replace(tzinfo=None)


# ─────────────────────────── Users & Auth ───────────────────────────

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    full_name = db.Column(db.String(150), nullable=False)
    role = db.Column(db.Enum('admin', 'manager', 'employee'), nullable=False, default='employee')
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    organization_id = db.Column(db.Integer, db.ForeignKey('organizations.id'), nullable=True)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'), nullable=True)
    avatar_url = db.Column(db.String(255), nullable=True)
    last_login = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow, nullable=False)

    # Relationships
    organization = db.relationship('Organization', back_populates='users', foreign_keys=[organization_id])
    department = db.relationship('Department', back_populates='users', foreign_keys=[department_id])
    analyses = db.relationship('AnalysisHistory', back_populates='user', lazy='dynamic')
    notifications = db.relationship('Notification', back_populates='user', lazy='dynamic')
    audit_logs = db.relationship('AuditLog', back_populates='user', lazy='dynamic')

    def set_password(self, password):
        self.password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    def check_password(self, password):
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash.encode('utf-8'))

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'full_name': self.full_name,
            'role': self.role,
            'is_active': self.is_active,
            'organization_id': self.organization_id,
            'department_id': self.department_id,
            'avatar_url': self.avatar_url,
            'last_login': self.last_login.isoformat() if self.last_login else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }


class Organization(db.Model):
    __tablename__ = 'organizations'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    industry = db.Column(db.String(100), nullable=True)
    size = db.Column(db.Enum('small', 'medium', 'large'), default='small')
    address = db.Column(db.Text, nullable=True)
    phone = db.Column(db.String(30), nullable=True)
    email = db.Column(db.String(120), nullable=True)
    website = db.Column(db.String(200), nullable=True)
    description = db.Column(db.Text, nullable=True)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow, nullable=False)

    users = db.relationship('User', back_populates='organization', foreign_keys='User.organization_id', lazy='dynamic')
    departments = db.relationship('Department', back_populates='organization', lazy='dynamic')
    inventory = db.relationship('Inventory', back_populates='organization', lazy='dynamic')
    financial_records = db.relationship('FinancialRecord', back_populates='organization', lazy='dynamic')
    sales_records = db.relationship('SalesRecord', back_populates='organization', lazy='dynamic')
    customers = db.relationship('Customer', back_populates='organization', lazy='dynamic')
    analyses = db.relationship('AnalysisHistory', back_populates='organization', lazy='dynamic')

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'industry': self.industry,
            'size': self.size,
            'address': self.address,
            'phone': self.phone,
            'email': self.email,
            'website': self.website,
            'description': self.description,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }


class Department(db.Model):
    __tablename__ = 'departments'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    organization_id = db.Column(db.Integer, db.ForeignKey('organizations.id'), nullable=False)
    manager_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    description = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow, nullable=False)

    organization = db.relationship('Organization', back_populates='departments')
    users = db.relationship('User', back_populates='department', foreign_keys='User.department_id', lazy='dynamic')
    employees = db.relationship('Employee', back_populates='department', lazy='dynamic')

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'organization_id': self.organization_id,
            'manager_id': self.manager_id,
            'description': self.description,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }


# ─────────────────────────── Employee ───────────────────────────

class Employee(db.Model):
    __tablename__ = 'employees'

    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.String(50), nullable=False, index=True)
    full_name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(120), nullable=True)
    phone = db.Column(db.String(30), nullable=True)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'), nullable=True)
    organization_id = db.Column(db.Integer, db.ForeignKey('organizations.id'), nullable=False)
    position = db.Column(db.String(100), nullable=True)
    attendance_pct = db.Column(db.Float, default=100.0)
    performance_score = db.Column(db.Float, default=0.0)
    task_completion_rate = db.Column(db.Float, default=0.0)
    training_status = db.Column(db.Enum('completed', 'in_progress', 'not_started'), default='not_started')
    hire_date = db.Column(db.Date, nullable=True)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow, nullable=False)

    department = db.relationship('Department', back_populates='employees')

    def to_dict(self):
        return {
            'id': self.id,
            'employee_id': self.employee_id,
            'full_name': self.full_name,
            'email': self.email,
            'phone': self.phone,
            'department_id': self.department_id,
            'department_name': self.department.name if self.department else None,
            'organization_id': self.organization_id,
            'position': self.position,
            'attendance_pct': self.attendance_pct,
            'performance_score': self.performance_score,
            'task_completion_rate': self.task_completion_rate,
            'training_status': self.training_status,
            'hire_date': self.hire_date.isoformat() if self.hire_date else None,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }


# ─────────────────────────── Inventory ───────────────────────────

class Inventory(db.Model):
    __tablename__ = 'inventory'

    id = db.Column(db.Integer, primary_key=True)
    product_name = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(100), nullable=True)
    current_stock = db.Column(db.Float, nullable=False, default=0)
    min_stock = db.Column(db.Float, nullable=False, default=0)
    max_stock = db.Column(db.Float, nullable=False, default=0)
    monthly_sales = db.Column(db.Float, default=0)
    avg_daily_demand = db.Column(db.Float, default=0)
    unit_price = db.Column(db.Float, default=0)
    unit = db.Column(db.String(50), nullable=True)
    expiry_date = db.Column(db.Date, nullable=True)
    organization_id = db.Column(db.Integer, db.ForeignKey('organizations.id'), nullable=False)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow, nullable=False)

    organization = db.relationship('Organization', back_populates='inventory')

    def to_dict(self):
        return {
            'id': self.id,
            'product_name': self.product_name,
            'category': self.category,
            'current_stock': self.current_stock,
            'min_stock': self.min_stock,
            'max_stock': self.max_stock,
            'monthly_sales': self.monthly_sales,
            'avg_daily_demand': self.avg_daily_demand,
            'unit_price': self.unit_price,
            'unit': self.unit,
            'expiry_date': self.expiry_date.isoformat() if self.expiry_date else None,
            'organization_id': self.organization_id,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
        }


# ─────────────────────────── Financial ───────────────────────────

class FinancialRecord(db.Model):
    __tablename__ = 'financial_records'

    id = db.Column(db.Integer, primary_key=True)
    period_month = db.Column(db.Integer, nullable=False)
    period_year = db.Column(db.Integer, nullable=False)
    monthly_revenue = db.Column(db.Float, nullable=False, default=0)
    monthly_expenses = db.Column(db.Float, nullable=False, default=0)
    operating_costs = db.Column(db.Float, default=0)
    outstanding_payments = db.Column(db.Float, default=0)
    prev_revenue = db.Column(db.Float, default=0)
    prev_expenses = db.Column(db.Float, default=0)
    organization_id = db.Column(db.Integer, db.ForeignKey('organizations.id'), nullable=False)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow, nullable=False)

    organization = db.relationship('Organization', back_populates='financial_records')

    def to_dict(self):
        return {
            'id': self.id,
            'period_month': self.period_month,
            'period_year': self.period_year,
            'monthly_revenue': self.monthly_revenue,
            'monthly_expenses': self.monthly_expenses,
            'operating_costs': self.operating_costs,
            'outstanding_payments': self.outstanding_payments,
            'prev_revenue': self.prev_revenue,
            'prev_expenses': self.prev_expenses,
            'organization_id': self.organization_id,
            'notes': self.notes,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }


# ─────────────────────────── Sales & CRM ───────────────────────────

class Customer(db.Model):
    __tablename__ = 'customers'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(120), nullable=True)
    phone = db.Column(db.String(30), nullable=True)
    organization_id = db.Column(db.Integer, db.ForeignKey('organizations.id'), nullable=False)
    segment = db.Column(db.String(100), nullable=True)
    is_converted = db.Column(db.Boolean, default=False)
    feedback_score = db.Column(db.Float, nullable=True)
    complaints = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow, nullable=False)

    organization = db.relationship('Organization', back_populates='customers')

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'organization_id': self.organization_id,
            'segment': self.segment,
            'is_converted': self.is_converted,
            'feedback_score': self.feedback_score,
            'complaints': self.complaints,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }


class SalesRecord(db.Model):
    __tablename__ = 'sales_records'

    id = db.Column(db.Integer, primary_key=True)
    period_month = db.Column(db.Integer, nullable=False)
    period_year = db.Column(db.Integer, nullable=False)
    current_sales = db.Column(db.Float, nullable=False, default=0)
    prev_sales = db.Column(db.Float, default=0)
    marketing_expenses = db.Column(db.Float, default=0)
    prev_marketing_expenses = db.Column(db.Float, default=0)
    total_customers = db.Column(db.Integer, default=0)
    converted_customers = db.Column(db.Integer, default=0)
    customer_complaints = db.Column(db.Integer, default=0)
    prev_complaints = db.Column(db.Integer, default=0)
    feedback_score = db.Column(db.Float, default=0)
    prev_feedback_score = db.Column(db.Float, default=0)
    organization_id = db.Column(db.Integer, db.ForeignKey('organizations.id'), nullable=False)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow, nullable=False)

    organization = db.relationship('Organization', back_populates='sales_records')

    def to_dict(self):
        return {
            'id': self.id,
            'period_month': self.period_month,
            'period_year': self.period_year,
            'current_sales': self.current_sales,
            'prev_sales': self.prev_sales,
            'marketing_expenses': self.marketing_expenses,
            'prev_marketing_expenses': self.prev_marketing_expenses,
            'total_customers': self.total_customers,
            'converted_customers': self.converted_customers,
            'customer_complaints': self.customer_complaints,
            'prev_complaints': self.prev_complaints,
            'feedback_score': self.feedback_score,
            'prev_feedback_score': self.prev_feedback_score,
            'organization_id': self.organization_id,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }


# ─────────────────────────── Expert System ───────────────────────────

class KnowledgeRule(db.Model):
    __tablename__ = 'knowledge_rules'

    id = db.Column(db.Integer, primary_key=True)
    rule_id = db.Column(db.String(20), unique=True, nullable=False)
    rule_name = db.Column(db.String(200), nullable=False)
    module = db.Column(db.Enum('inventory', 'financial', 'employee', 'sales', 'risk'), nullable=False)
    description = db.Column(db.Text, nullable=True)
    recommendation = db.Column(db.Text, nullable=False)
    explanation_template = db.Column(db.Text, nullable=False)
    priority = db.Column(db.Enum('low', 'medium', 'high', 'critical'), default='medium')
    risk_level = db.Column(db.Enum('low', 'medium', 'high', 'critical'), default='medium')
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow, nullable=False)

    conditions = db.relationship('RuleCondition', back_populates='rule',
                                 cascade='all, delete-orphan', lazy='joined')

    def to_dict(self):
        return {
            'id': self.id,
            'rule_id': self.rule_id,
            'rule_name': self.rule_name,
            'module': self.module,
            'description': self.description,
            'recommendation': self.recommendation,
            'explanation_template': self.explanation_template,
            'priority': self.priority,
            'risk_level': self.risk_level,
            'is_active': self.is_active,
            'conditions': [c.to_dict() for c in self.conditions],
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }


class RuleCondition(db.Model):
    __tablename__ = 'rule_conditions'

    id = db.Column(db.Integer, primary_key=True)
    rule_id_fk = db.Column(db.Integer, db.ForeignKey('knowledge_rules.id'), nullable=False)
    field_name = db.Column(db.String(100), nullable=False)
    operator = db.Column(db.Enum('gt', 'lt', 'gte', 'lte', 'eq', 'neq'), nullable=False)
    value = db.Column(db.Float, nullable=False)
    logical_op = db.Column(db.Enum('AND', 'OR'), default='AND')
    sequence = db.Column(db.Integer, default=0)

    rule = db.relationship('KnowledgeRule', back_populates='conditions')

    def to_dict(self):
        return {
            'id': self.id,
            'field_name': self.field_name,
            'operator': self.operator,
            'value': self.value,
            'logical_op': self.logical_op,
            'sequence': self.sequence,
        }


# ─────────────────────────── Analysis & Recommendations ───────────────────────────

class AnalysisHistory(db.Model):
    __tablename__ = 'analysis_history'

    id = db.Column(db.Integer, primary_key=True)
    module = db.Column(db.Enum('inventory', 'financial', 'employee', 'sales', 'risk'), nullable=False)
    input_data = db.Column(db.JSON, nullable=False)
    calculated_data = db.Column(db.JSON, nullable=True)
    is_whatif = db.Column(db.Boolean, default=False)
    whatif_original_id = db.Column(db.Integer, db.ForeignKey('analysis_history.id'), nullable=True)
    overall_status = db.Column(db.String(50), nullable=True)
    risk_level = db.Column(db.Enum('low', 'medium', 'high', 'critical'), nullable=True)
    rules_triggered_count = db.Column(db.Integer, default=0)
    organization_id = db.Column(db.Integer, db.ForeignKey('organizations.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)

    organization = db.relationship('Organization', back_populates='analyses')
    user = db.relationship('User', back_populates='analyses')
    recommendations = db.relationship('Recommendation', back_populates='analysis',
                                      cascade='all, delete-orphan', lazy='joined')

    def to_dict(self):
        return {
            'id': self.id,
            'module': self.module,
            'input_data': self.input_data,
            'calculated_data': self.calculated_data,
            'is_whatif': self.is_whatif,
            'overall_status': self.overall_status,
            'risk_level': self.risk_level,
            'rules_triggered_count': self.rules_triggered_count,
            'organization_id': self.organization_id,
            'user_id': self.user_id,
            'user_name': self.user.full_name if self.user else None,
            'recommendations': [r.to_dict() for r in self.recommendations],
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }


class Recommendation(db.Model):
    __tablename__ = 'recommendations'

    id = db.Column(db.Integer, primary_key=True)
    analysis_id = db.Column(db.Integer, db.ForeignKey('analysis_history.id'), nullable=False)
    rule_id = db.Column(db.String(20), nullable=False)
    rule_name = db.Column(db.String(200), nullable=False)
    problem = db.Column(db.Text, nullable=False)
    action = db.Column(db.Text, nullable=False)
    explanation = db.Column(db.Text, nullable=False)
    priority = db.Column(db.Enum('low', 'medium', 'high', 'critical'), default='medium')
    risk_level = db.Column(db.Enum('low', 'medium', 'high', 'critical'), default='medium')
    input_values = db.Column(db.JSON, nullable=True)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)

    analysis = db.relationship('AnalysisHistory', back_populates='recommendations')

    def to_dict(self):
        return {
            'id': self.id,
            'analysis_id': self.analysis_id,
            'rule_id': self.rule_id,
            'rule_name': self.rule_name,
            'problem': self.problem,
            'action': self.action,
            'explanation': self.explanation,
            'priority': self.priority,
            'risk_level': self.risk_level,
            'input_values': self.input_values,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }


# ─────────────────────────── Risk Assessment ───────────────────────────

class RiskAssessment(db.Model):
    __tablename__ = 'risk_assessments'

    id = db.Column(db.Integer, primary_key=True)
    analysis_id = db.Column(db.Integer, db.ForeignKey('analysis_history.id'), nullable=False)
    risk_category = db.Column(db.String(100), nullable=False)
    risk_name = db.Column(db.String(200), nullable=False)
    probability = db.Column(db.Float, nullable=False)
    impact = db.Column(db.Float, nullable=False)
    risk_score = db.Column(db.Float, nullable=False)
    classification = db.Column(db.Enum('low', 'medium', 'high', 'critical'), nullable=False)
    mitigation = db.Column(db.Text, nullable=False)
    explanation = db.Column(db.Text, nullable=True)
    organization_id = db.Column(db.Integer, db.ForeignKey('organizations.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'analysis_id': self.analysis_id,
            'risk_category': self.risk_category,
            'risk_name': self.risk_name,
            'probability': self.probability,
            'impact': self.impact,
            'risk_score': self.risk_score,
            'classification': self.classification,
            'mitigation': self.mitigation,
            'explanation': self.explanation,
            'organization_id': self.organization_id,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }


# ─────────────────────────── Notifications ───────────────────────────

class Notification(db.Model):
    __tablename__ = 'notifications'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    organization_id = db.Column(db.Integer, db.ForeignKey('organizations.id'), nullable=True)
    title = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text, nullable=False)
    type = db.Column(db.Enum('inventory', 'financial', 'employee', 'sales', 'risk', 'system'), default='system')
    severity = db.Column(db.Enum('info', 'warning', 'danger', 'success'), default='info')
    is_read = db.Column(db.Boolean, default=False)
    reference_id = db.Column(db.Integer, nullable=True)
    reference_type = db.Column(db.String(50), nullable=True)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)

    user = db.relationship('User', back_populates='notifications')

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'title': self.title,
            'message': self.message,
            'type': self.type,
            'severity': self.severity,
            'is_read': self.is_read,
            'reference_id': self.reference_id,
            'reference_type': self.reference_type,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }


# ─────────────────────────── Audit Log ───────────────────────────

class AuditLog(db.Model):
    __tablename__ = 'audit_logs'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    action = db.Column(db.String(100), nullable=False)
    resource_type = db.Column(db.String(100), nullable=True)
    resource_id = db.Column(db.Integer, nullable=True)
    details = db.Column(db.JSON, nullable=True)
    ip_address = db.Column(db.String(45), nullable=True)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)

    user = db.relationship('User', back_populates='audit_logs')

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'user_name': self.user.full_name if self.user else 'System',
            'action': self.action,
            'resource_type': self.resource_type,
            'resource_id': self.resource_id,
            'details': self.details,
            'ip_address': self.ip_address,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }


# ─────────────────────────── System Settings ───────────────────────────

class SystemSetting(db.Model):
    __tablename__ = 'system_settings'

    id = db.Column(db.Integer, primary_key=True)
    organization_id = db.Column(db.Integer, db.ForeignKey('organizations.id'), nullable=True)
    key = db.Column(db.String(100), nullable=False)
    value = db.Column(db.String(500), nullable=False)
    description = db.Column(db.Text, nullable=True)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow)

    __table_args__ = (db.UniqueConstraint('organization_id', 'key', name='uq_org_setting'),)

    def to_dict(self):
        return {
            'id': self.id,
            'organization_id': self.organization_id,
            'key': self.key,
            'value': self.value,
            'description': self.description,
        }

