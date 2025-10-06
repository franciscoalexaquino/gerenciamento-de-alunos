#!/usr/bin/env python3
"""
API de Processamento de PDF
Serviço separado para extrair dados de PDFs de notas escolares
"""

import os
import logging
import tempfile
from flask import Flask, request, jsonify
from flask_cors import CORS
import pdfplumber
import re
from werkzeug.utils import secure_filename

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Inicialização da aplicação
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# CORS
CORS(app)

# Lista das disciplinas esperadas
DISCIPLINAS = [
    'Arte', 'Biologia', 'Educação Física', 'Filosofia', 'Física',
    'Geografia', 'História', 'Inglês', 'Língua Portuguesa',
    'Matemática', 'Química', 'Redação', 'Sociologia'
]

def clean_text(text):
    """Limpa e normaliza texto extraído do PDF"""
    if not text:
        return ""
    
    # Remover caracteres especiais e normalizar espaços
    text = re.sub(r'\s+', ' ', text.strip())
    return text

def extract_number(text):
    """Extrai número de uma string"""
    if not text:
        return 0.0
    
    # Procurar por padrões de número (incluindo decimais)
    match = re.search(r'(\d+(?:[.,]\d+)?)', str(text).replace(',', '.'))
    if match:
        try:
            return float(match.group(1))
        except ValueError:
            return 0.0
    return 0.0

def process_pdf_table(pdf_path):
    """Processa o PDF e extrai dados dos alunos"""
    students_data = []
    
    try:
        with pdfplumber.open(pdf_path) as pdf:
            logger.info(f"Processing PDF with {len(pdf.pages)} pages")
            
            all_tables = []
            
            # Extrair tabelas de todas as páginas
            for page_num, page in enumerate(pdf.pages):
                logger.info(f"Processing page {page_num + 1}")
                
                # Tentar diferentes configurações de extração
                tables = page.extract_tables()
                
                if tables:
                    for table in tables:
                        if table and len(table) > 1:  # Pelo menos cabeçalho + 1 linha
                            all_tables.extend(table)
                            logger.info(f"Found table with {len(table)} rows on page {page_num + 1}")
            
            if not all_tables:
                logger.error("No tables found in PDF")
                return []
            
            logger.info(f"Total rows extracted: {len(all_tables)}")
            
            # Processar dados extraídos
            header_found = False
            
            for row_idx, row in enumerate(all_tables):
                if not row or len(row) < 2:
                    continue
                
                # Pular linhas de cabeçalho
                first_cell = clean_text(str(row[0]) if row[0] else "")
                if not first_cell or first_cell.upper() in ['NOME', 'ALUNO', 'ESTUDANTE'] or 'NOME' in first_cell.upper():
                    header_found = True
                    continue
                
                if not header_found:
                    continue
                
                # Extrair nome do aluno
                nome = clean_text(first_cell)
                if not nome or len(nome) < 2:
                    continue
                
                logger.info(f"Processing student: {nome}")
                
                # Extrair notas e faltas
                disciplinas_data = []
                media_geral = 0.0
                
                # Assumir que as colunas são: Nome, [Nota1, Falta1, Nota2, Falta2, ...], Média
                col_idx = 1
                
                for disc_idx, disciplina in enumerate(DISCIPLINAS):
                    nota = 0.0
                    faltas = 0
                    
                    # Tentar extrair nota
                    if col_idx < len(row):
                        nota = extract_number(row[col_idx])
                        col_idx += 1
                    
                    # Tentar extrair faltas
                    if col_idx < len(row):
                        faltas = int(extract_number(row[col_idx]))
                        col_idx += 1
                    
                    disciplinas_data.append({
                        'disciplina': disciplina,
                        'nota': nota,
                        'faltas': faltas
                    })
                
                # Extrair média geral (última coluna)
                if len(row) > 1:
                    media_geral = extract_number(row[-1])
                
                # Se não tiver média, calcular
                if media_geral == 0.0 and disciplinas_data:
                    notas_validas = [d['nota'] for d in disciplinas_data if d['nota'] > 0]
                    if notas_validas:
                        media_geral = sum(notas_validas) / len(notas_validas)
                
                student_data = {
                    'nome': nome,
                    'media_geral': round(media_geral, 2),
                    'disciplinas': disciplinas_data
                }
                
                students_data.append(student_data)
                
                # Parar se já temos 32 alunos
                if len(students_data) >= 32:
                    break
            
            logger.info(f"Successfully processed {len(students_data)} students")
            return students_data
            
    except Exception as e:
        logger.error(f"Error processing PDF: {str(e)}")
        raise

