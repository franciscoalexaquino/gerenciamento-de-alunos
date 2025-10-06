from src.main import app, db
from src.models.student import Usuario, Periodo, Aluno, Nota, Falta
from werkzeug.security import generate_password_hash
import json

with app.app_context():
    # Criar usuário padrão
    usuario_existente = Usuario.query.filter_by(username='professor').first()
    if not usuario_existente:
        usuario = Usuario(
            username='professor',
            password=generate_password_hash('123')
        )
        db.session.add(usuario)
        db.session.commit()
        print("✅ Usuário padrão criado: professor / 123")
        
        # Carregar dados do JSON
        with open('/home/ubuntu/students_data_final.json', 'r', encoding='utf-8') as f:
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
    else:
        print("ℹ️  Usuário padrão já existe")
