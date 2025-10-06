import os
import sys
import json

# Adicionar o diretório raiz ao path
sys.path.insert(0, os.path.dirname(__file__))

from src.main import app, db
from src.models.student import Usuario, Periodo, Aluno, Nota, Falta
from werkzeug.security import generate_password_hash

def init_database():
    """Inicializar banco de dados com usuário padrão e dados do PDF"""
    
    with app.app_context():
        # Limpar banco de dados
        db.drop_all()
        db.create_all()
        
        print("Banco de dados criado com sucesso!")
        
        # Criar usuário padrão: professor / 123
        usuario_padrao = Usuario(
            username='professor',
            password=generate_password_hash('123')
        )
        db.session.add(usuario_padrao)
        db.session.commit()
        
        print("Usuário padrão criado: professor / 123")
        
        # Carregar dados do JSON
        json_path = '/home/ubuntu/dados_alunos_periodo2.json'
        
        if not os.path.exists(json_path):
            print(f"Arquivo {json_path} não encontrado!")
            return
        
        with open(json_path, 'r', encoding='utf-8') as f:
            dados = json.load(f)
        
        # Criar período
        periodo = Periodo(
            numero=dados['periodo'],
            ano_letivo=dados['ano_letivo'],
            escola=dados['escola'],
            turma=dados['turma'],
            diretor=dados['diretor']
        )
        db.session.add(periodo)
        db.session.flush()
        
        print(f"Período {dados['periodo']} criado!")
        
        # Adicionar alunos
        for aluno_data in dados['alunos']:
            aluno = Aluno(
                nome=aluno_data['nome'],
                periodo_id=periodo.id,
                media_geral=aluno_data['media_geral'],
                total_faltas=aluno_data['total_faltas']
            )
            db.session.add(aluno)
            db.session.flush()
            
            # Adicionar notas
            for disciplina, valor in aluno_data['notas'].items():
                nota = Nota(
                    aluno_id=aluno.id,
                    disciplina=disciplina,
                    valor=valor
                )
                db.session.add(nota)
            
            # Adicionar faltas
            for disciplina, quantidade in aluno_data['faltas'].items():
                falta = Falta(
                    aluno_id=aluno.id,
                    disciplina=disciplina,
                    quantidade=quantidade
                )
                db.session.add(falta)
        
        db.session.commit()
        
        print(f"Total de {len(dados['alunos'])} alunos adicionados!")
        print("Banco de dados inicializado com sucesso!")


if __name__ == '__main__':
    init_database()
