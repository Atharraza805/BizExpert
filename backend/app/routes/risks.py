"""Risk assessment routes"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db
from app.models import RiskAssessment
from app.routes import paginate_query

risks_bp = Blueprint('risks', __name__)


@risks_bp.route('/', methods=['GET'])
@jwt_required()
def list_risks():
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))
    org_id = request.args.get('org_id')
    classification = request.args.get('classification')

    query = RiskAssessment.query
    if org_id:
        query = query.filter_by(organization_id=int(org_id))
    if classification:
        query = query.filter_by(classification=classification)
    query = query.order_by(RiskAssessment.risk_score.desc())
    return jsonify(paginate_query(query, page, per_page)), 200


@risks_bp.route('/summary', methods=['GET'])
@jwt_required()
def risk_summary():
    org_id = request.args.get('org_id')
    query = RiskAssessment.query
    if org_id:
        query = query.filter_by(organization_id=int(org_id))

    risks = query.all()
    summary = {
        'total': len(risks),
        'critical': sum(1 for r in risks if r.classification == 'critical'),
        'high': sum(1 for r in risks if r.classification == 'high'),
        'medium': sum(1 for r in risks if r.classification == 'medium'),
        'low': sum(1 for r in risks if r.classification == 'low'),
        'by_category': {},
    }
    for risk in risks:
        cat = risk.risk_category
        if cat not in summary['by_category']:
            summary['by_category'][cat] = 0
        summary['by_category'][cat] += 1

    return jsonify(summary), 200

