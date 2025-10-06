from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class Usuario(db.Model):
    __tablename__ = 'usuarios'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Periodo(db.Model):
    __tablename__ = 'periodos'
    
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    numero = db.Column(db.Integer, nullable=False)  # 1, 2, 3, 4 (bimestres)
    ano_letivo = db.Column(db.Integer, nullable=False)
    escola = db.Column(db.String(200))
    turma = db.Column(db.String(200))
    diretor = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relacionamento
    alunos = db.relationship('Aluno', backref='periodo', lazy=True, cascade='all, delete-orphan')
    usuario = db.relationship('Usuario', backref='periodos')
    
    def to_dict(self):
        return {
            'id': self.id,
            'numero': self.numero,
            'ano_letivo': self.ano_letivo,
            'escola': self.escola,
            'turma': self.turma,
            'diretor': self.diretor,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Aluno(db.Model):
    __tablename__ = 'alunos'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(200), nullable=False)
    periodo_id = db.Column(db.Integer, db.ForeignKey('periodos.id'), nullable=False)
    media_geral = db.Column(db.Float, default=0.0)
    total_faltas = db.Column(db.Float, default=0.0)
    
    # Relacionamento
    notas = db.relationship('Nota', backref='aluno', lazy=True, cascade='all, delete-orphan')
    faltas = db.relationship('Falta', backref='aluno', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self, include_details=False):
        data = {
            'id': self.id,
            'nome': self.nome,
            'periodo_id': self.periodo_id,
            'media_geral': self.media_geral,
            'total_faltas': self.total_faltas
        }
        
        if include_details:
            data['notas'] = [nota.to_dict() for nota in self.notas]
            data['faltas'] = [falta.to_dict() for falta in self.faltas]
            
            # Calcular maior e menor nota
            if self.notas:
                notas_validas = [n for n in self.notas if n.valor > 0]
                if notas_validas:
                    maior_nota = max(notas_validas, key=lambda x: x.valor)
                    menor_nota = min(notas_validas, key=lambda x: x.valor)
                    data['maior_nota'] = {
                        'disciplina': maior_nota.disciplina,
                        'valor': maior_nota.valor
                    }
                    data['menor_nota'] = {
                        'disciplina': menor_nota.disciplina,
                        'valor': menor_nota.valor
                    }
        
        return data


class Nota(db.Model):
    __tablename__ = 'notas'
    
    id = db.Column(db.Integer, primary_key=True)
    aluno_id = db.Column(db.Integer, db.ForeignKey('alunos.id'), nullable=False)
    disciplina = db.Column(db.String(100), nullable=False)
    valor = db.Column(db.Float, default=0.0)
    
    def to_dict(self):
        return {
            'id': self.id,
            'disciplina': self.disciplina,
            'valor': self.valor
        }


class Falta(db.Model):
    __tablename__ = 'faltas'
    
    id = db.Column(db.Integer, primary_key=True)
    aluno_id = db.Column(db.Integer, db.ForeignKey('alunos.id'), nullable=False)
    disciplina = db.Column(db.String(100), nullable=False)
    quantidade = db.Column(db.Float, default=0.0)
    
    def to_dict(self):
        return {
            'id': self.id,
            'disciplina': self.disciplina,
            'quantidade': self.quantidade
        }
