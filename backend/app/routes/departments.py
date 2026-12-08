"""Department routes"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db
from app.models import Department
from app.routes import roles_required, get_current_user, paginate_query

dept_bp = Blueprint('departments', __name__)


@dept_bp.route('/', methods=['GET'])
@jwt_required()
def list_departments():
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 50))
    org_id = request.args.get('org_id')
    query = Department.query
    if org_id:
        query = query.filter_by(organization_id=int(org_id))
    query = query.order_by(Department.name)
    return jsonify(paginate_query(query, page, per_page)), 200


@dept_bp.route('/', methods=['POST'])
@jwt_required()
@roles_required('admin', 'manager')
def create_dept():
    data = request.get_json() or {}
    if not data.get('name') or not data.get('organization_id'):
        return jsonify({'error': 'Name and organization_id are required'}), 400

    dept = Department(
        name=data['name'],
        organization_id=data['organization_id'],
        manager_id=data.get('manager_id'),
        description=data.get('description'),
    )
    db.session.add(dept)
    db.session.commit()
    return jsonify({'department': dept.to_dict()}), 201


@dept_bp.route('/<int:dept_id>', methods=['PUT'])
@jwt_required()
@roles_required('admin', 'manager')
def update_dept(dept_id):
    dept = Department.query.get_or_404(dept_id)
    data = request.get_json() or {}
    for field in ['name', 'manager_id', 'description']:
        if field in data:
            setattr(dept, field, data[field])
    db.session.commit()
    return jsonify({'department': dept.to_dict()}), 200


@dept_bp.route('/<int:dept_id>', methods=['DELETE'])
@jwt_required()
@roles_required('admin')
def delete_dept(dept_id):
    dept = Department.query.get_or_404(dept_id)
    db.session.delete(dept)
    db.session.commit()
    return jsonify({'message': 'Department deleted'}), 200

