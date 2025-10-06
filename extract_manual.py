import pdfplumber
import json

pdf_path = '/home/ubuntu/upload/pdf.pdf'

# Ordem correta das disciplinas (SEM FC e EO)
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
        print(f"\n=== Página {page_num} ===")
        
        tables = page.extract_tables()
        
        if not tables:
            continue
            
        for table in tables:
            for row in table:
                if not row or not row[0] or len(row[0]) < 5:
                    continue
                    
                name = row[0].strip()
                if any(keyword in name.upper() for keyword in ['ARTE', 'BIOLOGIA', 'ESCOLA', 'TURMA', 'PERIODO', 'DIRETOR']):
                    continue
                
                print(f"\n{name}")
                print(f"Total de colunas: {len(row)}")
                
                # Extrair notas e faltas
                grades = {}
                absences = {}
                total_absences = 0.0
                
                # Começar do índice 1 (após o nome)
                # Cada disciplina ocupa 2 colunas: NOTA | FALTAS
                col_idx = 1
                
                for disc in disciplines_order:
                    try:
                        # Nota
                        nota_val = row[col_idx] if col_idx < len(row) else None
                        if nota_val and str(nota_val).strip() and str(nota_val).strip() != '':
                            nota = float(str(nota_val).strip().replace(',', '.'))
                        else:
                            nota = 0.0
                        grades[disc] = nota
                        
                        # Faltas (próxima coluna)
                        falta_val = row[col_idx + 1] if (col_idx + 1) < len(row) else None
                        if falta_val and str(falta_val).strip() and str(falta_val).strip() != '':
                            falta = float(str(falta_val).strip().replace(',', '.'))
                        else:
                            falta = 0.0
                        absences[disc] = falta
                        total_absences += falta
                        
                        if 'THAMIRES' in name.upper():
                            print(f"  Col {col_idx}: {disc} = {nota} | Faltas col {col_idx+1} = {falta}")
                        
                        col_idx += 2
                        
                    except (ValueError, IndexError, TypeError) as e:
                        print(f"  Erro ao processar {disc}: {e}")
                        grades[disc] = 0.0
                        absences[disc] = 0.0
                        col_idx += 2
                
                # Média geral (última coluna)
                try:
                    mg_idx = len(row) - 1
                    if row[mg_idx] and str(row[mg_idx]).strip():
                        average = float(str(row[mg_idx]).strip().replace(',', '.'))
                    else:
                        average = 0.0
                except:
                    valid_grades = [g for g in grades.values() if g > 0]
                    average = sum(valid_grades) / len(valid_grades) if valid_grades else 0.0
                
                print(f"  Média: {average}")
                print(f"  Total de Faltas: {total_absences}")
                
                student = {
                    'name': name,
                    'grades': grades,
                    'absences': absences,
                    'total_absences': total_absences,
                    'average': average
                }
                
                students_data.append(student)

# Salvar dados
output_data = {
    'period': 2,
    'year': 2025,
    'students': students_data
}

with open('/home/ubuntu/students_data_manual.json', 'w', encoding='utf-8') as f:
    json.dump(output_data, f, ensure_ascii=False, indent=2)

print(f"\n\n=== RESUMO ===")
print(f"Total de alunos extraídos: {len(students_data)}")

# Verificar THAMIRES
for student in students_data:
    if 'THAMIRES' in student['name'].upper():
        print(f"\n=== THAMIRES ===")
        print(f"Nome: {student['name']}")
        print(f"Média: {student['average']}")
        print(f"Total de Faltas: {student['total_absences']}")
        print(f"\nNotas e Faltas:")
        for disc in disciplines_order:
            nota = student['grades'][disc]
            falta = student['absences'][disc]
            if falta > 0:
                print(f"  {disc}: {nota} | Faltas: {falta} ✓")
            else:
                print(f"  {disc}: {nota} | Faltas: {falta}")
