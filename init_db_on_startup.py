"""
Script para inicializar banco de dados com usuário padrão
Roda automaticamente no startup
"""
import os
import sys

# Adicionar path do projeto
sys.path.insert(0, os.path.dirname(__file__))

def init_database():
    """Inicializa banco de dados se necessário"""
    from src.main import app, db
    from src.models.student import Usuario, Periodo, Aluno, Nota, Falta
    from werkzeug.security import generate_password_hash
    import json
    
    with app.app_context():
        # Criar tabelas se não existirem
        db.create_all()
        
        # Verificar se já existe algum usuário
        usuario_count = Usuario.query.count()
        
        if usuario_count == 0:
            print("📦 Inicializando banco de dados...")
            
            # Criar usuário padrão
            usuario = Usuario(
                username='professor',
                password=generate_password_hash('123')
            )
            db.session.add(usuario)
            db.session.commit()
            print("✅ Usuário padrão criado: professor / 123")
            
            # Verificar se existe arquivo de dados
            json_path = os.path.join(os.path.dirname(__file__), '..', 'students_data_final.json')
            if os.path.exists(json_path):
                try:
                    with open(json_path, 'r', encoding='utf-8') as f:
                        students_data = json.load(f)
                    
                    # Criar período
                    periodo = Periodo(usuario_id=usuario.id, numero=2, ano_letivo=2025)
                    db.session.add(periodo)
                    db.session.flush()
                    
                    # Adicionar alunos
                    for student_data in students_data:
                        aluno = Aluno(
                            nome=student_data['name'],
                            periodo_id=periodo.id,
                            media_geral=student_data['average'],
                            total_faltas=student_data['total_absences']
                        )
                        db.session.add(aluno)
                        db.session.flush()
                        
                        # Adicionar notas
                        for disciplina, valor in student_data['grades'].items():
                            nota = Nota(aluno_id=aluno.id, disciplina=disciplina, valor=valor)
                            db.session.add(nota)
                        
                        # Adicionar faltas
                        for disciplina, quantidade in student_data['absences'].items():
                            if quantidade > 0:
                                falta = Falta(aluno_id=aluno.id, disciplina=disciplina, quantidade=quantidade)
                                db.session.add(falta)
                    
                    db.session.commit()
                    print(f"✅ Período criado: 2º Bimestre - 2025")
                    print(f"✅ {len(students_data)} alunos adicionados")
                except Exception as e:
                    print(f"⚠️  Erro ao carregar dados iniciais: {e}")
            else:
                print("ℹ️  Arquivo de dados não encontrado, apenas usuário padrão foi criado")
        else:
            print(f"ℹ️  Banco de dados já inicializado ({usuario_count} usuários)")

if __name__ == '__main__':
    init_database()
