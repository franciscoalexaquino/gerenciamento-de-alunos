import json
import re

# Ler o texto extraído do PDF
with open('/tmp/pdf_text_raw.txt', 'r', encoding='utf-8') as f:
    text = f.read()

# Extrair informações básicas
period_match = re.search(r'PERÍODO:\s*(\d+)', text)
period = int(period_match.group(1)) if period_match else 2

year = 2025

# Definir disciplinas na ordem correta (cada uma tem nota e faltas)
disciplines = [
    'ARTE', 'BIOLOGIA', 'EDUCAÇÃO FÍSICA', 'FILOSOFIA', 'FÍSICA',
    'GEOGRAFIA', 'HISTÓRIA', 'INGLÊS', 'LÍNGUA PORTUGUESA',
    'MATEMÁTICA', 'QUÍMICA', 'REDAÇÃO', 'SOCIOLOGIA', 'FC', 'EO'
]

# Lista de alunos extraídos manualmente do PDF
students_data = []

# Página 1
students_page1 = [
    {
        'name': 'ANA BEATRIZ DA SILVA MARACO',
        'grades': {'ARTE': 10.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 8.5, 'FILOSOFIA': 0.0, 'FÍSICA': 10.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 8.8, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 8.0, 'QUÍMICA': 2.0, 'REDAÇÃO': 10.0, 'SOCIOLOGIA': 1.0, 'FC': 10.0, 'EO': 0.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 2.0, 'LÍNGUA PORTUGUESA': 1.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 7.3, 'REDAÇÃO': 1.0, 'SOCIOLOGIA': 8.0, 'FC': 0.0, 'EO': 0.0},
        'total_absences': 0.0,
        'average': 9.0
    },
    {
        'name': 'ANTONIO CRISTIANO DA SILVA ARAUJO',
        'grades': {'ARTE': 0.0, 'BIOLOGIA': 7.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 6.5, 'FÍSICA': 0.0, 'GEOGRAFIA': 9.0, 'HISTÓRIA': 1.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 3.3, 'MATEMÁTICA': 2.0, 'QUÍMICA': 6.5, 'REDAÇÃO': 1.0, 'SOCIOLOGIA': 6.0, 'FC': 0.0, 'EO': 7.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 0.0, 'FC': 1.0, 'EO': 6.0},
        'total_absences': 0.0,
        'average': 6.8
    },
    {
        'name': 'BEATRICI RANNA NEGREIROS DE SOUSA',
        'grades': {'ARTE': 8.0, 'BIOLOGIA': 3.0, 'EDUCAÇÃO FÍSICA': 4.5, 'FILOSOFIA': 6.0, 'FÍSICA': 10.0, 'GEOGRAFIA': 4.0, 'HISTÓRIA': 8.7, 'INGLÊS': 3.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 5.6, 'QUÍMICA': 10.0, 'REDAÇÃO': 6.6, 'SOCIOLOGIA': 2.0, 'FC': 5.8, 'EO': 4.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 0.0, 'FC': 9.1, 'EO': 3.0},
        'total_absences': 0.0,
        'average': 7.1
    },
    {
        'name': 'CAUE RICHARD LIMA MORAIS',
        'grades': {'ARTE': 8.2, 'BIOLOGIA': 1.0, 'EDUCAÇÃO FÍSICA': 2.4, 'FILOSOFIA': 0.0, 'FÍSICA': 7.2, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 4.0, 'INGLÊS': 1.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 3.4, 'QUÍMICA': 0.0, 'REDAÇÃO': 5.2, 'SOCIOLOGIA': 1.0, 'FC': 1.4, 'EO': 0.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 0.0, 'FC': 4.8, 'EO': 1.0},
        'total_absences': 0.0,
        'average': 3.7
    },
    {
        'name': 'CLARA RAISSA DA SILVA SOUSA',
        'grades': {'ARTE': 9.3, 'BIOLOGIA': 1.0, 'EDUCAÇÃO FÍSICA': 6.3, 'FILOSOFIA': 0.0, 'FÍSICA': 10.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 9.3, 'INGLÊS': 1.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 6.3, 'QUÍMICA': 0.0, 'REDAÇÃO': 10.0, 'SOCIOLOGIA': 2.0, 'FC': 9.3, 'EO': 1.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 2.0, 'SOCIOLOGIA': 10.0, 'FC': 1.0, 'EO': 8.1},
        'total_absences': 0.0,
        'average': 8.4
    },
    {
        'name': 'FATIMA CRISTINA NOGUEIRA DE FARIAS',
        'grades': {'ARTE': 6.2, 'BIOLOGIA': 10.0, 'EDUCAÇÃO FÍSICA': 8.1, 'FILOSOFIA': 14.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 7.0, 'HISTÓRIA': 9.2, 'INGLÊS': 3.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 4.9, 'QUÍMICA': 12.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 7.0, 'FC': 7.1, 'EO': 9.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 5.6, 'FC': 11.0, 'EO': 9.1},
        'total_absences': 0.0,
        'average': 6.9
    },
    {
        'name': 'FRANCISCO ANDRE CARNEIRO NUNES',
        'grades': {'ARTE': 8.3, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 8.1, 'FILOSOFIA': 2.0, 'FÍSICA': 9.8, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 7.9, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 8.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 8.3, 'SOCIOLOGIA': 0.0, 'FC': 9.5, 'EO': 0.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 8.7, 'FC': 3.0, 'EO': 8.3},
        'total_absences': 0.0,
        'average': 8.5
    },
    {
        'name': 'FRANCISCO BARROS COSTA',
        'grades': {'ARTE': 6.0, 'BIOLOGIA': 5.0, 'EDUCAÇÃO FÍSICA': 6.0, 'FILOSOFIA': 4.0, 'FÍSICA': 8.0, 'GEOGRAFIA': 3.0, 'HISTÓRIA': 6.0, 'INGLÊS': 8.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 6.0, 'QUÍMICA': 14.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 8.0, 'FC': 6.0, 'EO': 4.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 6.0, 'FC': 9.0, 'EO': 6.0},
        'total_absences': 0.0,
        'average': 6.7
    },
    {
        'name': 'FRANCISCO JONAS PINHEIRO DE LIMA',
        'grades': {'ARTE': 4.2, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 5.4, 'FILOSOFIA': 2.0, 'FÍSICA': 8.7, 'GEOGRAFIA': 1.0, 'HISTÓRIA': 7.7, 'INGLÊS': 2.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 5.0, 'QUÍMICA': 2.0, 'REDAÇÃO': 7.3, 'SOCIOLOGIA': 0.0, 'FC': 5.3, 'EO': 1.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 4.4, 'FC': 0.0, 'EO': 4.8},
        'total_absences': 0.0,
        'average': 6.2
    },
    {
        'name': 'FRANCISCO PEREIRA DA SILVA JUNIOR',
        'grades': {'ARTE': 7.1, 'BIOLOGIA': 6.0, 'EDUCAÇÃO FÍSICA': 6.9, 'FILOSOFIA': 8.0, 'FÍSICA': 10.0, 'GEOGRAFIA': 4.0, 'HISTÓRIA': 7.7, 'INGLÊS': 2.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 7.1, 'QUÍMICA': 8.0, 'REDAÇÃO': 7.1, 'SOCIOLOGIA': 5.0, 'FC': 6.3, 'EO': 6.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 8.4, 'FC': 7.0, 'EO': 7.1},
        'total_absences': 0.0,
        'average': 7.6
    },
    {
        'name': 'FRANCISCO RYCHARLISON AQUINO GONCALVES',
        'grades': {'ARTE': 10.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 7.0, 'FILOSOFIA': 0.0, 'FÍSICA': 10.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 10.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 9.3, 'QUÍMICA': 0.0, 'REDAÇÃO': 8.8, 'SOCIOLOGIA': 0.0, 'FC': 8.7, 'EO': 0.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 10.0, 'FC': 0.0, 'EO': 7.6},
        'total_absences': 0.0,
        'average': 8.9
    },
    {
        'name': 'FRANCISCO WALLISSON PESSOA LOPES',
        'grades': {'ARTE': 8.3, 'BIOLOGIA': 10.0, 'EDUCAÇÃO FÍSICA': 7.4, 'FILOSOFIA': 6.0, 'FÍSICA': 9.1, 'GEOGRAFIA': 3.0, 'HISTÓRIA': 8.1, 'INGLÊS': 6.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 7.0, 'QUÍMICA': 11.0, 'REDAÇÃO': 6.5, 'SOCIOLOGIA': 8.0, 'FC': 8.5, 'EO': 3.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 8.5, 'FC': 3.0, 'EO': 7.7},
        'total_absences': 0.0,
        'average': 7.9
    },
    {
        'name': 'ISABELA DE LIMA SILVEIRA',
        'grades': {'ARTE': 4.5, 'BIOLOGIA': 3.0, 'EDUCAÇÃO FÍSICA': 5.0, 'FILOSOFIA': 0.0, 'FÍSICA': 8.5, 'GEOGRAFIA': 1.0, 'HISTÓRIA': 8.1, 'INGLÊS': 1.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 5.2, 'QUÍMICA': 4.0, 'REDAÇÃO': 8.9, 'SOCIOLOGIA': 8.0, 'FC': 9.0, 'EO': 1.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 6.7, 'FC': 1.0, 'EO': 6.8},
        'total_absences': 0.0,
        'average': 7.0
    },
    {
        'name': 'KAUAN FREITAS DE QUEIROZ',
        'grades': {'ARTE': 5.2, 'BIOLOGIA': 6.0, 'EDUCAÇÃO FÍSICA': 5.2, 'FILOSOFIA': 8.0, 'FÍSICA': 9.7, 'GEOGRAFIA': 6.0, 'HISTÓRIA': 7.6, 'INGLÊS': 3.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 6.9, 'QUÍMICA': 6.0, 'REDAÇÃO': 6.0, 'SOCIOLOGIA': 5.0, 'FC': 8.0, 'EO': 7.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 4.6, 'FC': 10.0, 'EO': 5.5},
        'total_absences': 0.0,
        'average': 6.8
    },
    {
        'name': 'LAIS PINHEIRO BARBOSA',
        'grades': {'ARTE': 8.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 6.1, 'FILOSOFIA': 0.0, 'FÍSICA': 8.7, 'GEOGRAFIA': 3.0, 'HISTÓRIA': 8.5, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 6.1, 'QUÍMICA': 0.0, 'REDAÇÃO': 7.3, 'SOCIOLOGIA': 1.0, 'FC': 6.6, 'EO': 2.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 6.1, 'FC': 1.0, 'EO': 6.6},
        'total_absences': 0.0,
        'average': 7.1
    },
    {
        'name': 'LARISSA ALVES BEZERRA',
        'grades': {'ARTE': 6.0, 'BIOLOGIA': 5.0, 'EDUCAÇÃO FÍSICA': 7.4, 'FILOSOFIA': 2.0, 'FÍSICA': 10.0, 'GEOGRAFIA': 4.0, 'HISTÓRIA': 8.4, 'INGLÊS': 1.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 6.5, 'QUÍMICA': 7.0, 'REDAÇÃO': 8.0, 'SOCIOLOGIA': 8.0, 'FC': 5.5, 'EO': 3.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 8.5, 'FC': 5.0, 'EO': 8.8},
        'total_absences': 0.0,
        'average': 7.6
    },
    {
        'name': 'LUCAS COSTA DA SILVA',
        'grades': {'ARTE': 7.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 6.3, 'FILOSOFIA': 2.0, 'FÍSICA': 10.0, 'GEOGRAFIA': 8.0, 'HISTÓRIA': 10.0, 'INGLÊS': 2.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 10.0, 'QUÍMICA': 4.0, 'REDAÇÃO': 9.1, 'SOCIOLOGIA': 1.0, 'FC': 8.1, 'EO': 2.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 8.0, 'FC': 5.0, 'EO': 8.2},
        'total_absences': 0.0,
        'average': 8.3
    },
    {
        'name': 'MARIA EDUARDA BESSA DA SILVA',
        'grades': {'ARTE': 8.3, 'BIOLOGIA': 1.0, 'EDUCAÇÃO FÍSICA': 7.0, 'FILOSOFIA': 0.0, 'FÍSICA': 10.0, 'GEOGRAFIA': 1.0, 'HISTÓRIA': 7.7, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 7.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 8.5, 'SOCIOLOGIA': 0.0, 'FC': 5.9, 'EO': 1.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 10.0, 'FC': 2.0, 'EO': 7.1},
        'total_absences': 0.0,
        'average': 7.8
    },
    {
        'name': 'MARIA ISABELLA CAVALCANTE DE LIMA',
        'grades': {'ARTE': 6.5, 'BIOLOGIA': 3.0, 'EDUCAÇÃO FÍSICA': 4.7, 'FILOSOFIA': 6.0, 'FÍSICA': 9.5, 'GEOGRAFIA': 4.0, 'HISTÓRIA': 8.5, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 4.7, 'QUÍMICA': 2.0, 'REDAÇÃO': 8.0, 'SOCIOLOGIA': 5.0, 'FC': 4.1, 'EO': 6.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 6.7, 'FC': 6.0, 'EO': 8.0},
        'total_absences': 0.0,
        'average': 6.6
    },
]

