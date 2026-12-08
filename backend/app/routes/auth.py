"""Auth routes – login, register, refresh, logout"""

from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import (
    create_access_token, jwt_required, get_jwt_identity, get_jwt
)
from app import db
from app.models import User, AuditLog
from datetime import datetime, timezone

auth_bp = Blueprint('auth', __name__)


def log_action(user_id, action, details=None):
    try:
        log = AuditLog(
            user_id=user_id,
            action=action,
            resource_type='auth',
            details=details,
            ip_address=request.remote_addr,
        )
        db.session.add(log)
        db.session.commit()
    except Exception:
        pass


@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json() or {}
    required = ['username', 'email', 'password', 'full_name']
    for field in required:
        if not data.get(field):
            return jsonify({'error': f'{field} is required'}), 400

    if User.query.filter_by(username=data['username']).first():
        return jsonify({'error': 'Username already exists'}), 409
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already registered'}), 409

    user = User(
        username=data['username'],
        email=data['email'],
        full_name=data['full_name'],
        role=data.get('role', 'employee'),
        organization_id=data.get('organization_id'),
    )
    user.set_password(data['password'])
    db.session.add(user)
    db.session.commit()
    log_action(user.id, 'USER_REGISTERED', {'username': user.username})
    return jsonify({'message': 'Registration successful', 'user': user.to_dict()}), 201


@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    identifier = data.get('username') or data.get('email')
    password = data.get('password')

    if not identifier or not password:
        return jsonify({'error': 'Username/email and password required'}), 400

    user = (User.query.filter_by(username=identifier).first() or
            User.query.filter_by(email=identifier).first())

    if not user or not user.check_password(password):
        return jsonify({'error': 'Invalid credentials'}), 401

    if not user.is_active:
        return jsonify({'error': 'Account is disabled'}), 403

    # Update last login
    user.last_login = datetime.now(timezone.utc).replace(tzinfo=None)
    db.session.commit()

    access_token = create_access_token(
        identity=str(user.id),
        additional_claims={
            'role': user.role,
            'org_id': user.organization_id,
        }
    )
    log_action(user.id, 'USER_LOGIN')
    return jsonify({
        'access_token': access_token,
        'user': user.to_dict(),
    }), 200


@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def me():
    user_id = get_jwt_identity()
    user = User.query.get(int(user_id))
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return jsonify({'user': user.to_dict()}), 200


@auth_bp.route('/change-password', methods=['POST'])
@jwt_required()
def change_password():
    user_id = get_jwt_identity()
    user = User.query.get(int(user_id))
    data = request.get_json() or {}
    old_pw = data.get('old_password')
    new_pw = data.get('new_password')

    if not old_pw or not new_pw:
        return jsonify({'error': 'Both old and new passwords required'}), 400
    if not user.check_password(old_pw):
        return jsonify({'error': 'Current password is incorrect'}), 401
    if len(new_pw) < 6:
        return jsonify({'error': 'New password must be at least 6 characters'}), 400

    user.set_password(new_pw)
    db.session.commit()
    log_action(user.id, 'PASSWORD_CHANGED')
    return jsonify({'message': 'Password updated successfully'}), 200

