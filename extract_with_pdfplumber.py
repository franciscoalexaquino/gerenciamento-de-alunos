import pdfplumber
import json
import re

pdf_path = '/home/ubuntu/upload/pdf.pdf'

# Disciplinas na ordem correta
disciplines = [
    'ARTE', 'BIOLOGIA', 'EDUCAÇÃO FÍSICA', 'FILOSOFIA', 'FÍSICA',
    'GEOGRAFIA', 'HISTÓRIA', 'INGLÊS', 'LÍNGUA PORTUGUESA',
    'MATEMÁTICA', 'QUÍMICA', 'REDAÇÃO', 'SOCIOLOGIA', 'FC', 'EO'
]

students_data = []

with pdfplumber.open(pdf_path) as pdf:
    for page_num, page in enumerate(pdf.pages, 1):
        print(f"\n=== Página {page_num} ===")
        
        # Extrair tabela
        tables = page.extract_tables()
        
        if not tables:
            print("Nenhuma tabela encontrada")
            continue
            
        for table_idx, table in enumerate(tables):
            print(f"\nTabela {table_idx + 1}:")
            print(f"Linhas: {len(table)}")
            
            # Pular cabeçalhos (primeiras linhas)
            data_rows = []
            for row in table:
                # Verificar se é linha de dados (começa com nome)
                if row and row[0] and len(row[0]) > 5 and not any(keyword in row[0].upper() for keyword in ['ARTE', 'BIOLOGIA', 'ESCOLA', 'TURMA', 'PERIODO']):
                    data_rows.append(row)
            
            print(f"Linhas de dados: {len(data_rows)}")
            
            # Processar cada linha de aluno
            for row in data_rows:
                if not row or not row[0]:
                    continue
                    
                name = row[0].strip()
                if not name or len(name) < 5:
                    continue
                
                print(f"\nProcessando: {name}")
                print(f"Total de colunas: {len(row)}")
                print(f"Valores: {row[:10]}...")  # Primeiros 10 valores
                
                # Extrair notas e faltas
                # A estrutura é: NOME | ARTE_NOTA | ARTE_FALTAS | BIO_NOTA | BIO_FALTAS | ...
                grades = {}
                absences = {}
                
                # Começar do índice 1 (após o nome)
                col_idx = 1
                for disc in disciplines:
                    try:
                        # Nota
                        nota_val = row[col_idx] if col_idx < len(row) else None
                        if nota_val and nota_val.strip():
                            nota = float(nota_val.strip().replace(',', '.'))
                        else:
                            nota = 0.0
                        grades[disc] = nota
                        
                        # Faltas
                        falta_val = row[col_idx + 1] if (col_idx + 1) < len(row) else None
                        if falta_val and falta_val.strip():
                            falta = float(falta_val.strip().replace(',', '.'))
                        else:
                            falta = 0.0
                        absences[disc] = falta
                        
                        col_idx += 2  # Avançar para próxima disciplina
                    except (ValueError, IndexError) as e:
                        print(f"Erro ao processar {disc}: {e}")
                        grades[disc] = 0.0
                        absences[disc] = 0.0
                        col_idx += 2
                
                # Total de faltas (TF) - penúltima coluna
                try:
                    tf_idx = len(row) - 2
                    if row[tf_idx] and row[tf_idx].strip():
                        total_absences = float(row[tf_idx].strip().replace(',', '.'))
                    else:
                        total_absences = 0.0
                except:
                    total_absences = sum(absences.values())
                
                # Média geral (MG) - última coluna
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
                print(f"Média: {average}, Total faltas: {total_absences}")

# Salvar dados
output_data = {
    'period': 2,
    'year': 2025,
    'students': students_data
}

with open('/home/ubuntu/students_data_pdfplumber.json', 'w', encoding='utf-8') as f:
    json.dump(output_data, f, ensure_ascii=False, indent=2)

print(f"\n\n=== RESUMO ===")
print(f"Total de alunos extraídos: {len(students_data)}")
print(f"Arquivo salvo em: /home/ubuntu/students_data_pdfplumber.json")

# Verificar THAMIRES
for student in students_data:
    if 'THAMIRES' in student['name'].upper():
        print(f"\n=== THAMIRES ===")
        print(f"Nome: {student['name']}")
        print(f"Média: {student['average']}")
        print(f"Notas: {student['grades']}")
