"""Inventory CRUD routes"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Inventory
from app.routes import paginate_query, parse_date
import csv, io

inventory_bp = Blueprint('inventory', __name__)


@inventory_bp.route('/', methods=['GET'])
@jwt_required()
def list_inventory():
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))
    org_id = request.args.get('org_id')
    category = request.args.get('category')

    query = Inventory.query
    if org_id:
        query = query.filter_by(organization_id=int(org_id))
    if category:
        query = query.filter_by(category=category)
    query = query.order_by(Inventory.product_name)
    return jsonify(paginate_query(query, page, per_page)), 200


@inventory_bp.route('/', methods=['POST'])
@jwt_required()
def create_product():
    data = request.get_json() or {}
    if not data.get('product_name') or not data.get('organization_id'):
        return jsonify({'error': 'product_name and organization_id are required'}), 400

    product = Inventory(
        product_name=data['product_name'],
        category=data.get('category'),
        current_stock=float(data.get('current_stock', 0)),
        min_stock=float(data.get('min_stock', 0)),
        max_stock=float(data.get('max_stock', 0)),
        monthly_sales=float(data.get('monthly_sales', 0)),
        avg_daily_demand=float(data.get('avg_daily_demand', 0)),
        unit_price=float(data.get('unit_price', 0)),
        unit=data.get('unit'),
        expiry_date=parse_date(data.get('expiry_date')),
        organization_id=data['organization_id'],
        created_by=int(get_jwt_identity()),
    )
    db.session.add(product)
    db.session.commit()
    return jsonify({'product': product.to_dict()}), 201


@inventory_bp.route('/<int:product_id>', methods=['GET'])
@jwt_required()
def get_product(product_id):
    product = Inventory.query.get_or_404(product_id)
    return jsonify({'product': product.to_dict()}), 200


@inventory_bp.route('/<int:product_id>', methods=['PUT'])
@jwt_required()
def update_product(product_id):
    product = Inventory.query.get_or_404(product_id)
    data = request.get_json() or {}
    for field in ['product_name', 'category', 'current_stock', 'min_stock',
                  'max_stock', 'monthly_sales', 'avg_daily_demand', 'unit_price',
                  'unit', 'expiry_date']:
        if field in data:
            setattr(product, field, data[field])
    db.session.commit()
    return jsonify({'product': product.to_dict()}), 200


@inventory_bp.route('/<int:product_id>', methods=['DELETE'])
@jwt_required()
def delete_product(product_id):
    product = Inventory.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    return jsonify({'message': 'Product deleted'}), 200


@inventory_bp.route('/import-csv', methods=['POST'])
@jwt_required()
def import_csv():
    org_id = request.form.get('organization_id')
    if not org_id or 'file' not in request.files:
        return jsonify({'error': 'organization_id and CSV file required'}), 400

    file = request.files['file']
    stream = io.StringIO(file.stream.read().decode('utf-8'))
    reader = csv.DictReader(stream)
    imported, errors = 0, []

    for i, row in enumerate(reader, 1):
        try:
            product = Inventory(
                product_name=row['product_name'],
                category=row.get('category'),
                current_stock=float(row.get('current_stock', 0)),
                min_stock=float(row.get('min_stock', 0)),
                max_stock=float(row.get('max_stock', 0)),
                monthly_sales=float(row.get('monthly_sales', 0)),
                avg_daily_demand=float(row.get('avg_daily_demand', 0)),
                unit_price=float(row.get('unit_price', 0)),
                expiry_date=parse_date(row.get('expiry_date')),
                organization_id=int(org_id),
                created_by=int(get_jwt_identity()),
            )
            db.session.add(product)
            imported += 1
        except Exception as e:
            errors.append({'row': i, 'error': str(e)})

    db.session.commit()
    return jsonify({'imported': imported, 'errors': errors}), 200