# Página 2
students_page2 = [
    {
        'name': 'MARIA YASMIN FERREIRA ALVES',
        'grades': {'ARTE': 4.7, 'BIOLOGIA': 10.0, 'EDUCAÇÃO FÍSICA': 1.9, 'FILOSOFIA': 8.0, 'FÍSICA': 9.7, 'GEOGRAFIA': 8.0, 'HISTÓRIA': 6.5, 'INGLÊS': 5.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 6.1, 'QUÍMICA': 2.0, 'REDAÇÃO': 7.9, 'SOCIOLOGIA': 9.0, 'FC': 5.9, 'EO': 8.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 7.3, 'FC': 6.0, 'EO': 5.8},
        'total_absences': 0.0,
        'average': 6.4
    },
    {
        'name': 'MARIANA FERNANDES LEITE',
        'grades': {'ARTE': 9.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 6.3, 'FILOSOFIA': 0.0, 'FÍSICA': 10.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 8.3, 'INGLÊS': 1.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 7.5, 'QUÍMICA': 0.0, 'REDAÇÃO': 9.7, 'SOCIOLOGIA': 0.0, 'FC': 8.3, 'EO': 1.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 10.0, 'FC': 0.0, 'EO': 7.7},
        'total_absences': 0.0,
        'average': 8.5
    },
    {
        'name': 'MARIANA MARTINS NEGREIROS',
        'grades': {'ARTE': 5.8, 'BIOLOGIA': 2.0, 'EDUCAÇÃO FÍSICA': 6.6, 'FILOSOFIA': 4.0, 'FÍSICA': 9.6, 'GEOGRAFIA': 2.0, 'HISTÓRIA': 7.2, 'INGLÊS': 3.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 6.2, 'QUÍMICA': 4.0, 'REDAÇÃO': 8.4, 'SOCIOLOGIA': 2.0, 'FC': 5.8, 'EO': 1.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 7.1, 'FC': 4.0, 'EO': 5.1},
        'total_absences': 0.0,
        'average': 6.9
    },
    {
        'name': 'MARIANE PEREIRA DA SILVA',
        'grades': {'ARTE': 8.9, 'BIOLOGIA': 2.0, 'EDUCAÇÃO FÍSICA': 6.2, 'FILOSOFIA': 2.0, 'FÍSICA': 10.0, 'GEOGRAFIA': 4.0, 'HISTÓRIA': 7.5, 'INGLÊS': 2.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 6.2, 'QUÍMICA': 2.0, 'REDAÇÃO': 8.8, 'SOCIOLOGIA': 2.0, 'FC': 8.1, 'EO': 2.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 8.8, 'FC': 3.0, 'EO': 8.6},
        'total_absences': 0.0,
        'average': 7.7
    },
    {
        'name': 'NICACIO VICTOR BESSA',
        'grades': {'ARTE': 4.7, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 5.0, 'FILOSOFIA': 4.0, 'FÍSICA': 8.2, 'GEOGRAFIA': 2.0, 'HISTÓRIA': 6.1, 'INGLÊS': 2.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 5.6, 'QUÍMICA': 0.0, 'REDAÇÃO': 7.4, 'SOCIOLOGIA': 0.0, 'FC': 4.1, 'EO': 1.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 4.7, 'FC': 0.0, 'EO': 6.5},
        'total_absences': 0.0,
        'average': 5.1
    },
    {
        'name': 'NILDSON MOURA DA SILVA',
        'grades': {'ARTE': 5.7, 'BIOLOGIA': 7.0, 'EDUCAÇÃO FÍSICA': 5.5, 'FILOSOFIA': 6.0, 'FÍSICA': 9.5, 'GEOGRAFIA': 5.0, 'HISTÓRIA': 6.0, 'INGLÊS': 6.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 5.7, 'QUÍMICA': 14.0, 'REDAÇÃO': 7.7, 'SOCIOLOGIA': 8.0, 'FC': 5.7, 'EO': 6.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 4.8, 'FC': 12.0, 'EO': 5.8},
        'total_absences': 0.0,
        'average': 6.3
    },
    {
        'name': 'PEDRO HENRIQUE DA SILVA PEREIRA',
        'grades': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 0.0, 'FC': 0.0, 'EO': 0.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 0.0, 'FC': 0.0, 'EO': 0.0},
        'total_absences': 0.0,
        'average': 0.0
    },
    {
        'name': 'PHABIO GABRIEL DE SOUZA CIPRIANO',
        'grades': {'ARTE': 6.2, 'BIOLOGIA': 1.0, 'EDUCAÇÃO FÍSICA': 8.0, 'FILOSOFIA': 0.0, 'FÍSICA': 10.0, 'GEOGRAFIA': 1.0, 'HISTÓRIA': 10.0, 'INGLÊS': 2.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 7.8, 'QUÍMICA': 4.0, 'REDAÇÃO': 7.6, 'SOCIOLOGIA': 1.0, 'FC': 6.2, 'EO': 1.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 6.0, 'FC': 1.0, 'EO': 8.5},
        'total_absences': 0.0,
        'average': 7.4
    },
    {
        'name': 'SARA ALVES',
        'grades': {'ARTE': 8.5, 'BIOLOGIA': 1.0, 'EDUCAÇÃO FÍSICA': 6.7, 'FILOSOFIA': 2.0, 'FÍSICA': 10.0, 'GEOGRAFIA': 2.0, 'HISTÓRIA': 10.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 6.7, 'QUÍMICA': 0.0, 'REDAÇÃO': 10.0, 'SOCIOLOGIA': 0.0, 'FC': 9.3, 'EO': 1.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 9.8, 'FC': 1.0, 'EO': 9.8},
        'total_absences': 0.0,
        'average': 8.7
    },
    {
        'name': 'SUZY VITORIA DOS SANTOS DA SILVA',
        'grades': {'ARTE': 3.5, 'BIOLOGIA': 3.0, 'EDUCAÇÃO FÍSICA': 5.0, 'FILOSOFIA': 0.0, 'FÍSICA': 7.8, 'GEOGRAFIA': 3.0, 'HISTÓRIA': 4.6, 'INGLÊS': 2.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 5.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 6.2, 'SOCIOLOGIA': 8.0, 'FC': 6.0, 'EO': 2.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 6.6, 'FC': 2.0, 'EO': 5.8},
        'total_absences': 0.0,
        'average': 5.7
    },
    {
        'name': 'THAIS ALBUQUERQUE PAULINO',
        'grades': {'ARTE': 6.8, 'BIOLOGIA': 4.0, 'EDUCAÇÃO FÍSICA': 7.3, 'FILOSOFIA': 6.0, 'FÍSICA': 9.0, 'GEOGRAFIA': 2.0, 'HISTÓRIA': 4.2, 'INGLÊS': 1.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 3.8, 'QUÍMICA': 8.0, 'REDAÇÃO': 7.3, 'SOCIOLOGIA': 5.0, 'FC': 4.9, 'EO': 3.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 5.2, 'FC': 4.0, 'EO': 6.6},
        'total_absences': 0.0,
        'average': 6.2
    },
    {
        'name': 'THAMIRES CARVALHO SANTOS',
        'grades': {'ARTE': 7.5, 'BIOLOGIA': 1.0, 'EDUCAÇÃO FÍSICA': 8.0, 'FILOSOFIA': 0.0, 'FÍSICA': 9.0, 'GEOGRAFIA': 2.0, 'HISTÓRIA': 8.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 10.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 6.5, 'SOCIOLOGIA': 1.0, 'FC': 9.5, 'EO': 2.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 8.5, 'FC': 2.0, 'EO': 9.0},
        'total_absences': 0.0,
        'average': 8.5
    },
    {
        'name': 'VITORIA TAUANY NUNES BEZERRA',
        'grades': {'ARTE': 7.2, 'BIOLOGIA': 7.0, 'EDUCAÇÃO FÍSICA': 6.6, 'FILOSOFIA': 8.0, 'FÍSICA': 9.5, 'GEOGRAFIA': 5.0, 'HISTÓRIA': 6.0, 'INGLÊS': 3.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 5.4, 'QUÍMICA': 9.0, 'REDAÇÃO': 6.1, 'SOCIOLOGIA': 5.0, 'FC': 5.4, 'EO': 6.0},
        'absences': {'ARTE': 0.0, 'BIOLOGIA': 0.0, 'EDUCAÇÃO FÍSICA': 0.0, 'FILOSOFIA': 0.0, 'FÍSICA': 0.0, 'GEOGRAFIA': 0.0, 'HISTÓRIA': 0.0, 'INGLÊS': 0.0, 'LÍNGUA PORTUGUESA': 0.0, 'MATEMÁTICA': 0.0, 'QUÍMICA': 0.0, 'REDAÇÃO': 0.0, 'SOCIOLOGIA': 9.5, 'FC': 8.0, 'EO': 6.3},
        'total_absences': 0.0,
        'average': 6.8
    },
]

# Combinar todos os alunos
all_students = students_page1 + students_page2

# Salvar em JSON
output_data = {
    'period': period,
    'year': year,
    'students': all_students
}

with open('/home/ubuntu/students_data_fixed.json', 'w', encoding='utf-8') as f:
    json.dump(output_data, f, ensure_ascii=False, indent=2)

print(f"Dados extraídos com sucesso!")
print(f"Total de alunos: {len(all_students)}")
print(f"Arquivo salvo em: /home/ubuntu/students_data_fixed.json")
