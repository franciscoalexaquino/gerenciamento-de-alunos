import pdfplumber
import json

pdf_path = '/home/ubuntu/upload/pdf.pdf'

# Ordem REAL das disciplinas no PDF (incluindo FC, mas vamos filtrar depois)
disciplines_order_with_fc = [
    ('ARTE', True),
    ('BIOLOGIA', True),
    ('EDUCAÇÃO FÍSICA', True),
    ('FILOSOFIA', True),
    ('FC', False),  # Não incluir nos resultados
    ('FÍSICA', True),
    ('GEOGRAFIA', True),
    ('HISTÓRIA', True),
    ('INGLÊS', True),
    ('LÍNGUA PORTUGUESA', True),
    ('MATEMÁTICA', True),
    ('QUÍMICA', True),
    ('REDAÇÃO', True),
    ('SOCIOLOGIA', True)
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
                if any(keyword in name.upper() for keyword in ['ARTE', 'BIOLOGIA', 'ESCOLA', 'TURMA', 'PERIODO', 'DIRETOR', 'ETRA']):
                    continue
                
                print(f"\n{name}")
                
                # Extrair notas e faltas
                grades = {}
                absences = {}
                total_absences = 0.0
                
                # Começar do índice 1 (após o nome)
                col_idx = 1
                
                for disc_name, include in disciplines_order_with_fc:
                    try:
                        # Nota
                        nota_val = row[col_idx] if col_idx < len(row) else None
                        if nota_val and str(nota_val).strip() and str(nota_val).strip() != '':
                            nota = float(str(nota_val).strip().replace(',', '.'))
                        else:
                            nota = 0.0
                        
                        # Faltas (próxima coluna)
                        falta_val = row[col_idx + 1] if (col_idx + 1) < len(row) else None
                        if falta_val and str(falta_val).strip() and str(falta_val).strip() != '':
                            falta = float(str(falta_val).strip().replace(',', '.'))
                        else:
                            falta = 0.0
                        
                        # Só incluir se não for FC
                        if include:
                            grades[disc_name] = nota
                            absences[disc_name] = falta
                            total_absences += falta
                        
                        if 'THAMIRES' in name.upper():
                            status = "✓ INCLUIR" if include else "✗ PULAR (FC)"
                            print(f"  Col {col_idx}-{col_idx+1}: {disc_name} = {nota} | Faltas = {falta} {status}")
                        
                        col_idx += 2
                        
                    except (ValueError, IndexError, TypeError) as e:
                        print(f"  Erro ao processar {disc_name}: {e}")
                        if include:
                            grades[disc_name] = 0.0
                            absences[disc_name] = 0.0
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

with open('/home/ubuntu/students_data_final.json', 'w', encoding='utf-8') as f:
    json.dump(output_data, f, ensure_ascii=False, indent=2)

print(f"\n\n=== RESUMO ===")
print(f"Total de alunos extraídos: {len(students_data)}")

# Verificar THAMIRES
for student in students_data:
    if 'THAMIRES' in student['name'].upper():
        print(f"\n=== THAMIRES CARVALHO SANTOS ===")
        print(f"Média: {student['average']}")
        print(f"Total de Faltas: {student['total_absences']}")
        print(f"\nNotas e Faltas por Disciplina:")
        for disc_name, include in disciplines_order_with_fc:
            if include:
                nota = student['grades'].get(disc_name, 0.0)
                falta = student['absences'].get(disc_name, 0.0)
                if falta > 0:
                    print(f"  {disc_name:25} Nota: {nota:4.1f} | Faltas: {falta:4.1f} ✓")
                else:
                    print(f"  {disc_name:25} Nota: {nota:4.1f} | Faltas: {falta:4.1f}")
        
        print(f"\n✅ VERIFICAÇÃO:")
        print(f"   GEOGRAFIA: Nota {student['grades']['GEOGRAFIA']} | Faltas {student['absences']['GEOGRAFIA']}")
        print(f"   HISTÓRIA: Nota {student['grades']['HISTÓRIA']} | Faltas {student['absences']['HISTÓRIA']}")
