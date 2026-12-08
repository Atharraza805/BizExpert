"""Shared utilities for routes"""

from functools import wraps
from flask import jsonify
from flask_jwt_extended import get_jwt_identity, get_jwt, verify_jwt_in_request
from app.models import User


def roles_required(*roles):
    """Decorator: restrict endpoint to certain roles."""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()
            claims = get_jwt()
            if claims.get('role') not in roles:
                return jsonify({'error': 'Insufficient permissions'}), 403
            return fn(*args, **kwargs)
        return wrapper
    return decorator


def get_current_user():
    user_id = get_jwt_identity()
    return User.query.get(int(user_id))


def parse_date(date_str):
    if not date_str:
        return None
    from datetime import date
    try:
        return date.fromisoformat(str(date_str).strip())
    except Exception:
        return None


def paginate_query(query, page, per_page=20):
    """Return a paginated dict for SQLAlchemy queries."""
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    return {
        'items': [item.to_dict() for item in pagination.items],
        'total': pagination.total,
        'page': pagination.page,
        'per_page': pagination.per_page,
        'pages': pagination.pages,
        'has_next': pagination.has_next,
        'has_prev': pagination.has_prev,
    }

