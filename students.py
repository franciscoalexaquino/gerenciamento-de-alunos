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
    
    return jsonify(aluno.to_dict(include_details=True)), 200


@students_bp.route('/alunos/search', methods=['GET'])
@require_auth
def search_alunos():
    """Buscar alunos por nome"""
    nome = request.args.get('nome', '')
    periodo_id = request.args.get('periodo_id')
    
    query = Aluno.query
    
    if nome:
        query = query.filter(Aluno.nome.ilike(f'%{nome}%'))
    
    if periodo_id:
