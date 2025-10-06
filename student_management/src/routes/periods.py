from flask import request, jsonify
from . import periods_bp
from ..models import db, Period, Student, Discipline, StudentGrade
from ..utils.auth import require_auth
from ..utils.stats import compute_period_stats
from ..utils.pdf import send_pdf_to_service

@periods_bp.get('/periodos')
@require_auth
def list_periods(user):
    periods = Period.query.filter_by(user_id=user.id).order_by(Period.created_at.desc()).all()
    return jsonify([{'id': p.id, 'name': p.name, 'created_at': p.created_at.isoformat()} for p in periods])

@periods_bp.delete('/periodos/<int:period_id>')
@require_auth
def delete_period(user, period_id):
    period = Period.query.filter_by(id=period_id, user_id=user.id).first()
    if not period:
        return jsonify({'error': 'not found'}), 404
    db.session.delete(period)
    db.session.commit()
    return jsonify({'message': 'deleted'})

@periods_bp.post('/upload-pdf')
@require_auth
def upload_pdf(user):
    if 'pdf' not in request.files:
        return jsonify({'error': 'pdf required'}), 400
    period_name = (request.form.get('period_name') or '').strip()
    if not period_name:
        return jsonify({'error': 'period_name required'}), 400

    # Call external PDF service
    pdf_file = request.files['pdf']
    try:
        parsed = send_pdf_to_service(pdf_file)
    except Exception as e:
        return jsonify({'error': 'pdf_service_error', 'details': str(e)}), 502

    if Period.query.filter_by(user_id=user.id, name=period_name).first():
        return jsonify({'error': 'period already exists'}), 409

    period = Period(user_id=user.id, name=period_name)
    db.session.add(period)

    # Ensure disciplines
    name_to_disc = {d.name: d for d in Discipline.query.all()}
    for dname in parsed.get('disciplines', []):
        if dname not in name_to_disc:
            disc = Discipline(name=dname)
            db.session.add(disc)
            db.session.flush()
            name_to_disc[dname] = disc

    # Ensure students, grades
    for s in parsed.get('students', []):
        student = Student.query.filter_by(user_id=user.id, name=s['name']).first()
        if not student:
            student = Student(user_id=user.id, name=s['name'])
            db.session.add(student)
            db.session.flush()
        for dname, vals in s.get('disciplines', {}).items():
            disc = name_to_disc.get(dname)
            if not disc:
                continue
            grade_val = float(vals.get('grade', 0) or 0)
            abs_val = int(vals.get('absences', 0) or 0)
            db.session.add(StudentGrade(
                period=period,
                student=student,
                discipline=disc,
                grade=grade_val,
                absences=abs_val,
            ))

    db.session.commit()
    return jsonify({'message': 'uploaded', 'period_id': period.id})

@periods_bp.get('/periodos/<int:period_id>/estatisticas')
@require_auth
def period_stats(user, period_id):
    period = Period.query.filter_by(id=period_id, user_id=user.id).first()
    if not period:
        return jsonify({'error': 'not found'}), 404
    stats = compute_period_stats(period)
    return jsonify(stats)
