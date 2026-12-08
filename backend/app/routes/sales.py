"""Sales records routes"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import SalesRecord, Customer
from app.routes import paginate_query

sales_bp = Blueprint('sales', __name__)


@sales_bp.route('/', methods=['GET'])
@jwt_required()
def list_sales():
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))
    org_id = request.args.get('org_id')
    year = request.args.get('year')

    query = SalesRecord.query
    if org_id:
        query = query.filter_by(organization_id=int(org_id))
    if year:
        query = query.filter_by(period_year=int(year))
    query = query.order_by(SalesRecord.period_year.desc(), SalesRecord.period_month.desc())
    return jsonify(paginate_query(query, page, per_page)), 200


@sales_bp.route('/', methods=['POST'])
@jwt_required()
def create_record():
    data = request.get_json() or {}
    if not data.get('organization_id'):
        return jsonify({'error': 'organization_id required'}), 400

    record = SalesRecord(
        period_month=int(data.get('period_month', 1)),
        period_year=int(data.get('period_year', 2024)),
        current_sales=float(data.get('current_sales', 0)),
        prev_sales=float(data.get('prev_sales', 0)),
        marketing_expenses=float(data.get('marketing_expenses', 0)),
        prev_marketing_expenses=float(data.get('prev_marketing_expenses', 0)),
        total_customers=int(data.get('total_customers', 0)),
        converted_customers=int(data.get('converted_customers', 0)),
        customer_complaints=int(data.get('customer_complaints', 0)),
        prev_complaints=int(data.get('prev_complaints', 0)),
        feedback_score=float(data.get('feedback_score', 0)),
        prev_feedback_score=float(data.get('prev_feedback_score', 0)),
        notes=data.get('notes'),
        organization_id=data['organization_id'],
        created_by=int(get_jwt_identity()),
    )
    db.session.add(record)
    db.session.commit()
    return jsonify({'record': record.to_dict()}), 201


@sales_bp.route('/<int:record_id>', methods=['GET'])
@jwt_required()
def get_record(record_id):
    record = SalesRecord.query.get_or_404(record_id)
    return jsonify({'record': record.to_dict()}), 200


@sales_bp.route('/<int:record_id>', methods=['PUT'])
@jwt_required()
def update_record(record_id):
    record = SalesRecord.query.get_or_404(record_id)
    data = request.get_json() or {}
    for field in ['current_sales', 'prev_sales', 'marketing_expenses', 'prev_marketing_expenses',
                  'total_customers', 'converted_customers', 'customer_complaints',
                  'prev_complaints', 'feedback_score', 'prev_feedback_score', 'notes']:
        if field in data:
            setattr(record, field, data[field])
    db.session.commit()
    return jsonify({'record': record.to_dict()}), 200


@sales_bp.route('/<int:record_id>', methods=['DELETE'])
@jwt_required()
def delete_record(record_id):
    record = SalesRecord.query.get_or_404(record_id)
    db.session.delete(record)
    db.session.commit()
    return jsonify({'message': 'Record deleted'}), 200


# ── Customer sub-routes ──

@sales_bp.route('/customers', methods=['GET'])
@jwt_required()
def list_customers():
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))
    org_id = request.args.get('org_id')
    query = Customer.query
    if org_id:
        query = query.filter_by(organization_id=int(org_id))
    query = query.order_by(Customer.name)
    return jsonify(paginate_query(query, page, per_page)), 200


@sales_bp.route('/customers', methods=['POST'])
@jwt_required()
def create_customer():
    data = request.get_json() or {}
    if not data.get('name') or not data.get('organization_id'):
        return jsonify({'error': 'name and organization_id required'}), 400
    customer = Customer(
        name=data['name'],
        email=data.get('email'),
        phone=data.get('phone'),
        organization_id=data['organization_id'],
        segment=data.get('segment'),
        is_converted=data.get('is_converted', False),
        feedback_score=data.get('feedback_score'),
        complaints=int(data.get('complaints', 0)),
    )
    db.session.add(customer)
    db.session.commit()
    return jsonify({'customer': customer.to_dict()}), 201

