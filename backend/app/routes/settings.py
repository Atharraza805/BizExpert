"""Settings routes"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt
from app import db
from app.models import SystemSetting, AuditLog
from app.routes import roles_required

settings_bp = Blueprint('settings', __name__)

DEFAULT_SETTINGS = [
    {'key': 'profit_margin_threshold', 'value': '10', 'description': 'Minimum acceptable profit margin (%)'},
    {'key': 'outstanding_payment_threshold', 'value': '20', 'description': 'Outstanding payments threshold (% of revenue)'},
    {'key': 'expense_growth_threshold', 'value': '15', 'description': 'Acceptable expense growth (%)'},
    {'key': 'revenue_decline_threshold', 'value': '-10', 'description': 'Revenue decline trigger (%)'},
    {'key': 'attendance_threshold', 'value': '75', 'description': 'Minimum attendance percentage'},
    {'key': 'performance_threshold', 'value': '60', 'description': 'Minimum performance score'},
    {'key': 'task_completion_threshold', 'value': '70', 'description': 'Minimum task completion rate (%)'},
    {'key': 'sales_decline_threshold', 'value': '-10', 'description': 'Sales decline trigger (%)'},
    {'key': 'conversion_rate_threshold', 'value': '20', 'description': 'Minimum conversion rate (%)'},
    {'key': 'complaint_growth_threshold', 'value': '20', 'description': 'Complaint increase trigger (%)'},
    {'key': 'risk_low_max', 'value': '4', 'description': 'Risk score upper limit for LOW classification'},
    {'key': 'risk_medium_max', 'value': '9', 'description': 'Risk score upper limit for MEDIUM classification'},
    {'key': 'risk_high_max', 'value': '16', 'description': 'Risk score upper limit for HIGH classification'},
]


@settings_bp.route('/', methods=['GET'])
@jwt_required()
def list_settings():
    claims = get_jwt()
    org_id = request.args.get('org_id') or claims.get('org_id')

    settings = SystemSetting.query.filter_by(organization_id=org_id if org_id else None).all()
    return jsonify({'settings': [s.to_dict() for s in settings]}), 200


@settings_bp.route('/', methods=['POST'])
@jwt_required()
@roles_required('admin')
def upsert_settings():
    claims = get_jwt()
    org_id = request.json.get('org_id') or claims.get('org_id')
    updates = request.json.get('settings', [])

    for item in updates:
        key = item.get('key')
        value = str(item.get('value', ''))
        existing = SystemSetting.query.filter_by(key=key, organization_id=org_id).first()
        if existing:
            existing.value = value
        else:
            new_setting = SystemSetting(
                key=key, value=value,
                description=item.get('description'),
                organization_id=org_id
            )
            db.session.add(new_setting)

    db.session.commit()
    return jsonify({'message': 'Settings updated'}), 200


@settings_bp.route('/audit-logs', methods=['GET'])
@jwt_required()
@roles_required('admin')
def audit_logs():
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 50))
    logs = AuditLog.query.order_by(AuditLog.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    return jsonify({
        'items': [log.to_dict() for log in logs.items],
        'total': logs.total,
        'pages': logs.pages,
    }), 200

