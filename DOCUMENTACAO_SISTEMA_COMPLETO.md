# Documentação Técnica Completa

Este documento descreve a arquitetura, endpoints da API, esquema do banco de dados, fluxo de processamento de PDFs e detalhes de implantação.

## Arquitetura
- Backend Flask expõe a API REST (/api/**)
- Serviço de extração de PDF (Flask separado) converte PDF em JSON estruturado
- Frontend React (Vite) consome a API e apresenta dashboards e tabelas
- Banco de dados PostgreSQL (Neon) armazena usuários, períodos, alunos e notas

## Banco de Dados (Modelo Lógico)
- `users(id, username, password_hash, created_at)`
- `periods(id, user_id, name, created_at)`
- `students(id, user_id, name, created_at)`
- `disciplines(id, name)`
- `student_grades(id, period_id, student_id, discipline_id, grade, absences)`

Restrições principais:
- `UNIQUE(users.username)`
- `UNIQUE(periods.user_id, periods.name)`
- `UNIQUE(students.user_id, students.name)`
- `UNIQUE(student_grades.period_id, student_grades.student_id, student_grades.discipline_id)`

## Endpoints

### Autenticação
- POST `/api/auth/register` { username, password }
- POST `/api/auth/login` { username, password }
- POST `/api/auth/logout`
- GET `/api/auth/check-session`

### Períodos
- GET `/api/periodos` → lista períodos do usuário autenticado
- POST `/api/upload-pdf` (multipart: pdf, period_name) → cria período a partir do PDF
- DELETE `/api/periodos/:id` → apaga período e notas associadas

### Alunos
- GET `/api/periodos/:id/alunos` → lista alunos e suas médias/status no período
- GET `/api/alunos/search?q=...` → busca alunos do usuário (por nome)
- GET `/api/alunos/:nome/historico` → histórico do aluno por período
- GET `/api/periodos/:id/estatisticas` → métricas agregadas e médias por disciplina

## Lógica de Negócio
- Status do aluno por média geral: `Aprovado (>=7)`, `Recuperação (>=5 e <7)`, `Reprovado (<5)`
- Estatísticas por período:
  - total de alunos, média da turma, mediana, desvio padrão
  - distribuição por status
  - médias por disciplina

## Serviço de PDF
- Recebe PDF (`multipart/form-data` campo `pdf`)
- Extrai tabela (32 linhas, 13 disciplinas, MG)
- Retorna JSON:
```json
{
  "disciplines": ["Arte", "Biologia", ...],
  "students": [
    {
      "name": "João",
      "disciplines": {
        "Arte": {"grade": 8.5, "absences": 2},
        "Biologia": {"grade": 7.0, "absences": 1}
      },
      "average": 8.2
    }
  ]
}
```

## Segurança
- Hash de senhas com Werkzeug
- Sessões via cookies HTTP-only, SameSite=Lax
- CORS configurado (supports_credentials)
- Validação de entrada nos endpoints
- Isolamento por `user_id` em todas as consultas

## Deploy
- Variáveis de ambiente (backend):
  - `DATABASE_URL` (ex: `postgresql+psycopg://user:pass@host/db`)
  - `SECRET_KEY`
  - `PDF_API_URL` (ex: `http://pdf-service:5001/extract`)
  - `CORS_ORIGINS` (ex: `http://localhost:5173`)
- Execução (prod): `gunicorn -w 2 -b 0.0.0.0:5000 main:app`

## Troubleshooting
- Erro de PDF: confirme 32 alunos e 13 disciplinas (colunas alternadas nota/falta)
- Sem sessão: refazer login
- Gráficos vazios: verificar se existem períodos com alunos
