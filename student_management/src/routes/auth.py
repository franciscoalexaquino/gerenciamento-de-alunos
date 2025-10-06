from flask import request, jsonify, session
from . import auth_bp
from ..models import db, User

@auth_bp.post('/register')
def register():
    data = request.get_json(silent=True) or {}
    username = (data.get('username') or '').strip()
    password = (data.get('password') or '').strip()
    if not username or not password:
        return jsonify({'error': 'username and password required'}), 400
    if User.query.filter_by(username=username).first():
        return jsonify({'error': 'username already exists'}), 409
    user = User(username=username)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    session['user_id'] = user.id
    return jsonify({'message': 'registered', 'username': user.username})

@auth_bp.post('/login')
def login():
    data = request.get_json(silent=True) or {}
    username = (data.get('username') or '').strip()
    password = (data.get('password') or '').strip()
    user = User.query.filter_by(username=username).first()
    if not user or not user.check_password(password):
        return jsonify({'error': 'invalid credentials'}), 401
    session['user_id'] = user.id
    return jsonify({'message': 'logged_in', 'username': user.username})

@auth_bp.post('/logout')
def logout():
    session.pop('user_id', None)
    return jsonify({'message': 'logged_out'})

@auth_bp.get('/check-session')
def check_session():
    if 'user_id' in session:
        user = User.query.get(session['user_id'])
        return jsonify({'authenticated': True, 'username': user.username if user else None})
    return jsonify({'authenticated': False})
