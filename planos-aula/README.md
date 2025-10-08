# Sistema de Gerenciamento de Planos de Aula

Um sistema completo para professores criarem, editarem e gerenciarem seus planos de aula de forma organizada e eficiente.

## 🚀 Funcionalidades

### ✅ Funcionalidades Implementadas
- **Dashboard Interativo**: Visão geral com estatísticas e planos recentes
- **CRUD Completo**: Criar, visualizar, editar e excluir planos de aula
- **Formulário Avançado**: Campos para objetivos, conteúdo, metodologia, recursos, avaliação e tags
- **Sistema de Filtros**: Busca por título, disciplina, série e status
- **Visualização Detalhada**: Interface limpa para visualizar planos completos
- **Categorização**: Organização por disciplinas e séries
- **Status de Planos**: Rascunho, Finalizado, Aplicado
- **Tags Personalizadas**: Sistema de etiquetas para melhor organização
- **Relatórios**: Estatísticas e métricas dos planos criados
- **Interface Responsiva**: Design moderno e adaptável a diferentes dispositivos
- **Persistência Local**: Dados salvos no localStorage do navegador

### 🎯 Recursos Principais
- **Interface Intuitiva**: Design limpo e fácil de usar
- **Organização por Disciplinas**: Matemática, História, Biologia, etc.
- **Diferentes Séries**: Ensino Fundamental e Médio
- **Sistema de Status**: Controle do progresso dos planos
- **Busca Avançada**: Filtros múltiplos para encontrar planos rapidamente
- **Dados de Exemplo**: Planos pré-cadastrados para demonstração

## 🛠️ Tecnologias Utilizadas

- **Frontend**: React 18 com TypeScript
- **Estilização**: Tailwind CSS
- **Ícones**: Lucide React
- **Backend**: JSON Server (para desenvolvimento)
- **Persistência**: LocalStorage + JSON Server
- **Build**: Create React App

## 📦 Instalação e Execução

### Pré-requisitos
- Node.js (versão 14 ou superior)
- npm ou yarn

### Passos para executar

1. **Clone ou acesse o projeto**:
   ```bash
   cd /workspace/planos-aula
   ```

2. **Instale as dependências**:
   ```bash
   npm install
   ```

3. **Execute o projeto**:
   
   **Opção 1 - Apenas Frontend (com localStorage)**:
   ```bash
   npm start
   ```
   
   **Opção 2 - Frontend + Backend JSON Server**:
   ```bash
   npm run dev
   ```

4. **Acesse a aplicação**:
   - Frontend: http://localhost:3000
   - Backend (se usando JSON Server): http://localhost:3001

## 📱 Como Usar

### Dashboard
- Visualize estatísticas gerais dos seus planos
- Acesse planos recentes rapidamente
- Veja distribuição por disciplinas

### Criar Novo Plano
1. Clique em "Novo Plano" na sidebar
2. Preencha os campos obrigatórios (título, disciplina, série, etc.)
3. Adicione objetivos, recursos e tags conforme necessário
4. Salve como rascunho ou marque como finalizado

### Gerenciar Planos
- **Visualizar**: Clique no ícone de olho para ver detalhes completos
- **Editar**: Use o ícone de lápis para modificar um plano
- **Excluir**: Clique no ícone de lixeira (com confirmação)
- **Filtrar**: Use a barra de busca e filtros para encontrar planos específicos

### Organização
- **Por Disciplina**: Acesse a seção "Disciplinas" para ver planos agrupados
- **Por Status**: Use filtros rápidos na sidebar (Rascunhos, Finalizados, Aplicados)
- **Por Tags**: Organize com etiquetas personalizadas

## 🎨 Interface

### Componentes Principais
- **Header**: Navegação principal com logo e perfil do usuário
- **Sidebar**: Menu lateral com navegação e filtros rápidos
- **Dashboard**: Página inicial com estatísticas e visão geral
- **Lista de Planos**: Grid responsivo com cards dos planos
- **Formulário**: Interface completa para criação/edição
- **Visualização**: Layout detalhado para leitura de planos

### Design System
- **Cores**: Paleta azul como cor primária
- **Tipografia**: Hierarquia clara com diferentes tamanhos
- **Espaçamento**: Sistema consistente baseado no Tailwind
- **Componentes**: Botões, cards, formulários e modais padronizados

## 📊 Estrutura de Dados

### Plano de Aula
```typescript
interface PlanoAula {
  id: string;
  titulo: string;
  disciplina: string;
  serie: string;
  duracao: number; // em minutos
  objetivos: string[];
  conteudo: string;
  metodologia: string;
  recursos: string[];
  avaliacao: string;
  observacoes?: string;
  dataCriacao: string;
  dataUltimaEdicao: string;
  status: 'rascunho' | 'finalizado' | 'aplicado';
  tags: string[];
}
```

## 🔧 Personalização

### Disciplinas
Edite o array `disciplinas` em `src/components/PlanoForm.tsx` para adicionar/remover disciplinas:
```typescript
const disciplinas = [
  'Matemática', 'Português', 'História', 'Geografia', 'Ciências',
  // Adicione suas disciplinas aqui
];
```

### Séries
Modifique o array `series` no mesmo arquivo para ajustar as séries disponíveis:
```typescript
const series = [
  '1º Ano EF', '2º Ano EF', // ... suas séries
];
```

## 🚀 Próximas Funcionalidades

- [ ] Exportação para PDF
- [ ] Compartilhamento de planos
- [ ] Templates pré-definidos
- [ ] Calendário de aulas
- [ ] Sistema de backup na nuvem
- [ ] Colaboração entre professores
- [ ] Integração com Google Classroom

## 🤝 Contribuição

Este projeto foi desenvolvido como um sistema completo de gerenciamento de planos de aula. Para sugestões de melhorias ou correções, sinta-se à vontade para contribuir!

## 📄 Licença

Este projeto é de uso educacional e pode ser modificado conforme necessário.

---

**Desenvolvido com ❤️ para educadores**