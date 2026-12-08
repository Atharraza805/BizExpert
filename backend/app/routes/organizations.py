"""Organization routes"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db
from app.models import Organization
from app.routes import roles_required, get_current_user, paginate_query

orgs_bp = Blueprint('organizations', __name__)


@orgs_bp.route('/', methods=['GET'])
@jwt_required()
def list_orgs():
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))
    query = Organization.query.filter_by(is_active=True).order_by(Organization.name)
    return jsonify(paginate_query(query, page, per_page)), 200


@orgs_bp.route('/', methods=['POST'])
@jwt_required()
@roles_required('admin')
def create_org():
    data = request.get_json() or {}
    if not data.get('name'):
        return jsonify({'error': 'Organization name is required'}), 400

    org = Organization(
        name=data['name'],
        industry=data.get('industry'),
        size=data.get('size', 'small'),
        address=data.get('address'),
        phone=data.get('phone'),
        email=data.get('email'),
        website=data.get('website'),
        description=data.get('description'),
    )
    db.session.add(org)
    db.session.commit()
    return jsonify({'organization': org.to_dict()}), 201


@orgs_bp.route('/<int:org_id>', methods=['GET'])
@jwt_required()
def get_org(org_id):
    org = Organization.query.get_or_404(org_id)
    return jsonify({'organization': org.to_dict()}), 200


@orgs_bp.route('/<int:org_id>', methods=['PUT'])
@jwt_required()
@roles_required('admin')
def update_org(org_id):
    org = Organization.query.get_or_404(org_id)
    data = request.get_json() or {}
    for field in ['name', 'industry', 'size', 'address', 'phone', 'email', 'website', 'description', 'is_active']:
        if field in data:
            setattr(org, field, data[field])
    db.session.commit()
    return jsonify({'organization': org.to_dict()}), 200


@orgs_bp.route('/<int:org_id>', methods=['DELETE'])
@jwt_required()
@roles_required('admin')
def delete_org(org_id):
    org = Organization.query.get_or_404(org_id)
    org.is_active = False
    db.session.commit()
    return jsonify({'message': 'Organization deactivated'}), 200

