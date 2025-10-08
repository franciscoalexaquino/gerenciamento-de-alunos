export interface PlanoAula {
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

export interface FiltrosPlano {
  disciplina?: string;
  serie?: string;
  status?: string;
  busca?: string;
  tags?: string[];
}

export interface DashboardStats {
  totalPlanos: number;
  planosFinalizados: number;
  planosRascunho: number;
  planosAplicados: number;
  disciplinas: string[];
  series: string[];
}