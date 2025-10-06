from functools import wraps
from flask import jsonify, session
from ..models import User


def require_auth(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'error': 'unauthorized'}), 401
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': 'unauthorized'}), 401
        return fn(user, *args, **kwargs)
    return wrapper
