"""
Modelo de aluno
"""

from flask_sqlalchemy import SQLAlchemy

# Importar db do main.py será feito via import circular
# Por isso vamos usar uma instância global
db = None

def init_db(database):
    global db
    db = database

class Aluno(db.Model):
    __tablename__ = 'alunos'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    media_geral = db.Column(db.Float, nullable=False)
    periodo_id = db.Column(db.Integer, db.ForeignKey('periodos.id'), nullable=False)
    
    # Relacionamentos
    notas = db.relationship('Nota', backref='aluno', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Aluno {self.nome}>'