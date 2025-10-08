import { PlanoAula, DashboardStats } from '../types';

const STORAGE_KEY = 'planos-aula';

// Dados de exemplo para demonstração
const planosExemplo: PlanoAula[] = [
  {
    id: '1',
    titulo: 'Introdução à Álgebra Linear',
    disciplina: 'Matemática',
    serie: '1º Ano EM',
    duracao: 50,
    objetivos: [
      'Compreender os conceitos básicos de vetores',
      'Realizar operações com vetores no plano cartesiano',
      'Aplicar conceitos em problemas práticos'
    ],
    conteudo: 'Nesta aula, os alunos serão introduzidos aos conceitos fundamentais da álgebra linear, começando com a definição de vetores e suas propriedades básicas. Abordaremos a representação geométrica de vetores no plano cartesiano e as operações básicas como adição, subtração e multiplicação por escalar.',
    metodologia: 'A aula será conduzida de forma expositiva-dialogada, com uso de recursos visuais para demonstrar os conceitos. Os alunos participarão de exercícios práticos em duplas e haverá resolução de problemas no quadro com participação ativa da turma.',
    recursos: [
      'Quadro branco',
      'Projetor',
      'Software GeoGebra',
      'Lista de exercícios'
    ],
    avaliacao: 'Avaliação formativa através da participação nas atividades práticas e resolução de exercícios. Será observada a compreensão dos conceitos através das respostas dos alunos durante a aula.',
    observacoes: 'Importante verificar se todos os alunos têm conhecimento prévio de plano cartesiano.',
    dataCriacao: new Date().toISOString(),
    dataUltimaEdicao: new Date().toISOString(),
    status: 'finalizado',
    tags: ['álgebra', 'vetores', 'matemática básica']
  },
  {
    id: '2',
    titulo: 'Revolução Industrial',
    disciplina: 'História',
    serie: '8º Ano EF',
    duracao: 45,
    objetivos: [
      'Identificar as principais causas da Revolução Industrial',
      'Analisar as transformações sociais e econômicas do período',
      'Relacionar a Revolução Industrial com o mundo contemporâneo'
    ],
    conteudo: 'Estudo das transformações ocorridas na Europa entre os séculos XVIII e XIX, com foco nas mudanças tecnológicas, sociais e econômicas. Análise das condições que permitiram o surgimento da indústria moderna e seus impactos na sociedade.',
    metodologia: 'Aula expositiva com uso de imagens e vídeos históricos. Discussão em grupos sobre os impactos da industrialização. Análise de fontes históricas primárias.',
    recursos: [
      'Projetor',
      'Vídeos documentários',
      'Imagens históricas',
      'Textos de época'
    ],
    avaliacao: 'Participação nas discussões em grupo e elaboração de um resumo sobre os principais impactos da Revolução Industrial.',
    observacoes: '',
    dataCriacao: new Date(Date.now() - 86400000).toISOString(), // 1 dia atrás
    dataUltimaEdicao: new Date(Date.now() - 86400000).toISOString(),
    status: 'aplicado',
    tags: ['revolução', 'indústria', 'século XVIII']
  },
  {
    id: '3',
    titulo: 'Fotossíntese e Respiração Celular',
    disciplina: 'Biologia',
    serie: '1º Ano EM',
    duracao: 50,
    objetivos: [
      'Compreender o processo de fotossíntese',
      'Diferenciar fotossíntese de respiração celular',
      'Identificar a importância desses processos para a vida'
    ],
    conteudo: 'Estudo detalhado dos processos de fotossíntese e respiração celular, suas etapas, locais de ocorrência e importância para os seres vivos. Análise das equações químicas envolvidas e da relação entre esses processos.',
    metodologia: 'Aula prática no laboratório com observação de células vegetais ao microscópio. Experimentos simples para demonstrar a liberação de oxigênio na fotossíntese.',
    recursos: [
      'Microscópios',
      'Lâminas preparadas',
      'Plantas aquáticas',
      'Material de laboratório'
    ],
    avaliacao: 'Relatório da aula prática e questionário sobre os processos estudados.',
    observacoes: 'Verificar se o laboratório está disponível e se há material suficiente para todos os alunos.',
    dataCriacao: new Date(Date.now() - 172800000).toISOString(), // 2 dias atrás
    dataUltimaEdicao: new Date().toISOString(),
    status: 'rascunho',
    tags: ['fotossíntese', 'respiração', 'célula', 'laboratório']
  }
];

class PlanosService {
  private getPlanos(): PlanoAula[] {
    const stored = localStorage.getItem(STORAGE_KEY);
    if (stored) {
      return JSON.parse(stored);
    }
    // Se não há dados salvos, usar dados de exemplo
    this.savePlanos(planosExemplo);
    return planosExemplo;
  }

  private savePlanos(planos: PlanoAula[]): void {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(planos));
  }

  getAllPlanos(): PlanoAula[] {
    return this.getPlanos().sort((a, b) => 
      new Date(b.dataUltimaEdicao).getTime() - new Date(a.dataUltimaEdicao).getTime()
    );
  }

  getPlanoById(id: string): PlanoAula | undefined {
    return this.getPlanos().find(plano => plano.id === id);
  }

  createPlano(planoData: Omit<PlanoAula, 'id' | 'dataCriacao' | 'dataUltimaEdicao'>): PlanoAula {
    const planos = this.getPlanos();
    const novoPlano: PlanoAula = {
      ...planoData,
      id: Date.now().toString(),
      dataCriacao: new Date().toISOString(),
      dataUltimaEdicao: new Date().toISOString()
    };
    
    planos.push(novoPlano);
    this.savePlanos(planos);
    return novoPlano;
  }

  updatePlano(id: string, planoData: Omit<PlanoAula, 'id' | 'dataCriacao' | 'dataUltimaEdicao'>): PlanoAula | null {
    const planos = this.getPlanos();
    const index = planos.findIndex(plano => plano.id === id);
    
    if (index === -1) return null;
    
    const planoAtualizado: PlanoAula = {
      ...planoData,
      id,
      dataCriacao: planos[index].dataCriacao,
      dataUltimaEdicao: new Date().toISOString()
    };
    
    planos[index] = planoAtualizado;
    this.savePlanos(planos);
    return planoAtualizado;
  }

  deletePlano(id: string): boolean {
    const planos = this.getPlanos();
    const index = planos.findIndex(plano => plano.id === id);
    
    if (index === -1) return false;
    
    planos.splice(index, 1);
    this.savePlanos(planos);
    return true;
  }

  getDashboardStats(): DashboardStats {
    const planos = this.getPlanos();
    
    return {
      totalPlanos: planos.length,
      planosFinalizados: planos.filter(p => p.status === 'finalizado').length,
      planosRascunho: planos.filter(p => p.status === 'rascunho').length,
      planosAplicados: planos.filter(p => p.status === 'aplicado').length,
      disciplinas: [...new Set(planos.map(p => p.disciplina))],
      series: [...new Set(planos.map(p => p.serie))]
    };
  }

  getRecentPlanos(limit: number = 5): PlanoAula[] {
    return this.getAllPlanos().slice(0, limit);
  }
}

export const planosService = new PlanosService();