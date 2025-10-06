from statistics import mean, median, pstdev
from ..models import StudentGrade, Discipline


def compute_period_stats(period):
    grades = StudentGrade.query.filter_by(period_id=period.id).all()
    if not grades:
        return {
            'total_students': 0,
            'class_average': 0,
            'median': 0,
            'std_dev': 0,
            'status_distribution': {'Aprovado': 0, 'Recuperação': 0, 'Reprovado': 0},
            'discipline_averages': {},
        }

    # averages per student
    student_to_grades = {}
    for g in grades:
        student_to_grades.setdefault(g.student_id, []).append(g.grade)

    student_avgs = [sum(gs)/len(gs) for gs in student_to_grades.values() if gs]

    def classify(avg: float) -> str:
        if avg >= 7.0:
            return 'Aprovado'
        if avg >= 5.0:
            return 'Recuperação'
        return 'Reprovado'

    distribution = {'Aprovado': 0, 'Recuperação': 0, 'Reprovado': 0}
    for a in student_avgs:
        distribution[classify(a)] += 1

    # averages per discipline
    discipline_to_grades = {}
    for g in grades:
        discipline_to_grades.setdefault(g.discipline.name, []).append(g.grade)
    discipline_averages = {name: round(mean(vals), 2) for name, vals in discipline_to_grades.items() if vals}

    # population std dev
    std_dev = round(pstdev(student_avgs), 2) if len(student_avgs) > 1 else 0

    return {
        'total_students': len(student_to_grades),
        'class_average': round(mean(student_avgs), 2),
        'median': round(median(student_avgs), 2),
        'std_dev': std_dev,
        'status_distribution': distribution,
        'discipline_averages': discipline_averages,
    }
