#!/usr/bin/env python3
"""
Sistema de Gerenciamento de Desempenho Estudantil
Backend Flask principal
"""

import os
import logging
from flask import Flask, request, jsonify, session, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import requests
import json
from datetime import datetime, timedelta
from functools import wraps

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Inicialização da aplicação
app = Flask(__name__, static_folder='frontend/dist', static_url_path='')

# Configurações
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'postgresql://user:password@localhost/student_management')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=24)

# Extensões
db = SQLAlchemy(app)
CORS(app, supports_credentials=True, origins=['http://localhost:5173', 'https://3dhkilc8gj9e.manus.space'])

# Importar e inicializar modelos
from models.user import User, init_db as init_user_db
from models.periodo import Periodo, init_db as init_periodo_db
from models.aluno import Aluno, init_db as init_aluno_db
from models.nota import Nota, init_db as init_nota_db

# Inicializar modelos com a instância do banco
init_user_db(db)
init_periodo_db(db)
init_aluno_db(db)
init_nota_db(db)

# Criar diretório de uploads
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Decorador para rotas protegidas
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': 'Login required'}), 401
        return f(*args, **kwargs)
    return decorated_function

# Rotas de autenticação
@app.route('/api/auth/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({'error': 'Username and password required'}), 400
        
        if User.query.filter_by(username=username).first():
            return jsonify({'error': 'Username already exists'}), 400
        
        user = User(
            username=username,
            password_hash=generate_password_hash(password)
        )
        
        db.session.add(user)
        db.session.commit()
        
        logger.info(f"New user registered: {username}")
        return jsonify({'message': 'User created successfully'}), 201
        
    except Exception as e:
        logger.error(f"Error in register: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({'error': 'Username and password required'}), 400
        
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            session['user_id'] = user.id
            session['username'] = user.username
            session.permanent = True
            
            logger.info(f"User logged in: {username}")
            return jsonify({
                'message': 'Login successful',
                'user': {
                    'id': user.id,
                    'username': user.username
                }
            }), 200
        else:
            return jsonify({'error': 'Invalid credentials'}), 401
            
    except Exception as e:
        logger.error(f"Error in login: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/auth/logout', methods=['POST'])
def logout():
    username = session.get('username')
    session.clear()
    logger.info(f"User logged out: {username}")
    return jsonify({'message': 'Logout successful'}), 200

@app.route('/api/auth/check-session', methods=['GET'])
def check_session():
    if 'user_id' in session:
        user = User.query.get(session['user_id'])
        if user:
            return jsonify({
                'authenticated': True,
                'user': {
                    'id': user.id,
                    'username': user.username
                }
            }), 200
    
    return jsonify({'authenticated': False}), 200

# Rotas de períodos
@app.route('/api/periodos', methods=['GET'])
@login_required
def get_periodos():
    try:
        user_id = session['user_id']
        periodos = Periodo.query.filter_by(user_id=user_id).order_by(Periodo.created_at.desc()).all()
        
        return jsonify([{
            'id': p.id,
            'nome': p.nome,
            'created_at': p.created_at.isoformat(),
            'total_alunos': len(p.alunos)
        } for p in periodos]), 200
        
    except Exception as e:
        logger.error(f"Error getting periods: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/periodos/<int:periodo_id>', methods=['DELETE'])
@login_required
def delete_periodo(periodo_id):
    try:
        user_id = session['user_id']
        periodo = Periodo.query.filter_by(id=periodo_id, user_id=user_id).first()
        
        if not periodo:
            return jsonify({'error': 'Period not found'}), 404
        
        # Deletar notas associadas
        for aluno in periodo.alunos:
            Nota.query.filter_by(aluno_id=aluno.id).delete()
        
        # Deletar alunos
        Aluno.query.filter_by(periodo_id=periodo_id).delete()
        
        # Deletar período
        db.session.delete(periodo)
        db.session.commit()
        
        logger.info(f"Period deleted: {periodo.nome} by user {session['username']}")
        return jsonify({'message': 'Period deleted successfully'}), 200
        
    except Exception as e:
        logger.error(f"Error deleting period: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

# Rota de upload de PDF
@app.route('/api/upload-pdf', methods=['POST'])
@login_required
def upload_pdf():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        periodo_nome = request.form.get('periodo_nome', 'Período sem nome')
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not file.filename.lower().endswith('.pdf'):
            return jsonify({'error': 'Only PDF files are allowed'}), 400
        
        # Salvar arquivo temporariamente
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Processar PDF via API externa
        pdf_api_url = os.environ.get('PDF_API_URL', 'http://localhost:5001/process-pdf')
        
        try:
            with open(filepath, 'rb') as f:
                files = {'file': f}
                response = requests.post(pdf_api_url, files=files, timeout=30)
                
            if response.status_code != 200:
                return jsonify({'error': 'Failed to process PDF'}), 500
                
            data = response.json()
            students_data = data.get('students', [])
            
            if len(students_data) != 32:
                return jsonify({'error': f'Expected 32 students, found {len(students_data)}'}), 400
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error calling PDF API: {str(e)}")
            return jsonify({'error': 'PDF processing service unavailable'}), 503
        
        finally:
            # Remover arquivo temporário
            if os.path.exists(filepath):
                os.remove(filepath)
        
        # Salvar dados no banco
        user_id = session['user_id']
        periodo = Periodo(nome=periodo_nome, user_id=user_id)
        db.session.add(periodo)
        db.session.flush()  # Para obter o ID
        
        disciplinas = [
            'Arte', 'Biologia', 'Educação Física', 'Filosofia', 'Física',
            'Geografia', 'História', 'Inglês', 'Língua Portuguesa',
            'Matemática', 'Química', 'Redação', 'Sociologia'
        ]
        
        for student_data in students_data:
            aluno = Aluno(
                nome=student_data['nome'],
                media_geral=student_data['media_geral'],
                periodo_id=periodo.id
            )
            db.session.add(aluno)
            db.session.flush()
            
            # Adicionar notas por disciplina
            for i, disciplina in enumerate(disciplinas):
                if i < len(student_data['disciplinas']):
                    disc_data = student_data['disciplinas'][i]
                    nota = Nota(
                        aluno_id=aluno.id,
                        disciplina=disciplina,
                        nota=disc_data['nota'],
                        faltas=disc_data['faltas']
                    )
                    db.session.add(nota)
        
        db.session.commit()
        
        logger.info(f"PDF processed successfully: {periodo_nome} with {len(students_data)} students")
        return jsonify({
            'message': 'PDF processed successfully',
            'periodo_id': periodo.id,
            'total_students': len(students_data)
        }), 200
        
    except Exception as e:
        logger.error(f"Error processing PDF: {str(e)}")
        db.session.rollback()
        return jsonify({'error': 'Internal server error'}), 500

# Rotas de alunos e estatísticas
@app.route('/api/periodos/<int:periodo_id>/alunos', methods=['GET'])
@login_required
def get_alunos(periodo_id):
    try:
        user_id = session['user_id']
        periodo = Periodo.query.filter_by(id=periodo_id, user_id=user_id).first()
        
        if not periodo:
            return jsonify({'error': 'Period not found'}), 404
        
        alunos = []
        for aluno in periodo.alunos:
            # Calcular total de faltas
            total_faltas = sum(nota.faltas for nota in aluno.notas)
            
            # Determinar status
            if aluno.media_geral >= 7.0:
                status = 'Aprovado'
            elif aluno.media_geral >= 5.0:
                status = 'Recuperação'
            else:
                status = 'Reprovado'
            
            alunos.append({
                'id': aluno.id,
                'nome': aluno.nome,
                'media_geral': aluno.media_geral,
                'total_faltas': total_faltas,
                'status': status,
                'notas': [{
                    'disciplina': nota.disciplina,
                    'nota': nota.nota,
                    'faltas': nota.faltas
                } for nota in aluno.notas]
            })
        
        return jsonify(alunos), 200
        
    except Exception as e:
        logger.error(f"Error getting students: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/periodos/<int:periodo_id>/estatisticas', methods=['GET'])
@login_required
def get_estatisticas(periodo_id):
    try:
        user_id = session['user_id']
        periodo = Periodo.query.filter_by(id=periodo_id, user_id=user_id).first()
        
        if not periodo:
            return jsonify({'error': 'Period not found'}), 404
        
        alunos = periodo.alunos
        if not alunos:
            return jsonify({'error': 'No students found'}), 404
        
        # Estatísticas básicas
        medias = [aluno.media_geral for aluno in alunos]
        media_turma = sum(medias) / len(medias)
        
        # Contadores de status
        aprovados = sum(1 for media in medias if media >= 7.0)
        recuperacao = sum(1 for media in medias if 5.0 <= media < 7.0)
        reprovados = sum(1 for media in medias if media < 5.0)
        
        # Média por disciplina
        disciplinas_stats = {}
        for aluno in alunos:
            for nota in aluno.notas:
                if nota.disciplina not in disciplinas_stats:
                    disciplinas_stats[nota.disciplina] = []
                disciplinas_stats[nota.disciplina].append(nota.nota)
        
        media_por_disciplina = {
            disciplina: sum(notas) / len(notas)
            for disciplina, notas in disciplinas_stats.items()
        }
        
        return jsonify({
            'total_alunos': len(alunos),
            'media_turma': round(media_turma, 2),
            'aprovados': aprovados,
            'recuperacao': recuperacao,
            'reprovados': reprovados,
            'media_por_disciplina': {k: round(v, 2) for k, v in media_por_disciplina.items()}
        }), 200
        
    except Exception as e:
        logger.error(f"Error getting statistics: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/alunos/search', methods=['GET'])
@login_required
def search_alunos():
    try:
        query = request.args.get('q', '').strip()
        user_id = session['user_id']
        
        if not query:
            return jsonify([]), 200
        
        # Buscar alunos por nome
        alunos = db.session.query(Aluno).join(Periodo).filter(
            Periodo.user_id == user_id,
            Aluno.nome.ilike(f'%{query}%')
        ).all()
        
        results = []
        for aluno in alunos:
            results.append({
                'id': aluno.id,
                'nome': aluno.nome,
                'media_geral': aluno.media_geral,
                'periodo': aluno.periodo.nome,
                'periodo_id': aluno.periodo.id
            })
        
        return jsonify(results), 200
        
    except Exception as e:
        logger.error(f"Error searching students: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/alunos/<nome>/historico', methods=['GET'])
@login_required
def get_historico_aluno(nome):
    try:
        user_id = session['user_id']
        
        # Buscar todos os registros do aluno
        alunos = db.session.query(Aluno).join(Periodo).filter(
            Periodo.user_id == user_id,
            Aluno.nome.ilike(f'%{nome}%')
        ).order_by(Periodo.created_at.desc()).all()
        
        if not alunos:
            return jsonify({'error': 'Student not found'}), 404
        
        historico = []
        for aluno in alunos:
            total_faltas = sum(nota.faltas for nota in aluno.notas)
            
            historico.append({
                'periodo': aluno.periodo.nome,
                'periodo_id': aluno.periodo.id,
                'media_geral': aluno.media_geral,
                'total_faltas': total_faltas,
                'data': aluno.periodo.created_at.isoformat(),
                'notas': [{
                    'disciplina': nota.disciplina,
                    'nota': nota.nota,
                    'faltas': nota.faltas
                } for nota in aluno.notas]
            })
        
        return jsonify({
            'nome': alunos[0].nome,
            'historico': historico
        }), 200
        
    except Exception as e:
        logger.error(f"Error getting student history: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

# Rota para servir o frontend
@app.route('/')
def serve_frontend():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    try:
        return send_from_directory(app.static_folder, path)
    except:
        return send_from_directory(app.static_folder, 'index.html')

# Inicialização do banco de dados
def init_db():
    """Inicializa o banco de dados e cria usuário padrão"""
    try:
        db.create_all()
        
        # Criar usuário padrão se não existir
        if not User.query.filter_by(username='professor').first():
            default_user = User(
                username='professor',
                password_hash=generate_password_hash('123')
            )
            db.session.add(default_user)
            db.session.commit()
            logger.info("Default user 'professor' created")
        
        logger.info("Database initialized successfully")
        
    except Exception as e:
        logger.error(f"Error initializing database: {str(e)}")

if __name__ == '__main__':
    with app.app_context():
        init_db()
    
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    
    logger.info(f"Starting server on port {port}")
    app.run(host='0.0.0.0', port=port, debug=debug)