"""
Módulo para extração de dados de PDFs de notas escolares
"""
import pdfplumber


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
                    if any(keyword in name.upper() for keyword in ['ARTE', 'BIOLOGIA', 'ESCOLA', 'TURMA', 'PERIODO', 'DIRETOR', 'NOME']):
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
