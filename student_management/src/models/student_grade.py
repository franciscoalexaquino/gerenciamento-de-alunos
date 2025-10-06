from .db import db

class StudentGrade(db.Model):
    __tablename__ = 'student_grades'

    id = db.Column(db.Integer, primary_key=True)
    period_id = db.Column(db.Integer, db.ForeignKey('periods.id'), nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    discipline_id = db.Column(db.Integer, db.ForeignKey('disciplines.id'), nullable=False)
    grade = db.Column(db.Float, nullable=False)
    absences = db.Column(db.Integer, nullable=False, default=0)

    discipline = db.relationship('Discipline')

    __table_args__ = (
        db.UniqueConstraint('period_id', 'student_id', 'discipline_id', name='uq_grade_unique'),
    )
