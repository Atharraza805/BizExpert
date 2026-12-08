"""Knowledge Base management routes"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db
from app.models import KnowledgeRule, RuleCondition
from app.routes import roles_required, paginate_query

kb_bp = Blueprint('knowledge_base', __name__)


@kb_bp.route('/', methods=['GET'])
@jwt_required()
def list_rules():
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 50))
    module = request.args.get('module')
    is_active = request.args.get('is_active')

    query = KnowledgeRule.query
    if module:
        query = query.filter_by(module=module)
    if is_active is not None:
        query = query.filter_by(is_active=(is_active.lower() == 'true'))
    query = query.order_by(KnowledgeRule.module, KnowledgeRule.rule_id)

    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    return jsonify({
        'items': [r.to_dict() for r in pagination.items],
        'total': pagination.total,
        'page': pagination.page,
        'pages': pagination.pages,
    }), 200


@kb_bp.route('/<int:rule_id>', methods=['GET'])
@jwt_required()
def get_rule(rule_id):
    rule = KnowledgeRule.query.get_or_404(rule_id)
    return jsonify({'rule': rule.to_dict()}), 200


@kb_bp.route('/', methods=['POST'])
@jwt_required()
@roles_required('admin')
def create_rule():
    data = request.get_json() or {}
    required = ['rule_id', 'rule_name', 'module', 'recommendation', 'explanation_template']
    for f in required:
        if not data.get(f):
            return jsonify({'error': f'{f} is required'}), 400

    if KnowledgeRule.query.filter_by(rule_id=data['rule_id']).first():
        return jsonify({'error': 'Rule ID already exists'}), 409

    rule = KnowledgeRule(
        rule_id=data['rule_id'],
        rule_name=data['rule_name'],
        module=data['module'],
        description=data.get('description'),
        recommendation=data['recommendation'],
        explanation_template=data['explanation_template'],
        priority=data.get('priority', 'medium'),
        risk_level=data.get('risk_level', 'medium'),
        is_active=data.get('is_active', True),
    )
    db.session.add(rule)
    db.session.flush()

    for cond_data in data.get('conditions', []):
        cond = RuleCondition(
            rule_id_fk=rule.id,
            field_name=cond_data['field_name'],
            operator=cond_data['operator'],
            value=float(cond_data['value']),
            logical_op=cond_data.get('logical_op', 'AND'),
            sequence=cond_data.get('sequence', 0),
        )
        db.session.add(cond)

    db.session.commit()
    return jsonify({'rule': rule.to_dict()}), 201


@kb_bp.route('/<int:rule_id>', methods=['PUT'])
@jwt_required()
@roles_required('admin')
def update_rule(rule_id):
    rule = KnowledgeRule.query.get_or_404(rule_id)
    data = request.get_json() or {}

    for field in ['rule_name', 'module', 'description', 'recommendation',
                  'explanation_template', 'priority', 'risk_level', 'is_active']:
        if field in data:
            setattr(rule, field, data[field])

    if 'conditions' in data:
        # Replace all conditions
        RuleCondition.query.filter_by(rule_id_fk=rule.id).delete()
        for cond_data in data['conditions']:
            cond = RuleCondition(
                rule_id_fk=rule.id,
                field_name=cond_data['field_name'],
                operator=cond_data['operator'],
                value=float(cond_data['value']),
                logical_op=cond_data.get('logical_op', 'AND'),
                sequence=cond_data.get('sequence', 0),
            )
            db.session.add(cond)

    db.session.commit()
    # Reload with fresh conditions
    db.session.refresh(rule)
    return jsonify({'rule': rule.to_dict()}), 200


@kb_bp.route('/<int:rule_id>', methods=['DELETE'])
@jwt_required()
@roles_required('admin')
def delete_rule(rule_id):
    rule = KnowledgeRule.query.get_or_404(rule_id)
    db.session.delete(rule)
    db.session.commit()
    return jsonify({'message': 'Rule deleted'}), 200


@kb_bp.route('/<int:rule_id>/toggle', methods=['POST'])
@jwt_required()
@roles_required('admin')
def toggle_rule(rule_id):
    rule = KnowledgeRule.query.get_or_404(rule_id)
    rule.is_active = not rule.is_active
    db.session.commit()
    return jsonify({'rule': rule.to_dict()}), 200

