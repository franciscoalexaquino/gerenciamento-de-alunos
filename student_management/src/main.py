import os
from flask import Flask, send_from_directory
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from .models import db
from .routes import auth_bp, periods_bp, alunos_bp


def create_app():
    app = Flask(__name__, static_folder='static', static_url_path='/')
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret')

    database_url = os.environ.get('DATABASE_URL', 'sqlite:///local.db')
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Sessions cookie settings for dev
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

    CORS(app, resources={r"/api/*": {"origins": os.environ.get('CORS_ORIGINS', 'http://localhost:5173') }}, supports_credentials=True)

    db.init_app(app)

    with app.app_context():
        db.create_all()

    app.register_blueprint(auth_bp)
    app.register_blueprint(periods_bp)
    app.register_blueprint(alunos_bp)

    @app.get('/')
    def index():
        index_path = os.path.join(app.static_folder or '', 'index.html')
        if os.path.exists(index_path):
            return send_from_directory(app.static_folder, 'index.html')
        return {'message': 'Student Management API running'}

    return app


app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