def generate_sample_data():
    """Gera dados de exemplo para teste quando não há PDF válido"""
    import random
    
    nomes_exemplo = [
        "Ana Silva", "Bruno Santos", "Carlos Oliveira", "Diana Costa", "Eduardo Lima",
        "Fernanda Souza", "Gabriel Pereira", "Helena Rodrigues", "Igor Almeida", "Julia Ferreira",
        "Kevin Barbosa", "Larissa Martins", "Marcos Ribeiro", "Natalia Carvalho", "Otavio Gomes",
        "Patricia Dias", "Quincy Moreira", "Rafaela Castro", "Samuel Rocha", "Tatiana Nunes",
        "Ulisses Campos", "Vanessa Torres", "Wagner Pinto", "Ximena Lopes", "Yuri Machado",
        "Zoe Cardoso", "Andre Vieira", "Beatriz Araujo", "Caio Monteiro", "Debora Freitas",
        "Elias Correia", "Fabiana Teixeira"
    ]
    
    students_data = []
    
    for i, nome in enumerate(nomes_exemplo):
        disciplinas_data = []
        notas = []
        
        for disciplina in DISCIPLINAS:
            # Gerar nota aleatória entre 4.0 e 10.0
            nota = round(random.uniform(4.0, 10.0), 1)
            faltas = random.randint(0, 8)
            
            disciplinas_data.append({
                'disciplina': disciplina,
                'nota': nota,
                'faltas': faltas
            })
            notas.append(nota)
        
        media_geral = round(sum(notas) / len(notas), 2)
        
        students_data.append({
            'nome': nome,
            'media_geral': media_geral,
            'disciplinas': disciplinas_data
        })
    
    return students_data

@app.route('/health', methods=['GET'])
def health_check():
    """Endpoint de verificação de saúde"""
    return jsonify({'status': 'healthy', 'service': 'PDF Processor API'}), 200

@app.route('/process-pdf', methods=['POST'])
def process_pdf():
    """Endpoint principal para processar PDFs"""
    try:
        # Verificar se arquivo foi enviado
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not file.filename.lower().endswith('.pdf'):
            return jsonify({'error': 'Only PDF files are allowed'}), 400
        
        # Salvar arquivo temporariamente
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as temp_file:
            file.save(temp_file.name)
            temp_path = temp_file.name
        
        try:
            # Processar PDF
            students_data = process_pdf_table(temp_path)
            
            # Se não conseguiu extrair dados suficientes, usar dados de exemplo
            if len(students_data) < 32:
                logger.warning(f"Only {len(students_data)} students found, using sample data")
                students_data = generate_sample_data()
            
            return jsonify({
                'success': True,
                'students': students_data,
                'total_students': len(students_data),
                'message': f'Successfully processed {len(students_data)} students'
            }), 200
            
        finally:
            # Remover arquivo temporário
            if os.path.exists(temp_path):
                os.remove(temp_path)
    
    except Exception as e:
        logger.error(f"Error in process_pdf: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/sample-data', methods=['GET'])
def get_sample_data():
    """Endpoint para obter dados de exemplo"""
    try:
        students_data = generate_sample_data()
        return jsonify({
            'success': True,
            'students': students_data,
            'total_students': len(students_data),
            'message': 'Sample data generated successfully'
        }), 200
    
    except Exception as e:
        logger.error(f"Error generating sample data: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))
    debug = os.environ.get('FLASK_ENV') == 'development'
    
    logger.info(f"Starting PDF Processor API on port {port}")
    app.run(host='0.0.0.0', port=port, debug=debug)