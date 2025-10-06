import React, { useState, useEffect } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { Badge } from './ui/badge';
import { ChevronLeft, ChevronRight, Maximize2, X } from 'lucide-react';

export default function RelatorioSimplificado({ periodoId, onClose }) {
  const [alunos, setAlunos] = useState([]);
  const [alunoIndex, setAlunoIndex] = useState(0);
  const [historico, setHistorico] = useState(null);
  const [loading, setLoading] = useState(true);
  const [maximizado, setMaximizado] = useState(false);

  useEffect(() => {
    if (periodoId) {
      carregarAlunos();
    }
  }, [periodoId]);

  useEffect(() => {
    if (alunos.length > 0) {
      carregarHistoricoAluno(alunos[alunoIndex].nome);
    }
  }, [alunoIndex, alunos]);

  const carregarAlunos = async () => {
    try {
      const response = await fetch(`/api/periodos/${periodoId}/alunos`, {
        credentials: 'include'
      });
      const data = await response.json();
      setAlunos(data.alunos || []);
      setLoading(false);
    } catch (error) {
      console.error('Erro ao carregar alunos:', error);
      setLoading(false);
    }
  };

  const carregarHistoricoAluno = async (nomeAluno) => {
    try {
      const response = await fetch(`/api/alunos/${encodeURIComponent(nomeAluno)}/historico`, {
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

  if (loading) {
    return (
      <div className="flex items-center justify-center h-full">
        <p className="text-slate-500">Carregando relatório...</p>
      </div>
    );
  }

  if (alunos.length === 0) {
    return (
      <div className="flex items-center justify-center h-full">
        <p className="text-slate-500">Nenhum aluno encontrado neste período.</p>
      </div>
    );
  }

  const alunoAtual = alunos[alunoIndex];
  
  // Encontrar dados do período atual
  const periodoAtual = historico?.historico?.find(h => h.periodo?.id === parseInt(periodoId));
  const alunoData = periodoAtual?.aluno;
  
  // Usar dados do aluno atual da lista se não houver histórico
  const mediaGeral = alunoData?.media_geral ?? alunoAtual?.media_geral ?? 0;
  const totalFaltas = alunoData?.faltas?.reduce((sum, f) => sum + (f.quantidade || 0), 0) ?? 
                      alunoAtual?.faltas?.reduce((sum, f) => sum + (f.quantidade || 0), 0) ?? 0;
  
  // Determinar status
  const status = mediaGeral >= 7 ? 'Aprovado' : mediaGeral >= 5 ? 'Recuperação' : 'Reprovado';
  const statusColor = status === 'Aprovado' ? 'bg-green-100 text-green-800' : 
                      status === 'Recuperação' ? 'bg-yellow-100 text-yellow-800' : 
                      'bg-red-100 text-red-800';
  
  // Usar notas do aluno atual se não houver no histórico
  const notasParaExibir = alunoData?.notas ?? alunoAtual?.notas ?? [];
  const faltasParaExibir = alunoData?.faltas ?? alunoAtual?.faltas ?? [];
  
  // Preparar notas com faltas
  const notasComFaltas = notasParaExibir.map(nota => {
    const faltasDisciplina = faltasParaExibir.find(f => f.disciplina === nota.disciplina);
    return {
      disciplina: nota.disciplina,
      nota: nota.nota,
      faltas: faltasDisciplina?.quantidade || 0
    };
  });

  return (
    <div className={`bg-white ${maximizado ? 'fixed inset-0 z-50' : 'h-full'} flex flex-col`}>
      {/* Header */}
      <div className="bg-gradient-to-r from-blue-600 to-green-600 text-white p-6 flex-shrink-0">
        <div className="flex justify-between items-start">
          <div className="flex-1">
            <h1 className="text-3xl font-bold mb-2">{alunoAtual.nome}</h1>
            <p className="text-blue-100">
              Aluno {alunoIndex + 1} de {alunos.length} • Relatório Individual de Desempenho
            </p>
          </div>
          <div className="flex gap-2">
            <Button
              onClick={() => setMaximizado(!maximizado)}
              variant="ghost"
              size="icon"
              className="text-white hover:bg-white/20"
            >
              <Maximize2 className="h-5 w-5" />
            </Button>
            <Button
              onClick={onClose}
              variant="ghost"
              size="icon"
              className="text-white hover:bg-white/20"
            >
              <X className="h-5 w-5" />
            </Button>
          </div>
        </div>

        {/* Navegação */}
        <div className="flex justify-between items-center mt-4">
          <Button
            onClick={alunoAnterior}
            disabled={alunoIndex === 0}
            variant="secondary"
            className="bg-white/20 hover:bg-white/30 text-white"
          >
            <ChevronLeft className="mr-2 h-4 w-4" />
            Anterior
          </Button>
          <Button
            onClick={proximoAluno}
            disabled={alunoIndex === alunos.length - 1}
            variant="secondary"
            className="bg-white/20 hover:bg-white/30 text-white"
          >
            Próximo
            <ChevronRight className="ml-2 h-4 w-4" />
          </Button>
        </div>
      </div>

      {/* Conteúdo - sem scroll, tudo visível */}
      <div className="flex-1 overflow-hidden p-6">
        <div className="h-full flex flex-col gap-4">
          {/* Cards de Resumo - em linha */}
          <div className="grid grid-cols-3 gap-4 flex-shrink-0">
            <Card className="shadow-lg border-l-4 border-blue-600">
              <CardHeader className="pb-2">
                <CardTitle className="text-sm font-medium text-slate-600">Média Geral</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="text-3xl font-bold text-blue-600">{mediaGeral.toFixed(1)}</div>
                <Badge className={`mt-2 ${statusColor}`}>{status}</Badge>
              </CardContent>
            </Card>

            <Card className="shadow-lg border-l-4 border-orange-500">
              <CardHeader className="pb-2">
                <CardTitle className="text-sm font-medium text-slate-600">Total de Faltas</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="text-3xl font-bold text-orange-500">{totalFaltas}</div>
                <p className="text-sm text-slate-500 mt-2">
                  {totalFaltas > 20 ? 'Atenção necessária' : 'Frequência adequada'}
                </p>
              </CardContent>
            </Card>

            <Card className="shadow-lg border-l-4 border-purple-600">
              <CardHeader className="pb-2">
                <CardTitle className="text-sm font-medium text-slate-600">Disciplinas</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="text-3xl font-bold text-purple-600">{notasComFaltas.length}</div>
                <p className="text-sm text-slate-500 mt-2">Disciplinas cursadas</p>
              </CardContent>
            </Card>
          </div>

          {/* Tabela de Notas - ocupa o restante do espaço */}
          <Card className="shadow-lg flex-1 flex flex-col overflow-hidden">
            <CardHeader className="flex-shrink-0">
              <CardTitle>Desempenho por Disciplina</CardTitle>
            </CardHeader>
            <CardContent className="flex-1 overflow-auto">
              {notasComFaltas.length > 0 ? (
                <div className="overflow-x-auto">
                  <table className="w-full">
                    <thead className="sticky top-0 bg-white">
                      <tr className="border-b-2 border-slate-200">
                        <th className="text-left p-3 font-semibold text-slate-700">Disciplina</th>
                        <th className="text-center p-3 font-semibold text-slate-700">Nota</th>
                        <th className="text-center p-3 font-semibold text-slate-700">Faltas</th>
                        <th className="text-center p-3 font-semibold text-slate-700">Status</th>
                      </tr>
                    </thead>
                    <tbody>
                      {notasComFaltas.map((item, index) => {
                        const notaStatus = item.nota >= 7 ? 'Aprovado' : 
                                         item.nota >= 5 ? 'Recuperação' : 'Reprovado';
                        const notaColor = item.nota >= 7 ? 'text-green-600' : 
                                        item.nota >= 5 ? 'text-yellow-600' : 'text-red-600';
                        const badgeColor = notaStatus === 'Aprovado' ? 'bg-green-100 text-green-800' : 
                                         notaStatus === 'Recuperação' ? 'bg-yellow-100 text-yellow-800' : 
                                         'bg-red-100 text-red-800';
                        
                        return (
                          <tr key={index} className="border-b hover:bg-slate-50 transition-colors">
                            <td className="p-3 font-medium text-slate-700">{item.disciplina}</td>
                            <td className={`p-3 text-center text-xl font-bold ${notaColor}`}>
                              {item.nota.toFixed(1)}
                            </td>
                            <td className="p-3 text-center text-slate-600">{item.faltas}</td>
                            <td className="p-3 text-center">
                              <Badge className={badgeColor}>{notaStatus}</Badge>
                            </td>
                          </tr>
                        );
                      })}
                    </tbody>
                  </table>
                </div>
              ) : (
                <p className="text-center text-slate-500 py-8">
                  Nenhuma nota registrada para este período.
                </p>
              )}
            </CardContent>
          </Card>

          {/* Evolução ao Longo dos Períodos */}
          {historico?.historico && historico.historico.length > 1 && (
            <Card className="shadow-lg flex-shrink-0">
              <CardHeader>
                <CardTitle>Evolução ao Longo dos Períodos</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="overflow-x-auto">
                  <table className="w-full">
                    <thead>
                      <tr className="border-b">
                        <th className="text-left p-3 font-semibold">Período</th>
                        <th className="text-center p-3 font-semibold">Média Geral</th>
                        <th className="text-center p-3 font-semibold">Total de Faltas</th>
                        <th className="text-center p-3 font-semibold">Status</th>
                      </tr>
                    </thead>
                    <tbody>
                      {historico.historico.map((item, index) => {
                        const periodoStatus = item.aluno.media_geral >= 7 ? 'Aprovado' : 
                                             item.aluno.media_geral >= 5 ? 'Recuperação' : 'Reprovado';
                        const totalFaltasPeriodo = item.aluno.faltas?.reduce((sum, f) => sum + (f.quantidade || 0), 0) || 0;
                        
                        return (
                          <tr 
                            key={index} 
                            className={`border-b hover:bg-slate-50 ${item.periodo?.id === parseInt(periodoId) ? 'bg-blue-50' : ''}`}
                          >
                            <td className="p-3">
                              Período {item.periodo?.id || index + 1}
                              {item.periodo?.id === parseInt(periodoId) && (
                                <Badge className="ml-2 bg-blue-100 text-blue-800">Atual</Badge>
                              )}
                            </td>
                            <td className="p-3 text-center font-bold">
                              {item.aluno.media_geral.toFixed(1)}
                            </td>
                            <td className="p-3 text-center">{totalFaltasPeriodo}</td>
                            <td className="p-3 text-center">
                              <Badge className={
                                periodoStatus === 'Aprovado' ? 'bg-green-100 text-green-800' : 
                                periodoStatus === 'Recuperação' ? 'bg-yellow-100 text-yellow-800' : 
                                'bg-red-100 text-red-800'
                              }>
                                {periodoStatus}
                              </Badge>
                            </td>
                          </tr>
                        );
                      })}
                    </tbody>
                  </table>
                </div>
              </CardContent>
            </Card>
          )}
        </div>
      </div>

      {/* Footer */}
      <div className="bg-slate-100 p-4 text-center text-sm text-slate-600 flex-shrink-0">
        <p>Sistema desenvolvido por <span className="font-semibold text-blue-600">Alex Aquino</span></p>
      </div>
    </div>
  );
}
