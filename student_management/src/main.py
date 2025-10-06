import os
import sys
# DON'T CHANGE THIS !!!
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env'))

from flask import Flask, send_from_directory
from flask_cors import CORS
from src.models.student import db
from src.routes.auth import auth_bp
from src.routes.students import students_bp
from src.routes.admin import admin_bp

app = Flask(__name__, static_folder=os.path.join(os.path.dirname(__file__), 'static'))
app.config['SECRET_KEY'] = 'asdf#FGSgvasgf$5$WGT'
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload

# Habilitar CORS
CORS(app, supports_credentials=True)

# Registrar blueprints
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(students_bp, url_prefix='/api')
app.register_blueprint(admin_bp, url_prefix='/api/admin')

# Configurar banco de dados
# Usar PostgreSQL do Neon para persistência permanente
DATABASE_URL = os.environ.get('DATABASE_URL', 'postgresql+pg8000://neondb_owner:npg_GH5OPku2nTWN@ep-icy-heart-ad1jrbwr-pooler.c-2.us-east-1.aws.neon.tech/neondb')
app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()
    
    # Inicializar usuário padrão se necessário
    from src.models.student import Usuario
    from werkzeug.security import generate_password_hash
    import json
    
    if Usuario.query.count() == 0:
        print("📦 Inicializando banco de dados com usuário padrão...")
        usuario = Usuario(username='professor', password=generate_password_hash('123'))
        db.session.add(usuario)
        db.session.commit()
        print("✅ Usuário padrão criado: professor / 123")

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    static_folder_path = app.static_folder
    if static_folder_path is None:
        return "Static folder not configured", 404

    if path != "" and os.path.exists(os.path.join(static_folder_path, path)):
        return send_from_directory(static_folder_path, path)
    else:
        index_path = os.path.join(static_folder_path, 'index.html')
        if os.path.exists(index_path):
            return send_from_directory(static_folder_path, 'index.html')
        else:
            return "index.html not found", 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
