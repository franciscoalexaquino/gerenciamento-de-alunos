"""
Modelo de usuário do sistema
"""

from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Importar db do main.py será feito via import circular
# Por isso vamos usar uma instância global
db = None

def init_db(database):
    global db
    db = database

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relacionamentos
    periodos = db.relationship('Periodo', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<User {self.username}>'