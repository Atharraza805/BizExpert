"""Financial records routes"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import FinancialRecord
from app.routes import paginate_query

financial_bp = Blueprint('financial', __name__)


@financial_bp.route('/', methods=['GET'])
@jwt_required()
def list_records():
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))
    org_id = request.args.get('org_id')
    year = request.args.get('year')

    query = FinancialRecord.query
    if org_id:
        query = query.filter_by(organization_id=int(org_id))
    if year:
        query = query.filter_by(period_year=int(year))
    query = query.order_by(FinancialRecord.period_year.desc(), FinancialRecord.period_month.desc())
    return jsonify(paginate_query(query, page, per_page)), 200


@financial_bp.route('/', methods=['POST'])
@jwt_required()
def create_record():
    data = request.get_json() or {}
    if not data.get('organization_id'):
        return jsonify({'error': 'organization_id is required'}), 400

    record = FinancialRecord(
        period_month=int(data.get('period_month', 1)),
        period_year=int(data.get('period_year', 2024)),
        monthly_revenue=float(data.get('monthly_revenue', 0)),
        monthly_expenses=float(data.get('monthly_expenses', 0)),
        operating_costs=float(data.get('operating_costs', 0)),
        outstanding_payments=float(data.get('outstanding_payments', 0)),
        prev_revenue=float(data.get('prev_revenue', 0)),
        prev_expenses=float(data.get('prev_expenses', 0)),
        notes=data.get('notes'),
        organization_id=data['organization_id'],
        created_by=int(get_jwt_identity()),
    )
    db.session.add(record)
    db.session.commit()
    return jsonify({'record': record.to_dict()}), 201


@financial_bp.route('/<int:record_id>', methods=['GET'])
@jwt_required()
def get_record(record_id):
    record = FinancialRecord.query.get_or_404(record_id)
    return jsonify({'record': record.to_dict()}), 200


@financial_bp.route('/<int:record_id>', methods=['PUT'])
@jwt_required()
def update_record(record_id):
    record = FinancialRecord.query.get_or_404(record_id)
    data = request.get_json() or {}
    for field in ['monthly_revenue', 'monthly_expenses', 'operating_costs',
                  'outstanding_payments', 'prev_revenue', 'prev_expenses', 'notes']:
        if field in data:
            setattr(record, field, data[field])
    db.session.commit()
    return jsonify({'record': record.to_dict()}), 200


@financial_bp.route('/<int:record_id>', methods=['DELETE'])
@jwt_required()
def delete_record(record_id):
    record = FinancialRecord.query.get_or_404(record_id)
    db.session.delete(record)
    db.session.commit()
    return jsonify({'message': 'Record deleted'}), 200

