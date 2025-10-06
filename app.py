from flask import Flask, request, jsonify
from flask_cors import CORS
import pdfplumber
import tempfile
import os

app = Flask(__name__)
CORS(app)  # Permitir requisições de qualquer origem

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'}), 200

@app.route('/process-pdf', methods=['POST'])
def process_pdf():
    """Processa PDF e retorna dados dos alunos"""
    
    if 'pdf' not in request.files:
        return jsonify({'error': 'Nenhum arquivo PDF enviado'}), 400
    
    pdf_file = request.files['pdf']
    
    if pdf_file.filename == '':
        return jsonify({'error': 'Nome de arquivo vazio'}), 400
    
    if not pdf_file.filename.endswith('.pdf'):
        return jsonify({'error': 'Arquivo deve ser PDF'}), 400
    
    try:
        # Salvar arquivo temporariamente
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
            pdf_file.save(tmp_file.name)
            tmp_path = tmp_file.name
        
        # Extrair dados
        students_data = extract_students_from_pdf(tmp_path)
        
        # Remover arquivo temporário
        os.unlink(tmp_path)
        
        return jsonify({
            'success': True,
            'total_alunos': len(students_data),
            'alunos': students_data
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Erro ao processar PDF: {str(e)}'}), 500


def extract_students_from_pdf(pdf_path):
    """Extrai dados de alunos do PDF"""
    
    # Disciplinas corretas (SEM FC e EO)
    disciplines_order = [
        'ARTE',
        'BIOLOGIA',
        'EDUCAÇÃO FÍSICA',
        'FILOSOFIA',
        'FÍSICA',
        'GEOGRAFIA',
        'HISTÓRIA',
        'INGLÊS',
        'LÍNGUA PORTUGUESA',
        'MATEMÁTICA',
        'QUÍMICA',
        'REDAÇÃO',
        'SOCIOLOGIA'
    ]
    
    students_data = []
    
    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages, 1):
            # Extrair tabelas
            tables = page.extract_tables()
            
            if not tables:
                continue
                
            for table in tables:
                # Pular cabeçalhos
                for row in table:
                    if not row or not row[0] or len(row[0]) < 5:
                        continue
                        
                    # Verificar se é linha de dados (nome de aluno)
                    name = row[0].strip()
                    if any(keyword in name.upper() for keyword in ['ARTE', 'BIOLOGIA', 'ESCOLA', 'TURMA', 'PERIODO', 'DIRETOR']):
                        continue
                    
                    # Extrair notas e faltas
                    grades = {}
                    absences = {}
                    
                    # Começar do índice 1 (após o nome)
                    col_idx = 1
                    total_absences = 0.0
                    
                    for disc in disciplines_order:
                        try:
                            # Nota
                            nota_val = row[col_idx] if col_idx < len(row) else None
                            if nota_val and nota_val.strip():
                                nota = float(nota_val.strip().replace(',', '.'))
                            else:
                                nota = 0.0
                            grades[disc] = nota
                            
                            # Faltas (próxima coluna)
                            falta_val = row[col_idx + 1] if (col_idx + 1) < len(row) else None
                            if falta_val and falta_val.strip():
                                falta = float(falta_val.strip().replace(',', '.'))
                            else:
                                falta = 0.0
                            absences[disc] = falta
                            total_absences += falta
                            
                            col_idx += 2  # Avançar para próxima disciplina (nota + falta)
                            
                        except (ValueError, IndexError) as e:
                            grades[disc] = 0.0
                            absences[disc] = 0.0
                            col_idx += 2
                    
                    # Média geral (última coluna)
                    try:
                        mg_idx = len(row) - 1
                        if row[mg_idx] and row[mg_idx].strip():
                            average = float(row[mg_idx].strip().replace(',', '.'))
                        else:
                            average = 0.0
                    except:
                        # Calcular média manualmente
                        valid_grades = [g for g in grades.values() if g > 0]
                        average = sum(valid_grades) / len(valid_grades) if valid_grades else 0.0
                    
                    student = {
                        'name': name,
                        'grades': grades,
                        'absences': absences,
                        'total_absences': total_absences,
                        'average': average
                    }
                    
                    students_data.append(student)
    
    return students_data


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
