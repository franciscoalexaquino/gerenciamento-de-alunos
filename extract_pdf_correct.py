import json

pdf_path = '/home/ubuntu/upload/pdf.pdf'

# Disciplinas corretas (SEM FC e EO)
disciplines = [
    'ARTE', 'BIOLOGIA', 'EDUCAÇÃO FÍSICA', 'FILOSOFIA', 'FÍSICA',
    'GEOGRAFIA', 'HISTÓRIA', 'INGLÊS', 'LÍNGUA PORTUGUESA',
    'MATEMÁTICA', 'QUÍMICA', 'REDAÇÃO', 'SOCIOLOGIA'
]

students_data = []

with pdfplumber.open(pdf_path) as pdf:
    for page_num, page in enumerate(pdf.pages, 1):
        print(f"\n=== Página {page_num} ===")
        
        # Extrair tabela
        tables = page.extract_tables()
