"""
Modelo de nota por disciplina
"""

from flask_sqlalchemy import SQLAlchemy

# Importar db do main.py será feito via import circular
# Por isso vamos usar uma instância global
db = None

def init_db(database):
    global db
    db = database

class Nota(db.Model):
    __tablename__ = 'notas'
    
    id = db.Column(db.Integer, primary_key=True)
    aluno_id = db.Column(db.Integer, db.ForeignKey('alunos.id'), nullable=False)
    disciplina = db.Column(db.String(50), nullable=False)
    nota = db.Column(db.Float, nullable=False)
    faltas = db.Column(db.Integer, default=0)
    
    def __repr__(self):
        return f'<Nota {self.disciplina}: {self.nota}>'