from flask import Blueprint, request, jsonify, session
from src.models.student import db, Usuario
from werkzeug.security import generate_password_hash, check_password_hash

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login', methods=['POST'])
def login():
    """Endpoint de login"""
    data = request.get_json()
    
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({'error': 'Usuário e senha são obrigatórios'}), 400
    
    username = data['username']
    password = data['password']
    
    # Buscar usuário no banco
    usuario = Usuario.query.filter_by(username=username).first()
    
    if not usuario:
        return jsonify({'error': 'Usuário ou senha inválidos'}), 401
    
    # Verificar senha
    if not check_password_hash(usuario.password, password):
        return jsonify({'error': 'Usuário ou senha inválidos'}), 401
    
    # Criar sessão
    session['user_id'] = usuario.id
    session['username'] = usuario.username
    
    return jsonify({
        'message': 'Login realizado com sucesso',
        'user': usuario.to_dict()
    }), 200


@auth_bp.route('/logout', methods=['POST'])
def logout():
    """Endpoint de logout"""
    session.clear()
    return jsonify({'message': 'Logout realizado com sucesso'}), 200


@auth_bp.route('/check', methods=['GET'])
def check_auth():
    """Verificar se o usuário está autenticado"""
    if 'user_id' in session:
        usuario = Usuario.query.get(session['user_id'])
        if usuario:
            return jsonify({
                'authenticated': True,
                'user': usuario.to_dict()
            }), 200
    
    return jsonify({'authenticated': False}), 200


@auth_bp.route('/register', methods=['POST'])
def register():
    """Endpoint de registro (apenas para criar o usuário inicial)"""
    data = request.get_json()
    
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({'error': 'Usuário e senha são obrigatórios'}), 400
    
    username = data['username']
    password = data['password']
    
    # Verificar se usuário já existe
    if Usuario.query.filter_by(username=username).first():
        return jsonify({'error': 'Usuário já existe'}), 400
    
    # Criar novo usuário
    hashed_password = generate_password_hash(password)
    novo_usuario = Usuario(username=username, password=hashed_password)
    
    db.session.add(novo_usuario)
    db.session.commit()
    
    return jsonify({
        'message': 'Usuário criado com sucesso',
        'user': novo_usuario.to_dict()
    }), 201
