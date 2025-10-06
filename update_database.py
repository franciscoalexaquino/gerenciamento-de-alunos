import json
import sys
import os

# Adicionar src ao path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Importar app e modelos
from main import app, db
from models.student import Periodo, Aluno, Nota, Falta

# Carregar dados corretos
with open('/home/ubuntu/students_data_pdfplumber.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

with app.app_context():
    # Limpar dados antigos
    print("Limpando dados antigos...")
    db.session.query(Falta).delete()
    db.session.query(Nota).delete()
    db.session.query(Aluno).delete()
    db.session.commit()
    
    # Buscar período
    period = db.session.query(Periodo).filter_by(numero=2, ano_letivo=2025).first()
    
    if not period:
        print("❌ Período não encontrado!")
        sys.exit(1)
    
    print(f"✅ Período encontrado: {period.numero}º Bimestre - {period.ano_letivo}")
    
    # Inserir alunos e notas
    print(f"\nInserindo {len(data['students'])} alunos...")
    for idx, student_data in enumerate(data['students'], 1):
        student = Aluno(
            nome=student_data['name'],
            periodo_id=period.id,
            media_geral=student_data['average'],
            total_faltas=student_data['total_absences']
        )
        db.session.add(student)
        db.session.flush()
        
        # Adicionar notas
        for subject, grade_value in student_data['grades'].items():
            grade = Nota(
                aluno_id=student.id,
                disciplina=subject,
                valor=grade_value
            )
            db.session.add(grade)
            
            # Adicionar faltas
            absence_value = student_data['absences'].get(subject, 0.0)
            if absence_value > 0:
                absence = Falta(
                    aluno_id=student.id,
                    disciplina=subject,
                    quantidade=absence_value
                )
                db.session.add(absence)
        
        if idx % 10 == 0:
            print(f"  Processados {idx} alunos...")
    
    db.session.commit()
    print(f"\n✅ Banco de dados atualizado com {len(data['students'])} alunos!")
    
    # Verificar THAMIRES
    print("\n=== Verificação ===")
    thamires = db.session.query(Aluno).filter(Aluno.nome.like('%THAMIRES%')).first()
    if thamires:
        print(f"✅ THAMIRES CARVALHO SANTOS:")
        print(f"   Média: {thamires.media_geral}")
        print(f"   Total de Faltas: {thamires.total_faltas}")
        
        # Verificar notas
        notas = db.session.query(Nota).filter_by(aluno_id=thamires.id).all()
        print(f"   Notas cadastradas: {len(notas)}")
        print(f"\n   Primeiras 5 notas:")
        for nota in notas[:5]:
            print(f"      {nota.disciplina}: {nota.valor}")
        
        # Verificar faltas
        faltas = db.session.query(Falta).filter_by(aluno_id=thamires.id).all()
        print(f"\n   Faltas cadastradas: {len(faltas)}")
        for falta in faltas[:5]:
            print(f"      {falta.disciplina}: {falta.quantidade}")
    
    # Verificar total
    total_alunos = db.session.query(Aluno).count()
    total_notas = db.session.query(Nota).count()
    total_faltas = db.session.query(Falta).count()
    print(f"\n✅ Total no banco:")
    print(f"   Alunos: {total_alunos}")
    print(f"   Notas: {total_notas}")
    print(f"   Faltas: {total_faltas}")
