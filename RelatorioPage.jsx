import { useState, useEffect } from 'react';
import { useSearchParams, useNavigate } from 'react-router-dom';
import { useLocation } from 'react-router-dom';
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { Badge } from '../components/ui/badge';
import { ChevronLeft, ChevronRight, TrendingUp, TrendingDown, Award, AlertCircle, Home, X } from 'lucide-react';
import { BarChart, Bar, LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

const AREAS_CONHECIMENTO = {
  'MATEMÁTICA': 'Matemática e suas Tecnologias',
  'FÍSICA': 'Ciências da Natureza e suas Tecnologias',
  'QUÍMICA': 'Ciências da Natureza e suas Tecnologias',
  'BIOLOGIA': 'Ciências da Natureza e suas Tecnologias',
  'HISTÓRIA': 'Ciências Humanas e Sociais Aplicadas',
  'GEOGRAFIA': 'Ciências Humanas e Sociais Aplicadas',
  'FILOSOFIA': 'Ciências Humanas e Sociais Aplicadas',
  'SOCIOLOGIA': 'Ciências Humanas e Sociais Aplicadas',
  'LÍNGUA PORTUGUESA': 'Linguagens e suas Tecnologias',
  'REDAÇÃO': 'Linguagens e suas Tecnologias',
  'INGLÊS': 'Linguagens e suas Tecnologias',
  'EDUCAÇÃO FÍSICA': 'Linguagens e suas Tecnologias',
  'ARTE': 'Linguagens e suas Tecnologias'
};

// Componente interno que usa os hooks do Router
function RelatorioPageWithRouter() {
  const [searchParams] = useSearchParams();
  const periodoId = searchParams.get('periodo');
  const alunoNome = searchParams.get('aluno');
  
  return <RelatorioPageContent periodoId={periodoId} alunoNome={alunoNome} isModal={false} />;
}

// Componente principal que pode ser usado com ou sem Router
export default function RelatorioPage({ periodoId: periodoIdProp, isModal = false }) {
  if (!isModal) {
    return <RelatorioPageWithRouter />;
  }
  
  return <RelatorioPageContent periodoId={periodoIdProp} alunoNome={null} isModal={true} />;
}

// Componente de conteúdo que não depende do Router
function RelatorioPageContent({ periodoId, alunoNome, isModal }) {
  
  const [alunos, setAlunos] = useState([]);
  const [alunoIndex, setAlunoIndex] = useState(0);
  const [historico, setHistorico] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (periodoId) {
      carregarAlunos();
    }
  }, [periodoId]);

  useEffect(() => {
    if (alunos.length > 0) {
      // Se tem nome específico, encontrar o índice
      if (alunoNome) {
        const index = alunos.findIndex(a => a.nome === alunoNome);
        if (index !== -1) {
          setAlunoIndex(index);
        }
      }
      carregarHistoricoAluno(alunos[alunoIndex].nome);
    }
  }, [alunoIndex, alunos, alunoNome]);

  const carregarAlunos = async () => {
    try {
      const response = await fetch(`/api/periodos/${periodoId}/alunos`, {
        credentials: 'include'
      });
      const data = await response.json();
      // A API retorna {periodo, alunos}, então precisamos extrair o array de alunos
      setAlunos(data.alunos || []);
      setLoading(false);
    } catch (error) {
      console.error('[carregarAlunos] Erro ao carregar alunos:', error);
      setLoading(false);
    }
  };

  const carregarHistoricoAluno = async (nome) => {
    try {
      const response = await fetch(`/api/alunos/${encodeURIComponent(nome)}/historico`, {
        credentials: 'include'
      });
      const data = await response.json();
      setHistorico(data);
    } catch (error) {
      console.error('Erro ao carregar histórico:', error);
    }
  };

  const proximoAluno = () => {
    if (alunoIndex < alunos.length - 1) {
      setAlunoIndex(alunoIndex + 1);
    }
  };

  const alunoAnterior = () => {
    if (alunoIndex > 0) {
      setAlunoIndex(alunoIndex - 1);
    }
  };

  const voltarDashboard = () => {
    if (isModal) {
      // No modo modal, não faz nada (o botão será removido)
      return;
    }
    window.close();
  };

  if (loading || !historico || alunos.length === 0) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100 flex items-center justify-center">
        <p className="text-slate-500">Carregando relatório...</p>
      </div>
    );
  }

  const alunoAtual = alunos[alunoIndex];
  const analises = analisarDesempenho(historico, alunoAtual);

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100 p-6">
      <div className="max-w-7xl mx-auto space-y-6">
        {/* Header com Navegação */}
        <Card className="shadow-xl">
          <CardContent className="pt-6">
            <div className="flex items-center justify-between">
              <Button
                variant="outline"
                onClick={alunoAnterior}
                disabled={alunoIndex === 0}
                className="gap-2"
              >
                <ChevronLeft className="w-4 h-4" />
                Anterior
              </Button>
              
              <div className="text-center">
                <h1 className="text-3xl font-bold text-slate-900">{alunoAtual.nome}</h1>
                <p className="text-slate-500 mt-1">
                  Aluno {alunoIndex + 1} de {alunos.length} • Relatório Individual de Desempenho
                </p>
              </div>
              
              <div className="flex gap-2">
                <Button
                  variant="outline"
                  onClick={proximoAluno}
                  disabled={alunoIndex === alunos.length - 1}
                  className="gap-2"
                >
                  Próximo
                  <ChevronRight className="w-4 h-4" />
                </Button>
                {!isModal && (
                  <Button
                    variant="outline"
                    onClick={voltarDashboard}
                    className="gap-2"
                  >
                    <X className="w-4 h-4" />
                    Fechar
                  </Button>
                )}
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Cards de Destaque - Grid maior */}
        <div className="grid grid-cols-1 md:grid-cols-5 gap-4">
          <Card className="shadow-lg">
            <CardHeader className="pb-2">
              <CardTitle className="text-sm font-medium text-slate-600">Média Atual</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-4xl font-bold">
                {alunoAtual.media_geral.toFixed(1)}
              </div>
              <Badge className={`mt-2 ${alunoAtual.media_geral >= 6 ? 'bg-green-500' : 'bg-red-500'}`}>
                {alunoAtual.media_geral >= 6 ? 'Aprovado' : 'Reprovado'}
              </Badge>
            </CardContent>
          </Card>

          <Card className="shadow-lg">
            <CardHeader className="pb-2">
              <CardTitle className="text-sm font-medium text-slate-600">Maior Nota</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-4xl font-bold text-green-600">
                {analises.maiorNota.nota.toFixed(1)}
              </div>
              <p className="text-sm text-slate-600 mt-2">{analises.maiorNota.disciplina}</p>
            </CardContent>
          </Card>

          <Card className="shadow-lg">
            <CardHeader className="pb-2">
              <CardTitle className="text-sm font-medium text-slate-600">Menor Nota</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-4xl font-bold text-red-600">
                {analises.menorNota.nota.toFixed(1)}
              </div>
              <p className="text-sm text-slate-600 mt-2">{analises.menorNota.disciplina}</p>
            </CardContent>
          </Card>

          <Card className="shadow-lg">
            <CardHeader className="pb-2">
              <CardTitle className="text-sm font-medium text-slate-600">Disciplinas Abaixo de 6</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-4xl font-bold text-orange-600">
                {analises.disciplinasAbaixoDe6}
              </div>
              <p className="text-sm text-slate-600 mt-2">de {Object.keys(alunoAtual.notas).length}</p>
            </CardContent>
          </Card>

          <Card className="shadow-lg">
            <CardHeader className="pb-2">
              <CardTitle className="text-sm font-medium text-slate-600">Total de Faltas</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-4xl font-bold text-purple-600">
                {alunoAtual.total_faltas.toFixed(0)}
              </div>
              <p className="text-sm text-slate-600 mt-2">no período</p>
            </CardContent>
          </Card>
        </div>

        {/* Grid Principal - 2 colunas */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Coluna Esquerda */}
          <div className="space-y-6">
            {/* Evolução */}
            {historico.historico.length > 1 && (
              <Card className="shadow-lg">
                <CardHeader>
                  <CardTitle>Evolução da Média Geral</CardTitle>
                  <CardDescription>
                    {analises.evolucao.tipo === 'positiva' ? (
                      <span className="text-green-600 flex items-center gap-2">
                        <TrendingUp className="w-4 h-4" />
                        Evolução positiva de {analises.evolucao.variacao.toFixed(1)} pontos
                      </span>
                    ) : analises.evolucao.tipo === 'negativa' ? (
                      <span className="text-red-600 flex items-center gap-2">
                        <TrendingDown className="w-4 h-4" />
                        Queda de {Math.abs(analises.evolucao.variacao).toFixed(1)} pontos
                      </span>
                    ) : (
                      <span className="text-slate-600">Desempenho estável</span>
                    )}
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <ResponsiveContainer width="100%" height={300}>
                    <LineChart data={historico.historico.map(h => ({
                      periodo: `${h.periodo.numero}º Bim`,
                      media: h.aluno.media_geral
                    }))}>
                      <CartesianGrid strokeDasharray="3 3" />
                      <XAxis dataKey="periodo" />
                      <YAxis domain={[0, 10]} />
                      <Tooltip />
                      <Line type="monotone" dataKey="media" stroke="#3b82f6" strokeWidth={3} />
                    </LineChart>
                  </ResponsiveContainer>
                </CardContent>
              </Card>
            )}

            {/* Melhor Bimestre */}
            <Card className="shadow-lg">
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Award className="w-5 h-5 text-yellow-500" />
                  Melhor Desempenho
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="bg-gradient-to-r from-yellow-50 to-orange-50 p-6 rounded-lg">
                  <p className="text-xl font-semibold">
                    {analises.melhorBimestre.periodo}º Bimestre de {analises.melhorBimestre.ano}
                  </p>
                  <p className="text-3xl font-bold text-orange-600 mt-3">
                    Média: {analises.melhorBimestre.media.toFixed(1)}
                  </p>
                </div>
              </CardContent>
            </Card>

            {/* Notas por Disciplina */}
            <Card className="shadow-lg">
              <CardHeader>
                <CardTitle>Notas por Disciplina - Último Bimestre</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="grid grid-cols-2 gap-3">
                  {Object.entries(alunoAtual.notas)
                    .sort((a, b) => b[1] - a[1])
                    .map(([disciplina, nota]) => (
                      <div key={disciplina} className="p-4 border rounded-lg hover:shadow-md transition-shadow">
                        <p className="text-sm font-medium text-slate-600 mb-1">{disciplina}</p>
                        <p className={`text-3xl font-bold ${nota >= 6 ? 'text-green-600' : 'text-red-600'}`}>
                          {nota.toFixed(1)}
                        </p>
                      </div>
                    ))}
                </div>
              </CardContent>
            </Card>
          </div>

          {/* Coluna Direita */}
          <div className="space-y-6">
            {/* Áreas de Conhecimento */}
            <Card className="shadow-lg">
              <CardHeader>
                <CardTitle>Desempenho por Área de Conhecimento</CardTitle>
                <CardDescription>Média por área no último bimestre</CardDescription>
              </CardHeader>
              <CardContent>
                <ResponsiveContainer width="100%" height={400}>
                  <BarChart data={analises.areasMaisDificeis} layout="vertical">
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis type="number" domain={[0, 10]} />
                    <YAxis type="category" dataKey="area" width={150} />
                    <Tooltip />
                    <Bar dataKey="media" fill="#3b82f6">
                      {analises.areasMaisDificeis.map((entry, index) => (
                        <rect key={`cell-${index}`} fill={entry.media < 6 ? '#ef4444' : '#10b981'} />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
                
                {analises.areasMaisDificeis.filter(a => a.media < 6).length > 0 && (
                  <div className="mt-4 p-4 bg-red-50 rounded-lg border border-red-200">
                    <p className="font-semibold text-red-800 flex items-center gap-2 mb-3">
                      <AlertCircle className="w-5 h-5" />
                      Áreas com Dificuldade (abaixo de 6):
                    </p>
                    <ul className="space-y-2">
                      {analises.areasMaisDificeis
                        .filter(a => a.media < 6)
                        .map((area, i) => (
                          <li key={i} className="text-red-700 font-medium">
                            • {area.area}: <span className="text-2xl">{area.media.toFixed(1)}</span>
                          </li>
                        ))}
                    </ul>
                  </div>
                )}
              </CardContent>
            </Card>

            {/* Histórico Completo */}
            {historico.historico.length > 1 && (
              <Card className="shadow-lg">
                <CardHeader>
                  <CardTitle>Histórico Completo</CardTitle>
                  <CardDescription>Desempenho em todos os bimestres</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    {historico.historico.map((h, index) => (
                      <div key={index} className="p-4 border rounded-lg hover:bg-slate-50 transition-colors">
                        <div className="flex justify-between items-center">
                          <div>
                            <p className="font-semibold">{h.periodo.numero}º Bimestre - {h.periodo.ano_letivo}</p>
                            <p className="text-sm text-slate-600">Faltas: {h.aluno.total_faltas.toFixed(0)}</p>
                          </div>
                          <div className="text-right">
                            <p className="text-3xl font-bold">{h.aluno.media_geral.toFixed(1)}</p>
                            <Badge className={h.aluno.media_geral >= 6 ? 'bg-green-500' : 'bg-red-500'}>
                              {h.aluno.media_geral >= 6 ? 'Aprovado' : 'Reprovado'}
                            </Badge>
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

function analisarDesempenho(historico, alunoAtual) {
  const ultimoBimestre = historico.historico[historico.historico.length - 1];
  const notas = Object.values(alunoAtual.notas);
  
  const maiorNota = {
    nota: Math.max(...notas),
    disciplina: Object.keys(alunoAtual.notas).find(d => alunoAtual.notas[d] === Math.max(...notas))
  };
  
  const menorNota = {
    nota: Math.min(...notas),
    disciplina: Object.keys(alunoAtual.notas).find(d => alunoAtual.notas[d] === Math.min(...notas))
  };
  
  const disciplinasAbaixoDe6 = notas.filter(n => n < 6).length;
  
  const melhorBimestre = historico.historico.reduce((melhor, atual) => {
    return atual.aluno.media_geral > melhor.aluno.media_geral ? atual : melhor;
  });
  
  let evolucao = { tipo: 'estavel', variacao: 0 };
  if (historico.historico.length > 1) {
    const penultimo = historico.historico[historico.historico.length - 2];
    const variacao = ultimoBimestre.aluno.media_geral - penultimo.aluno.media_geral;
    evolucao = {
      tipo: variacao > 0.5 ? 'positiva' : variacao < -0.5 ? 'negativa' : 'estavel',
      variacao
    };
  }
  
  const areasPorMedia = {};
  Object.entries(alunoAtual.notas).forEach(([disciplina, nota]) => {
    const area = AREAS_CONHECIMENTO[disciplina] || 'Outras';
    if (!areasPorMedia[area]) {
      areasPorMedia[area] = [];
    }
    areasPorMedia[area].push(nota);
  });
  
  const areasMaisDificeis = Object.entries(areasPorMedia)
    .map(([area, notas]) => ({
      area: area.replace(' e suas Tecnologias', ''),
      media: notas.reduce((a, b) => a + b, 0) / notas.length
    }))
    .sort((a, b) => a.media - b.media);
  
  return {
    maiorNota,
    menorNota,
    disciplinasAbaixoDe6,
    melhorBimestre: {
      periodo: melhorBimestre.periodo.numero,
      ano: melhorBimestre.periodo.ano_letivo,
      media: melhorBimestre.aluno.media_geral
    },
    evolucao,
    areasMaisDificeis
  };
}
