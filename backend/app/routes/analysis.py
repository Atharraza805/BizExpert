"""Analysis routes – run expert modules and retrieve history"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from app import db
from app.models import AnalysisHistory, Recommendation, RiskAssessment, Notification
from app.expert import (analyze_inventory, analyze_financial,
                        analyze_employee, analyze_sales, analyze_risk)
from app.routes import paginate_query, get_current_user
from datetime import datetime, timezone

analysis_bp = Blueprint('analysis', __name__)


ANALYZERS = {
    'inventory': analyze_inventory,
    'financial': analyze_financial,
    'employee': analyze_employee,
    'sales': analyze_sales,
    'risk': analyze_risk,
}


def _create_notifications(user_id, org_id, recommendations, module):
    """Create notifications for high/critical priority recommendations."""
    for rec in recommendations:
        if rec.get('risk_level') in ('high', 'critical') or rec.get('priority') in ('high', 'critical'):
            severity = 'danger' if rec.get('risk_level') == 'critical' else 'warning'
            notif = Notification(
                user_id=user_id,
                organization_id=org_id,
                title=f"{module.title()} Alert: {rec['rule_id']}",
                message=rec['problem'][:200],
                type=module,
                severity=severity,
            )
            db.session.add(notif)


@analysis_bp.route('/run', methods=['POST'])
@jwt_required()
def run_analysis():
    data = request.get_json() or {}
    module = data.get('module')
    input_data = data.get('input_data', {})
    is_whatif = data.get('is_whatif', False)
    whatif_original_id = data.get('whatif_original_id')

    if module not in ANALYZERS:
        return jsonify({'error': f'Unknown module: {module}. Valid: {list(ANALYZERS.keys())}'}), 400

    user_id = int(get_jwt_identity())
    claims = get_jwt()
    org_id = claims.get('org_id') or input_data.get('organization_id')

    if not org_id:
        return jsonify({'error': 'organization_id is required'}), 400

    try:
        # Run the expert module
        analyzer_fn = ANALYZERS[module]
        if module == 'risk':
            result = analyzer_fn(input_data, org_id=org_id)
        else:
            result = analyzer_fn(input_data)

        # Persist to analysis_history
        history = AnalysisHistory(
            module=module,
            input_data=result['input_data'],
            calculated_data=result.get('calculated_data'),
            is_whatif=is_whatif,
            whatif_original_id=whatif_original_id if is_whatif else None,
            overall_status=result.get('overall_status'),
            risk_level=result.get('risk_level'),
            rules_triggered_count=result.get('rules_triggered_count', 0),
            organization_id=org_id,
            user_id=user_id,
        )
        db.session.add(history)
        db.session.flush()

        # Persist recommendations
        for rec in result.get('recommendations', []):
            r = Recommendation(
                analysis_id=history.id,
                rule_id=rec['rule_id'],
                rule_name=rec['rule_name'],
                problem=rec['problem'],
                action=rec['action'],
                explanation=rec['explanation'],
                priority=rec['priority'],
                risk_level=rec['risk_level'],
                input_values=rec.get('input_values'),
            )
            db.session.add(r)

        # Persist risk assessments (risk module only)
        if module == 'risk':
            for ra in result.get('assessed_risks', []):
                risk_rec = RiskAssessment(
                    analysis_id=history.id,
                    risk_category=ra['risk_category'],
                    risk_name=ra['risk_name'],
                    probability=ra['probability'],
                    impact=ra['impact'],
                    risk_score=ra['risk_score'],
                    classification=ra['classification'],
                    mitigation=ra['mitigation'],
                    explanation=ra.get('explanation'),
                    organization_id=org_id,
                )
                db.session.add(risk_rec)

        # Create notifications if not a what-if
        if not is_whatif:
            _create_notifications(user_id, org_id, result.get('recommendations', []), module)

        db.session.commit()
        result['analysis_id'] = history.id
        return jsonify(result), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@analysis_bp.route('/history', methods=['GET'])
@jwt_required()
def list_history():
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))
    module = request.args.get('module')
    org_id = request.args.get('org_id')
    is_whatif = request.args.get('is_whatif')

    query = AnalysisHistory.query
    if module:
        query = query.filter_by(module=module)
    if org_id:
        query = query.filter_by(organization_id=int(org_id))
    if is_whatif is not None:
        query = query.filter_by(is_whatif=(is_whatif.lower() == 'true'))
    query = query.order_by(AnalysisHistory.created_at.desc())
    return jsonify(paginate_query(query, page, per_page)), 200


@analysis_bp.route('/history/<int:analysis_id>', methods=['GET'])
@jwt_required()
def get_analysis(analysis_id):
    analysis = AnalysisHistory.query.get_or_404(analysis_id)
    return jsonify({'analysis': analysis.to_dict()}), 200


@analysis_bp.route('/history/<int:analysis_id>', methods=['DELETE'])
@jwt_required()
def delete_analysis(analysis_id):
    analysis = AnalysisHistory.query.get_or_404(analysis_id)
    db.session.delete(analysis)
    db.session.commit()
    return jsonify({'message': 'Analysis deleted'}), 200

