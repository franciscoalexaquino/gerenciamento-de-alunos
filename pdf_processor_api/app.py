import io
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import pdfplumber

app = Flask(__name__)
CORS(app)

EXPECTED_DISCIPLINES = [
    'Arte','Biologia','Educação Física','Filosofia','Física','Geografia','História','Inglês','Língua Portuguesa','Matemática','Química','Redação','Sociologia'
]


def parse_table_from_pdf(file_bytes: bytes):
    # Very simple heuristic parser: expects a single table with columns
    students = []
    with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
        for page in pdf.pages:
            tables = page.extract_tables()
            for tbl in tables or []:
                # assume header-like first row contains NOME and MG
                # skip header
                for row in tbl[1:]:
                    if not row or len(row) < 3:
                        continue
                    name = (row[0] or '').strip()
                    if not name or name.lower() == 'nome':
                        continue
                    # Build discipline map alternating grade, absence
                    disc_map = {}
                    col_idx = 1
                    for dname in EXPECTED_DISCIPLINES:
                        if col_idx + 1 >= len(row):
                            break
                        grade_raw = row[col_idx]
                        abs_raw = row[col_idx + 1]
                        def to_float(x):
                            try:
                                if x is None:
                                    return 0.0
                                return float(str(x).replace(',', '.'))
                            except Exception:
                                return 0.0
                        def to_int(x):
                            try:
                                if x is None:
                                    return 0
                                return int(float(str(x).replace(',', '.')))
                            except Exception:
                                return 0
                        disc_map[dname] = {
                            'grade': to_float(grade_raw),
                            'absences': to_int(abs_raw),
                        }
                        col_idx += 2
                    avg = 0.0
                    if len(row) > col_idx:
                        try:
                            avg = float(str(row[-1]).replace(',', '.'))
                        except Exception:
                            avg = 0.0
                    students.append({'name': name, 'disciplines': disc_map, 'average': avg})
    return {
        'disciplines': EXPECTED_DISCIPLINES,
        'students': students,
    }


@app.post('/extract')
def extract():
    if 'pdf' not in request.files:
        return jsonify({'error': 'pdf required'}), 400
    f = request.files['pdf']
    data = f.read()
    if not data:
        return jsonify({'error': 'empty file'}), 400
    parsed = parse_table_from_pdf(data)
    # Simple validation: expect ~32 students
    if len(parsed['students']) < 20:
        # not failing hard; warn caller
        parsed['warning'] = 'low_student_count'
    return jsonify(parsed)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
