# 🎓 Sistema de Gerenciamento de Desempenho Estudantil

Sistema web completo para gerenciamento e análise de desempenho acadêmico de estudantes, com processamento automático de PDFs, visualização de estatísticas e comparação entre períodos letivos.

## 🌟 Características Principais
- ✅ Processamento Automático de PDF: Upload e extração de dados de 32 alunos
- ✅ Dashboard Interativo: Estatísticas, gráficos e visualizações em tempo real
- ✅ Multi-usuário: Suporte para múltiplos professores com dados isolados
- ✅ Busca Avançada: Encontre alunos e visualize histórico completo
- ✅ Comparação de Períodos: Analise evolução de desempenho
- ✅ Interface Responsiva: Funciona em desktop, tablet e celular
- ✅ Banco de Dados Persistente: Dados salvos permanentemente

## 🚀 Acesso Rápido
- 🌐 Sistema em Produção: `https://3dhkilc8gj9e.manus.space`
- 🔐 Credenciais de Teste: Usuário: `professor` | Senha: `123`

## 🛠️ Tecnologias Utilizadas

### Frontend
- React 18
- Tailwind CSS
- shadcn/ui
- Recharts
- Vite

### Backend
- Flask 3.1.1
- Flask-SQLAlchemy
- PostgreSQL (Neon)
- pdfplumber (via serviço externo)
- Gunicorn

### Infraestrutura
- Banco de dados: PostgreSQL (Neon Cloud)
- Deploy: Manus Platform
- API de PDF: Serviço separado

## 📦 Estrutura do Projeto
```
/
├── student_management/ # Aplicação principal
│  ├── src/
│  │  ├── main.py # Backend Flask
│  │  ├── models/ # Modelos de dados
│  │  ├── routes/ # Rotas da API
│  │  ├── frontend/ # Código React
│  │  └── static/ # Build do frontend
│  └── requirements.txt
│
├── pdf_processor_api/ # API de processamento de PDF
│  ├── app.py
│  └── requirements.txt
│
├── DOCUMENTACAO_SISTEMA_COMPLETO.md # Documentação técnica completa
├── GUIA_RAPIDO_USO.md # Guia rápido para usuários
└── README.md # Este arquivo
```

## 🔌 API Endpoints

### Autenticação
- POST `/api/auth/login` - Login de usuário
- POST `/api/auth/register` - Cadastro de usuário
- POST `/api/auth/logout` - Logout
- GET `/api/auth/check-session` - Verificar sessão

### Períodos
- GET `/api/periodos` - Listar períodos
- POST `/api/upload-pdf` - Upload de PDF
- DELETE `/api/periodos/<id>` - Excluir período

### Alunos
- GET `/api/periodos/<id>/alunos` - Listar alunos
- GET `/api/alunos/search` - Buscar alunos
- GET `/api/alunos/<nome>/historico` - Histórico do aluno
- GET `/api/periodos/<id>/estatisticas` - Estatísticas do período

## 🚀 Como Usar

### Acesso Rápido (Recomendado)
1. Acesse `https://3dhkilc8gj9e.manus.space`
2. Faça login com as credenciais de teste
3. Explore o sistema!

### Instalação Local

Pré-requisitos:
- Python 3.11+
- Node.js 22+
- PostgreSQL (ou Neon)

Backend:
```bash
cd student_management
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cd src
python main.py
```

Frontend:
```bash
cd student_management/src/frontend
npm install
npm run dev
```

API de PDF:
```bash
cd pdf_processor_api
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

## 📝 Formato do PDF esperado
A tabela deve conter:
- Coluna 1: Nome do aluno
- Colunas 2-27: Notas e faltas (alternadas) das 13 disciplinas
- Última coluna: Média geral (MG)

Exemplo:
```
| NOME | ARTE | F | BIO | F | ... | MG |
|------|------|---|-----|---|-----|-----|
| João | 8.5  | 2 | 7.0 | 1 | ... | 8.2 |
```

## 🎓 Licença
Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.
