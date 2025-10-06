from flask import Blueprint

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')
periods_bp = Blueprint('periods', __name__, url_prefix='/api')
alunos_bp = Blueprint('alunos', __name__, url_prefix='/api')

from . import auth, periods, students  # noqa: F401
