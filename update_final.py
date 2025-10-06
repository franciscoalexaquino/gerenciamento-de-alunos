import json
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from main import app, db
from models.student import Periodo, Aluno, Nota, Falta

with open('/home/ubuntu/students_data_final.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

with app.app_context():
    print("Limpando dados antigos...")
    db.session.query(Falta).delete()
    db.session.query(Nota).delete()
    db.session.query(Aluno).delete()
    db.session.commit()
    
    period = db.session.query(Periodo).filter_by(numero=2, ano_letivo=2025).first()
    
    if not period:
        print("Erro: Período não encontrado!")
        sys.exit(1)
    
    print(f"Período: {period.numero} Bimestre - {period.ano_letivo}")
    
    print(f"Inserindo {len(data['students'])} alunos...")
    for idx, student_data in enumerate(data['students'], 1):
        student = Aluno(
            nome=student_data['name'],
            periodo_id=period.id,
            media_geral=student_data['average'],
            total_faltas=student_data['total_absences']
        )
        db.session.add(student)
        db.session.flush()
        
        for subject, grade_value in student_data['grades'].items():
            grade = Nota(
                aluno_id=student.id,
                disciplina=subject,
                valor=grade_value
            )
            db.session.add(grade)
            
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
    print(f"Banco atualizado com {len(data['students'])} alunos!")
    
    thamires = db.session.query(Aluno).filter(Aluno.nome.like('%THAMIRES%')).first()
    if thamires:
        print(f"\nTHAMIRES CARVALHO SANTOS:")
        print(f"  Media: {thamires.media_geral}")
        print(f"  Total de Faltas: {thamires.total_faltas}")
        
        notas = db.session.query(Nota).filter_by(aluno_id=thamires.id).all()
        print(f"  Notas cadastradas: {len(notas)}")
        
        geo = db.session.query(Nota).filter_by(aluno_id=thamires.id, disciplina='GEOGRAFIA').first()
        hist = db.session.query(Nota).filter_by(aluno_id=thamires.id, disciplina='HISTÓRIA').first()
        
        geo_falta = db.session.query(Falta).filter_by(aluno_id=thamires.id, disciplina='GEOGRAFIA').first()
        hist_falta = db.session.query(Falta).filter_by(aluno_id=thamires.id, disciplina='HISTÓRIA').first()
        
        print(f"\n  GEOGRAFIA: Nota {geo.valor if geo else 0} | Faltas {geo_falta.quantidade if geo_falta else 0}")
        print(f"  HISTÓRIA: Nota {hist.valor if hist else 0} | Faltas {hist_falta.quantidade if hist_falta else 0}")
