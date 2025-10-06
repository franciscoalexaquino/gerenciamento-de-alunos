from flask import Blueprint, jsonify, session
from src.models.student import db, Periodo, Aluno, Nota, Falta

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/limpar-todos-dados', methods=['POST'])
def limpar_todos_dados():
    """Limpa todos os períodos, alunos, notas e faltas, mantendo apenas usuários"""
    
    # Verificar se usuário está logado
    if 'user_id' not in session:
        return jsonify({'error': 'Não autorizado'}), 401
    
    try:
        # Deletar todas as notas
        notas_deletadas = Nota.query.delete()
        
        # Deletar todas as faltas
        faltas_deletadas = Falta.query.delete()
        
        # Deletar todos os alunos
        alunos_deletados = Aluno.query.delete()
        
        # Deletar todos os períodos
        periodos_deletados = Periodo.query.delete()
        
        db.session.commit()
        
        return jsonify({
            'message': 'Todos os dados foram limpos com sucesso!',
            'periodos_deletados': periodos_deletados,
            'alunos_deletados': alunos_deletados,
            'notas_deletadas': notas_deletadas,
            'faltas_deletadas': faltas_deletadas
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erro ao limpar dados: {str(e)}'}), 500


@admin_bp.route('/limpar-meus-dados', methods=['POST'])
def limpar_meus_dados():
    """Limpa apenas os dados do usuário logado"""
    
    # Verificar se usuário está logado
    if 'user_id' not in session:
        return jsonify({'error': 'Não autorizado'}), 401
    
    user_id = session.get('user_id')
    
    try:
        # Buscar todos os períodos do usuário
        periodos = Periodo.query.filter_by(usuario_id=user_id).all()
        
        periodos_deletados = 0
        alunos_deletados = 0
        notas_deletadas = 0
        faltas_deletadas = 0
        
        for periodo in periodos:
            # Buscar todos os alunos do período
            alunos = Aluno.query.filter_by(periodo_id=periodo.id).all()
            
            for aluno in alunos:
                # Deletar notas e faltas do aluno
                notas_deletadas += Nota.query.filter_by(aluno_id=aluno.id).delete()
                faltas_deletadas += Falta.query.filter_by(aluno_id=aluno.id).delete()
            
            # Deletar alunos do período
            alunos_deletados += Aluno.query.filter_by(periodo_id=periodo.id).delete()
            
            # Deletar período
            db.session.delete(periodo)
            periodos_deletados += 1
        
        db.session.commit()
        
        return jsonify({
            'message': 'Seus dados foram limpos com sucesso!',
            'periodos_deletados': periodos_deletados,
            'alunos_deletados': alunos_deletados,
            'notas_deletadas': notas_deletadas,
            'faltas_deletadas': faltas_deletadas
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erro ao limpar dados: {str(e)}'}), 500


@admin_bp.route('/deletar-usuario/<username>', methods=['DELETE'])
def deletar_usuario(username):
    """Deleta um usuário e todos os seus dados"""
    
    # Verificar se usuário está logado
    if 'user_id' not in session:
        return jsonify({'error': 'Não autorizado'}), 401
    
    from src.models.student import Usuario
    
    try:
        # Buscar usuário
        usuario = Usuario.query.filter_by(username=username).first()
        
        if not usuario:
            return jsonify({'error': f'Usuário {username} não encontrado'}), 404
        
        # Buscar todos os períodos do usuário
        periodos = Periodo.query.filter_by(usuario_id=usuario.id).all()
        
        periodos_deletados = 0
        alunos_deletados = 0
        notas_deletadas = 0
        faltas_deletadas = 0
        
        for periodo in periodos:
            alunos = Aluno.query.filter_by(periodo_id=periodo.id).all()
            
            for aluno in alunos:
                notas_deletadas += Nota.query.filter_by(aluno_id=aluno.id).delete()
                faltas_deletadas += Falta.query.filter_by(aluno_id=aluno.id).delete()
            
            alunos_deletados += Aluno.query.filter_by(periodo_id=periodo.id).delete()
            db.session.delete(periodo)
            periodos_deletados += 1
        
        # Deletar usuário
        db.session.delete(usuario)
        db.session.commit()
        
        return jsonify({
            'message': f'Usuário {username} deletado com sucesso!',
            'periodos_deletados': periodos_deletados,
            'alunos_deletados': alunos_deletados,
            'notas_deletadas': notas_deletadas,
            'faltas_deletadas': faltas_deletadas
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erro ao deletar usuário: {str(e)}'}), 500
