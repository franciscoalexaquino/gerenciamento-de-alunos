import json
import sys

# Carregar dados extraídos
with open('/home/ubuntu/students_data_final.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("="*80)
print("VERIFICAÇÃO COMPLETA DE TODOS OS ALUNOS")
print("="*80)
print(f"\nTotal de alunos extraídos: {len(data['students'])}")
print(f"Período: {data['period']}º Bimestre - {data['year']}")
print("\n" + "="*80)

# Disciplinas esperadas (sem FC e EO)
expected_disciplines = [
    'ARTE', 'BIOLOGIA', 'EDUCAÇÃO FÍSICA', 'FILOSOFIA', 'FÍSICA',
    'GEOGRAFIA', 'HISTÓRIA', 'INGLÊS', 'LÍNGUA PORTUGUESA',
    'MATEMÁTICA', 'QUÍMICA', 'REDAÇÃO', 'SOCIOLOGIA'
]

total_errors = 0
students_with_errors = []

for idx, student in enumerate(data['students'], 1):
    print(f"\n{idx}. {student['name']}")
    print(f"   Média: {student['average']:.1f} | Total de Faltas: {student['total_absences']:.1f}")
    
    # Verificar se tem todas as disciplinas
    missing_disciplines = []
    for disc in expected_disciplines:
        if disc not in student['grades']:
            missing_disciplines.append(disc)
    
    # Verificar soma das faltas
    calculated_absences = sum(student['absences'].values())
    if abs(calculated_absences - student['total_absences']) > 0.1:
        print(f"   ⚠️  ERRO: Soma das faltas ({calculated_absences:.1f}) != Total ({student['total_absences']:.1f})")
        total_errors += 1
        students_with_errors.append(student['name'])
    
    if missing_disciplines:
        print(f"   ⚠️  ERRO: Faltam disciplinas: {', '.join(missing_disciplines)}")
        total_errors += 1
        if student['name'] not in students_with_errors:
            students_with_errors.append(student['name'])
    
    # Mostrar disciplinas com faltas
    disciplines_with_absences = [f"{disc}: {abs:.1f}" for disc, abs in student['absences'].items() if abs > 0]
    if disciplines_with_absences:
        print(f"   Faltas: {', '.join(disciplines_with_absences)}")
    
    # Encontrar maior e menor nota
    valid_grades = {disc: grade for disc, grade in student['grades'].items() if grade > 0}
    if valid_grades:
        max_disc = max(valid_grades, key=valid_grades.get)
        min_disc = min(valid_grades, key=valid_grades.get)
        print(f"   Maior: {max_disc} ({valid_grades[max_disc]:.1f}) | Menor: {min_disc} ({valid_grades[min_disc]:.1f})")

print("\n" + "="*80)
print("RESUMO DA VERIFICAÇÃO")
print("="*80)
print(f"Total de alunos verificados: {len(data['students'])}")
print(f"Total de erros encontrados: {total_errors}")

if students_with_errors:
    print(f"\nAlunos com erros ({len(students_with_errors)}):")
    for name in students_with_errors:
        print(f"  - {name}")
else:
    print("\n✅ TODOS OS ALUNOS FORAM EXTRAÍDOS CORRETAMENTE!")

print("\n" + "="*80)
print("ESTATÍSTICAS GERAIS")
print("="*80)

# Calcular estatísticas
total_students = len(data['students'])
total_grades = sum(len([g for g in s['grades'].values() if g > 0]) for s in data['students'])
total_absences_records = sum(len([a for a in s['absences'].values() if a > 0]) for s in data['students'])
avg_class = sum(s['average'] for s in data['students']) / total_students if total_students > 0 else 0
total_absences_sum = sum(s['total_absences'] for s in data['students'])

print(f"Total de notas cadastradas: {total_grades}")
print(f"Total de registros de faltas: {total_absences_records}")
print(f"Média geral da turma: {avg_class:.2f}")
print(f"Total de faltas da turma: {total_absences_sum:.1f}")

# Salvar relatório
with open('/home/ubuntu/relatorio_verificacao.txt', 'w', encoding='utf-8') as f:
    f.write("RELATÓRIO DE VERIFICAÇÃO - EXTRAÇÃO DE DADOS DO PDF\n")
    f.write("="*80 + "\n\n")
    f.write(f"Período: {data['period']}º Bimestre - {data['year']}\n")
    f.write(f"Total de alunos: {total_students}\n")
    f.write(f"Total de notas: {total_grades}\n")
    f.write(f"Total de registros de faltas: {total_absences_records}\n")
    f.write(f"Média da turma: {avg_class:.2f}\n")
    f.write(f"Total de faltas: {total_absences_sum:.1f}\n\n")
    
    if total_errors == 0:
        f.write("✅ TODOS OS DADOS FORAM EXTRAÍDOS CORRETAMENTE!\n")
    else:
        f.write(f"⚠️  {total_errors} erros encontrados\n")
        f.write(f"Alunos com erros: {', '.join(students_with_errors)}\n")

print("\n✅ Relatório salvo em: /home/ubuntu/relatorio_verificacao.txt")
