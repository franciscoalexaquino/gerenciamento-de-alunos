"""
Modelo de período letivo
"""

from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Importar db do main.py será feito via import circular
# Por isso vamos usar uma instância global
db = None

def init_db(database):
    global db
    db = database

class Periodo(db.Model):
    __tablename__ = 'periodos'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Relacionamentos
    alunos = db.relationship('Aluno', backref='periodo', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Periodo {self.nome}>'