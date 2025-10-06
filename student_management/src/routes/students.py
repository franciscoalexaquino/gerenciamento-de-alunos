from flask import request, jsonify
from . import alunos_bp
from ..models import Period, Student, StudentGrade
from ..utils.auth import require_auth


def compute_student_period_average(grades):
    if not grades:
        return 0.0
    return sum(g.grade for g in grades) / len(grades)


def classify_status(avg: float) -> str:
    if avg >= 7.0:
        return 'Aprovado'
    if avg >= 5.0:
        return 'Recuperação'
    return 'Reprovado'


@alunos_bp.get('/periodos/<int:period_id>/alunos')
@require_auth
def list_students(user, period_id):
    period = Period.query.filter_by(id=period_id, user_id=user.id).first()
    if not period:
        return jsonify({'error': 'not found'}), 404
    # eager load
    grades = StudentGrade.query.filter_by(period_id=period.id).all()
    student_id_to_grades = {}
    for g in grades:
        student_id_to_grades.setdefault(g.student_id, []).append(g)
    results = []
    for student_id, s_grades in student_id_to_grades.items():
        student = s_grades[0].student
        avg = compute_student_period_average(s_grades)
        results.append({
            'student_id': student.id,
            'name': student.name,
            'average': round(avg, 2),
            'status': classify_status(avg),
        })
    results.sort(key=lambda x: x['name'])
    return jsonify(results)


@alunos_bp.get('/alunos/search')
@require_auth
def search_students(user):
    q = (request.args.get('q') or '').strip()
    if not q:
        return jsonify([])
    students = Student.query.filter(
        Student.user_id == user.id,
        Student.name.ilike(f'%{q}%')
    ).order_by(Student.name.asc()).limit(25).all()
    return jsonify([{'id': s.id, 'name': s.name} for s in students])


@alunos_bp.get('/alunos/<string:name>/historico')
@require_auth
def student_history(user, name):
    student = Student.query.filter_by(user_id=user.id, name=name).first()
    if not student:
        return jsonify({'error': 'not found'}), 404
    grades = StudentGrade.query.filter_by(student_id=student.id).all()
    period_to_grades = {}
    for g in grades:
        period_to_grades.setdefault(g.period.name, []).append(g)
    history = []
    for period_name, g_list in period_to_grades.items():
        avg = sum(g.grade for g in g_list) / len(g_list)
        history.append({'period': period_name, 'average': round(avg, 2)})
    history.sort(key=lambda x: x['period'])
    return jsonify({'student': {'id': student.id, 'name': student.name}, 'history': history})
