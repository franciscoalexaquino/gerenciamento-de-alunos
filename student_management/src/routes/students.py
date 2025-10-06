from flask import Blueprint, request, jsonify, session
from src.models.student import db, Periodo, Aluno, Nota, Falta
import requests
import tempfile
import os
from datetime import datetime
import statistics

students_bp = Blueprint('students', __name__)

def require_auth(f):
    """Decorator para verificar autenticação"""
    from functools import wraps
    
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': 'Não autorizado'}), 401
        return f(*args, **kwargs)
    return decorated_function


@students_bp.route('/periodos', methods=['GET'])
@require_auth
def get_periodos():
    """Listar todos os períodos do usuário"""
    user_id = session.get('user_id')
    periodos = Periodo.query.filter_by(usuario_id=user_id).order_by(Periodo.ano_letivo.desc(), Periodo.numero.desc()).all()
    return jsonify([p.to_dict() for p in periodos]), 200


@students_bp.route('/periodos/<int:periodo_id>', methods=['DELETE'])
@require_auth
def delete_periodo(periodo_id):
    """Excluir um período e todos os seus dados"""
    user_id = session.get('user_id')
    
    # Verificar se o período pertence ao usuário
    periodo = Periodo.query.filter_by(id=periodo_id, usuario_id=user_id).first()
    if not periodo:
        return jsonify({'error': 'Período não encontrado'}), 404
    
    try:
        # Deletar período (cascade irá deletar alunos, notas e faltas)
        db.session.delete(periodo)
        db.session.commit()
        
        return jsonify({'message': 'Período excluído com sucesso'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erro ao excluir período: {str(e)}'}), 500


@students_bp.route('/periodos/<int:periodo_id>/alunos', methods=['GET'])
@require_auth
def get_alunos_periodo(periodo_id):
    """Obter todos os alunos de um período"""
    user_id = session.get('user_id')
    
    # Verificar se o período pertence ao usuário
    periodo = Periodo.query.filter_by(id=periodo_id, usuario_id=user_id).first()
    if not periodo:
        return jsonify({'error': 'Período não encontrado'}), 404
    
    alunos = Aluno.query.filter_by(periodo_id=periodo_id).order_by(Aluno.nome).all()
    
    return jsonify({
        'periodo': periodo.to_dict(),
        'alunos': [a.to_dict() for a in alunos]
    }), 200


@students_bp.route('/alunos/<int:aluno_id>', methods=['GET'])
@require_auth
def get_aluno_details(aluno_id):
    """Obter detalhes completos de um aluno"""
    aluno = Aluno.query.get(aluno_id)
    if not aluno:
        return jsonify({'error': 'Aluno não encontrado'}), 404
    
    # Verificar se o aluno pertence a um período do usuário
    if aluno.periodo.usuario_id != session.get('user_id'):
        return jsonify({'error': 'Não autorizado'}), 401
    
    return jsonify(aluno.to_dict(include_details=True)), 200


@students_bp.route('/alunos/search', methods=['GET'])
@require_auth
def search_alunos():
    """Buscar alunos por nome"""
    nome = request.args.get('nome', '')
    periodo_id = request.args.get('periodo_id')
    user_id = session.get('user_id')
    
    query = Aluno.query.join(Periodo).filter(Periodo.usuario_id == user_id)
    
    if nome:
        query = query.filter(Aluno.nome.ilike(f'%{nome}%'))
    
    if periodo_id:
        query = query.filter(Aluno.periodo_id == periodo_id)
    
    alunos = query.order_by(Aluno.nome).limit(10).all()
    return jsonify([a.to_dict() for a in alunos]), 200


@students_bp.route('/alunos/<nome>/historico', methods=['GET'])
@require_auth
def get_aluno_historico(nome):
    """Obter histórico completo de um aluno em todos os períodos"""
    user_id = session.get('user_id')
    
    # Buscar aluno em todos os períodos do usuário
    alunos = Aluno.query.join(Periodo).filter(
        Periodo.usuario_id == user_id,
        Aluno.nome.ilike(f'%{nome}%')
    ).order_by(Periodo.ano_letivo, Periodo.numero).all()
    
    if not alunos:
        return jsonify({'error': 'Aluno não encontrado'}), 404
    
    historico = []
    for aluno in alunos:
        historico.append({
            'periodo': aluno.periodo.to_dict(),
            'aluno': aluno.to_dict(include_details=True)
        })
    
    return jsonify({
        'nome': alunos[0].nome,
        'historico': historico
    }), 200


@students_bp.route('/periodos/<int:periodo_id>/estatisticas', methods=['GET'])
@require_auth
def get_estatisticas_periodo(periodo_id):
    """Obter estatísticas de um período"""
    user_id = session.get('user_id')
    
    # Verificar se o período pertence ao usuário
    periodo = Periodo.query.filter_by(id=periodo_id, usuario_id=user_id).first()
    if not periodo:
        return jsonify({'error': 'Período não encontrado'}), 404
    
    alunos = Aluno.query.filter_by(periodo_id=periodo_id).all()
    
    if not alunos:
        return jsonify({
            'estatisticas_gerais': {
                'total_alunos': 0,
                'media_turma': 0.0,
                'aprovados': 0,
                'recuperacao': 0,
                'reprovados': 0
            },
            'estatisticas_disciplinas': {}
        }), 200
    
    # Estatísticas gerais
    medias = [aluno.media_geral for aluno in alunos]
    media_turma = sum(medias) / len(medias) if medias else 0.0
    
    aprovados = len([m for m in medias if m >= 6.0])
    recuperacao = len([m for m in medias if 5.0 <= m < 6.0])
    reprovados = len([m for m in medias if m < 5.0])
    
    # Estatísticas por disciplina
    disciplinas = {}
    for aluno in alunos:
        for nota in aluno.notas:
            if nota.disciplina not in disciplinas:
                disciplinas[nota.disciplina] = []
            disciplinas[nota.disciplina].append(nota.valor)
    
    estatisticas_disciplinas = {}
    for disciplina, notas in disciplinas.items():
        if notas:
            estatisticas_disciplinas[disciplina] = {
                'media': round(sum(notas) / len(notas), 2),
                'mediana': round(statistics.median(notas), 2),
                'desvio_padrao': round(statistics.stdev(notas) if len(notas) > 1 else 0, 2),
                'total_alunos': len(notas)
            }
    
    return jsonify({
        'estatisticas_gerais': {
            'total_alunos': len(alunos),
            'media_turma': round(media_turma, 2),
            'aprovados': aprovados,
            'recuperacao': recuperacao,
            'reprovados': reprovados
        },
        'estatisticas_disciplinas': estatisticas_disciplinas
    }), 200


@students_bp.route('/upload-pdf', methods=['POST'])
@require_auth
def upload_pdf():
    """Upload e processamento de PDF"""
    
    if 'pdf' not in request.files:
        return jsonify({'error': 'Nenhum arquivo PDF enviado'}), 400
    
    pdf_file = request.files['pdf']
    periodo = request.form.get('periodo')
    ano_letivo = request.form.get('ano_letivo')
    
    if not pdf_file or pdf_file.filename == '':
        return jsonify({'error': 'Nenhum arquivo selecionado'}), 400
    
    if not periodo or not ano_letivo:
        return jsonify({'error': 'Período e ano letivo são obrigatórios'}), 400
    
    try:
        periodo = int(periodo)
        ano_letivo = int(ano_letivo)
    except ValueError:
        return jsonify({'error': 'Período e ano letivo devem ser números'}), 400
    
    user_id = session.get('user_id')
    
    # Verificar se já existe um período igual
    periodo_existente = Periodo.query.filter_by(
        usuario_id=user_id,
        numero=periodo,
        ano_letivo=ano_letivo
    ).first()
    
    if periodo_existente:
        return jsonify({'error': f'Já existe um {periodo}º bimestre para o ano {ano_letivo}'}), 400
    
    try:
        # Salvar arquivo temporariamente
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
            pdf_file.save(tmp_file.name)
            tmp_path = tmp_file.name
        
        # Processar PDF via API externa
        with open(tmp_path, 'rb') as f:
            files = {'pdf': f}
            response = requests.post('http://localhost:5001/process-pdf', files=files, timeout=30)
        
        # Remover arquivo temporário
        os.unlink(tmp_path)
        
        if response.status_code != 200:
            return jsonify({'error': 'Erro ao processar PDF'}), 500
        
        data = response.json()
        
        if not data.get('success'):
            return jsonify({'error': data.get('error', 'Erro desconhecido ao processar PDF')}), 500
        
        alunos_data = data.get('alunos', [])
        
        if not alunos_data:
            return jsonify({'error': 'Nenhum aluno encontrado no PDF'}), 400
        
        # Criar período
        novo_periodo = Periodo(
            usuario_id=user_id,
            numero=periodo,
            ano_letivo=ano_letivo,
            escola='E.E.F. Virgílio Correia Lima Pereira',
            turma='3º Ano',
            diretor='Diretor da Escola'
        )
        
        db.session.add(novo_periodo)
        db.session.flush()  # Para obter o ID
        
        # Criar alunos, notas e faltas
        for aluno_data in alunos_data:
            aluno = Aluno(
                nome=aluno_data['name'],
                periodo_id=novo_periodo.id,
                media_geral=aluno_data['average'],
                total_faltas=aluno_data['total_absences']
            )
            
            db.session.add(aluno)
            db.session.flush()  # Para obter o ID
            
            # Adicionar notas
            for disciplina, valor in aluno_data['grades'].items():
                nota = Nota(
                    aluno_id=aluno.id,
                    disciplina=disciplina,
                    valor=valor
                )
                db.session.add(nota)
            
            # Adicionar faltas
            for disciplina, quantidade in aluno_data['absences'].items():
                falta = Falta(
                    aluno_id=aluno.id,
                    disciplina=disciplina,
                    quantidade=quantidade
                )
                db.session.add(falta)
        
        db.session.commit()
        
        return jsonify({
            'message': f'{periodo}º Bimestre - {ano_letivo} criado com sucesso!',
            'total_alunos': len(alunos_data),
            'periodo': novo_periodo.to_dict()
        }), 200
        
    except requests.exceptions.RequestException as e:
        return jsonify({'error': f'Erro ao conectar com o serviço de processamento de PDF: {str(e)}'}), 500
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erro interno: {str(e)}'}), 500