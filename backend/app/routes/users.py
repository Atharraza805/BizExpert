"""User management routes (admin only for most operations)"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db
from app.models import User
from app.routes import roles_required, get_current_user, paginate_query

users_bp = Blueprint('users', __name__)


@users_bp.route('/', methods=['GET'])
@jwt_required()
@roles_required('admin', 'manager')
def list_users():
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))
    role_filter = request.args.get('role')
    org_id = request.args.get('org_id')

    query = User.query
    if role_filter:
        query = query.filter_by(role=role_filter)
    if org_id:
        query = query.filter_by(organization_id=int(org_id))
    query = query.order_by(User.created_at.desc())
    return jsonify(paginate_query(query, page, per_page)), 200


@users_bp.route('/<int:user_id>', methods=['GET'])
@jwt_required()
def get_user(user_id):
    current = get_current_user()
    if current.role not in ('admin', 'manager') and current.id != user_id:
        return jsonify({'error': 'Insufficient permissions'}), 403
    user = User.query.get_or_404(user_id)
    return jsonify({'user': user.to_dict()}), 200


@users_bp.route('/<int:user_id>', methods=['PUT'])
@jwt_required()
def update_user(user_id):
    current = get_current_user()
    if current.role != 'admin' and current.id != user_id:
        return jsonify({'error': 'Insufficient permissions'}), 403

    user = User.query.get_or_404(user_id)
    data = request.get_json() or {}

    if 'full_name' in data:
        user.full_name = data['full_name']
    if 'email' in data and current.role == 'admin':
        user.email = data['email']
    if 'role' in data and current.role == 'admin':
        user.role = data['role']
    if 'is_active' in data and current.role == 'admin':
        user.is_active = data['is_active']
    if 'organization_id' in data and current.role == 'admin':
        user.organization_id = data['organization_id']
    if 'department_id' in data:
        user.department_id = data['department_id']
    if 'avatar_url' in data:
        user.avatar_url = data['avatar_url']

    db.session.commit()
    return jsonify({'user': user.to_dict()}), 200


@users_bp.route('/<int:user_id>', methods=['DELETE'])
@jwt_required()
@roles_required('admin')
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({'message': 'User deleted'}), 200

