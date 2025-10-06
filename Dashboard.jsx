import { useState, useEffect } from 'react';
import { Button } from '@/components/ui/button.jsx';
import { Input } from '@/components/ui/input.jsx';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs.jsx';
import { Badge } from '@/components/ui/badge.jsx';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select.jsx';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table.jsx';
import { 
  LogOut, Search, Users, TrendingUp, TrendingDown, Award, 
  BarChart3, PieChart, LineChart, UserSearch, GitCompare 
} from 'lucide-react';
import { BarChart, Bar, LineChart as RechartsLineChart, Line, PieChart as RechartsPieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import ProcessarPDF from './ProcessarPDF.jsx';
import RelatorioSimplificado from './RelatorioSimplificado.jsx';

export default function Dashboard({ user, onLogout }) {
  const [periodos, setPeriodos] = useState([]);
  const [periodoSelecionado, setPeriodoSelecionado] = useState(null);
  const [alunos, setAlunos] = useState([]);
  const [estatisticas, setEstatisticas] = useState(null);
  const [searchTerm, setSearchTerm] = useState('');
  const [alunosSelecionados, setAlunosSelecionados] = useState([]);
  const [detalhesAlunos, setDetalhesAlunos] = useState([]);
  const [historicoAluno, setHistoricoAluno] = useState(null);
  const [activeTab, setActiveTab] = useState('geral');
  const [showUploadModal, setShowUploadModal] = useState(false);
  const [uploadFile, setUploadFile] = useState(null);
  const [uploadPeriodo, setUploadPeriodo] = useState('');
  const [uploadAno, setUploadAno] = useState(new Date().getFullYear());
  const [uploading, setUploading] = useState(false);
  const [showRelatorioModal, setShowRelatorioModal] = useState(false);
  const [uploadMessage, setUploadMessage] = useState('');

  const COLORS = ['#1e40af', '#059669', '#0891b2', '#7c3aed', '#0d9488'];

  useEffect(() => {
    carregarPeriodos();
  }, []);

  useEffect(() => {
    if (periodoSelecionado) {
      // Limpar dados antigos antes de carregar novos
      setAlunos([]);
      setEstatisticas(null);
      setDetalhesAlunos([]);
      setAlunosSelecionados([]);
      setSearchTerm('');
      
      // Carregar novos dados
      carregarAlunos();
      carregarEstatisticas();
    }
  }, [periodoSelecionado]);

  const carregarPeriodos = async () => {
    try {
      const response = await fetch('/api/periodos', {
        credentials: 'include'
      });
      const data = await response.json();
      setPeriodos(data);
      if (data.length > 0) {
        setPeriodoSelecionado(data[0].id);
      }
    } catch (error) {
      console.error('Erro ao carregar períodos:', error);
    }
  };

  const carregarAlunos = async () => {
    try {
      const response = await fetch(`/api/periodos/${periodoSelecionado}/alunos`, {
        credentials: 'include'
      });
      const data = await response.json();
      setAlunos(data.alunos);
    } catch (error) {
      console.error('Erro ao carregar alunos:', error);
    }
  };

  const carregarEstatisticas = async () => {
    try {
      const response = await fetch(`/api/periodos/${periodoSelecionado}/estatisticas`, {
        credentials: 'include'
      });
      const data = await response.json();
      setEstatisticas(data);
    } catch (error) {
      console.error('Erro ao carregar estatísticas:', error);
    }
  };

  const buscarAluno = async (nome) => {
    if (!nome) {
      setDetalhesAlunos([]);
      setAlunosSelecionados([]);
      return;
    }

    try {
      const response = await fetch(`/api/alunos/search?nome=${encodeURIComponent(nome)}&periodo_id=${periodoSelecionado}`, {
        credentials: 'include'
      });
      const data = await response.json();
      
      if (data.length > 0) {
        const detalhesPromises = data.slice(0, 2).map(aluno =>
          fetch(`/api/alunos/${aluno.id}`, { credentials: 'include' }).then(r => r.json())
        );
        const detalhes = await Promise.all(detalhesPromises);
        setDetalhesAlunos(detalhes);
        setAlunosSelecionados(data.slice(0, 2).map(a => a.id));
      }
    } catch (error) {
      console.error('Erro ao buscar aluno:', error);
    }
  };

  const carregarHistorico = async (nome) => {
    try {
      const response = await fetch(`/api/alunos/${encodeURIComponent(nome)}/historico`, {
        credentials: 'include'
      });
      const data = await response.json();
      setHistoricoAluno(data);
    } catch (error) {
      console.error('Erro ao carregar histórico:', error);
    }
  };

  const handleSearch = (e) => {
    e.preventDefault();
    buscarAluno(searchTerm);
  };

  const handleLogout = async () => {
    try {
      await fetch('/api/auth/logout', {
        method: 'POST',
        credentials: 'include'
      });
      onLogout();
    } catch (error) {
      console.error('Erro ao fazer logout:', error);
    }
  };

  const handleUploadPDF = async (e) => {
    e.preventDefault();
    
    console.log('[DEBUG] handleUploadPDF iniciado');
    console.log('[DEBUG] uploadFile:', uploadFile);
    console.log('[DEBUG] uploadPeriodo:', uploadPeriodo);
    console.log('[DEBUG] uploadAno:', uploadAno);
    
    if (!uploadFile) {
      setUploadMessage('Por favor, selecione um arquivo PDF');
      return;
    }
    
    if (!uploadPeriodo) {
      setUploadMessage('Por favor, selecione o bimestre');
      return;
    }
    
    setUploading(true);
    setUploadMessage('');
    
    console.log('[DEBUG] Criando FormData...');
    console.log('[DEBUG] Arquivo nome:', uploadFile.name);
    console.log('[DEBUG] Arquivo tamanho:', uploadFile.size);
    console.log('[DEBUG] Arquivo tipo:', uploadFile.type);
    
    const formData = new FormData();
    formData.append('pdf', uploadFile);
    formData.append('periodo', uploadPeriodo);
    formData.append('ano_letivo', uploadAno);
    
    console.log('[DEBUG] FormData criado, enviando requisição...');
    
    try {
      const response = await fetch('/api/upload-pdf', {
        method: 'POST',
        credentials: 'include',
        body: formData
      });
      
      console.log('[DEBUG] Resposta recebida, status:', response.status);
      
      const data = await response.json();
      console.log('[DEBUG] Dados da resposta:', data);
      
      if (response.ok) {
        setUploadMessage(`✅ ${data.message}`);
        setUploadFile(null);
        setUploadPeriodo('');
        setShowUploadModal(false);
        // Recarregar períodos e selecionar o novo
        await carregarPeriodos();
        if (data.periodo && data.periodo.id) {
          setPeriodoSelecionado(data.periodo.id);
        }
      } else {
        console.error('[DEBUG] Erro na resposta:', data.error);
        setUploadMessage(`❌ Erro: ${data.error}`);
      }
    } catch (error) {
      console.error('[DEBUG] Erro na requisição:', error);
      setUploadMessage(`❌ Erro ao fazer upload: ${error.message}`);
    } finally {
      setUploading(false);
    }
  };

  const handleDeletePeriodo = async () => {
    if (!periodoSelecionado) return;
    
    const periodoAtual = periodos.find(p => p.id === periodoSelecionado);
    const confirmacao = window.confirm(
      `Tem certeza que deseja excluir o ${periodoAtual?.numero}º Bimestre - ${periodoAtual?.ano_letivo}?\n\nTodos os dados de alunos, notas e faltas deste período serão permanentemente excluídos.`
    );
    
    if (!confirmacao) return;
    
    try {
      const response = await fetch(`/api/periodos/${periodoSelecionado}`, {
        method: 'DELETE',
        credentials: 'include'
      });
      
      if (response.ok) {
        alert('✅ Bimestre excluído com sucesso!');
        // Recarregar períodos
        await carregarPeriodos();
      } else {
        const data = await response.json();
        alert(`❌ Erro ao excluir: ${data.error}`);
      }
    } catch (error) {
      alert(`❌ Erro ao excluir: ${error.message}`);
    }
  };

  const alunosFiltrados = alunos.filter(aluno =>
    aluno.nome.toLowerCase().includes(searchTerm.toLowerCase())
  );

  const dadosDistribuicao = estatisticas ? [
    { name: 'Aprovados', value: estatisticas.estatisticas_gerais.aprovados, color: '#10b981' },
    { name: 'Recuperação', value: estatisticas.estatisticas_gerais.recuperacao, color: '#f59e0b' },
    { name: 'Reprovados', value: estatisticas.estatisticas_gerais.reprovados, color: '#ef4444' }
  ] : [];

  const dadosDisciplinas = estatisticas?.estatisticas_disciplinas ? 
    Object.entries(estatisticas.estatisticas_disciplinas).map(([disciplina, stats]) => ({
      disciplina: disciplina.length > 15 ? disciplina.substring(0, 15) + '...' : disciplina,
      media: stats.media
    })) : [];

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-50">
      {/* Header */}
      <header className="bg-white border-b border-slate-200 shadow-sm sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <img 
                src="/logo.jpeg" 
                alt="Logo VCL" 
                className="w-12 h-12 object-contain"
              />
              <div>
                <h1 className="text-xl font-bold text-slate-900">Sistema de Gerenciamento</h1>
                <p className="text-sm text-slate-500">Bem-vindo, {user.username}</p>
              </div>
            </div>
            <div className="flex gap-2">
              <Button 
                variant="default" 
                onClick={() => setShowUploadModal(true)}
                className="gap-2 bg-green-600 hover:bg-green-700"
              >
                <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
                </svg>
                Adicionar Bimestre
              </Button>
              {periodoSelecionado && (
                <Button 
                  variant="default" 
                  className="gap-2 bg-blue-600 hover:bg-blue-700"
                  onClick={() => setShowRelatorioModal(true)}
                >
                  <Award className="w-4 h-4" />
                  Ver Relatórios Individuais
                </Button>
              )}
              <Button 
                variant="outline" 
                onClick={handleLogout}
                className="gap-2"
              >
                <LogOut className="w-4 h-4" />
                Sair
              </Button>
            </div>
          </div>
        </div>
      </header>

      <div className="container mx-auto px-4 py-8">
        {/* Seletor de Período */}
        <Card className="mb-6 shadow-lg">
          <CardHeader>
            <CardTitle>Selecione o Período</CardTitle>
            <CardDescription>Escolha o bimestre para visualizar os dados</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="flex gap-2 items-center">
              <Select value={periodoSelecionado?.toString()} onValueChange={(value) => setPeriodoSelecionado(parseInt(value))}>
                <SelectTrigger className="w-full md:w-96">
                  <SelectValue placeholder="Selecione um período" />
                </SelectTrigger>
                <SelectContent>
                  {periodos.map((periodo) => (
                    <SelectItem key={periodo.id} value={periodo.id.toString()}>
                      {periodo.numero}º Bimestre - {periodo.ano_letivo}
                    </SelectItem>
                  ))}
                </SelectContent>
              </Select>
              {periodoSelecionado && periodos.length > 0 && (
                <Button 
                  variant="destructive" 
                  onClick={handleDeletePeriodo}
                  className="gap-2"
                >
                  <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                  </svg>
                  Excluir Bimestre
                </Button>
              )}
            </div>
          </CardContent>
        </Card>

        {/* Tabs */}
        <Tabs value={activeTab} onValueChange={setActiveTab} className="space-y-6">
          <TabsList className="grid w-full grid-cols-3 lg:w-auto lg:inline-grid">
            <TabsTrigger value="geral" className="gap-2">
              <BarChart3 className="w-4 h-4" />
              Visão Geral
            </TabsTrigger>
            <TabsTrigger value="busca" className="gap-2">
              <UserSearch className="w-4 h-4" />
              Buscar Aluno
            </TabsTrigger>
            <TabsTrigger value="comparacao" className="gap-2">
              <GitCompare className="w-4 h-4" />
              Comparação
            </TabsTrigger>
          </TabsList>

          {/* Tab: Visão Geral */}
          <TabsContent value="geral" className="space-y-6">
            {estatisticas && (
              <>
                {/* Cards de Estatísticas */}
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                  <Card className="shadow-lg hover:shadow-xl transition-shadow">
                    <CardHeader className="pb-3">
                      <CardTitle className="text-sm font-medium text-slate-600">Total de Alunos</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <div className="flex items-center justify-between">
                        <p className="text-3xl font-bold text-slate-900">{estatisticas.estatisticas_gerais.total_alunos}</p>
                        <Users className="w-8 h-8 text-blue-500" />
                      </div>
                    </CardContent>
                  </Card>

                  <Card className="shadow-lg hover:shadow-xl transition-shadow">
                    <CardHeader className="pb-3">
                      <CardTitle className="text-sm font-medium text-slate-600">Média da Turma</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <div className="flex items-center justify-between">
                        <p className="text-3xl font-bold text-slate-900">{estatisticas.estatisticas_gerais.media_turma}</p>
                        <Award className="w-8 h-8 text-indigo-500" />
                      </div>
                    </CardContent>
                  </Card>

                  <Card className="shadow-lg hover:shadow-xl transition-shadow">
                    <CardHeader className="pb-3">
                      <CardTitle className="text-sm font-medium text-slate-600">Aprovados</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <div className="flex items-center justify-between">
                        <p className="text-3xl font-bold text-green-600">{estatisticas.estatisticas_gerais.aprovados}</p>
                        <TrendingUp className="w-8 h-8 text-green-500" />
                      </div>
                    </CardContent>
                  </Card>

                  <Card className="shadow-lg hover:shadow-xl transition-shadow">
                    <CardHeader className="pb-3">
                      <CardTitle className="text-sm font-medium text-slate-600">Recuperação</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <div className="flex items-center justify-between">
                        <p className="text-3xl font-bold text-orange-600">{estatisticas.estatisticas_gerais.recuperacao}</p>
                        <TrendingDown className="w-8 h-8 text-orange-500" />
                      </div>
                    </CardContent>
                  </Card>
                </div>

                {/* Gráficos */}
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  <Card className="shadow-lg">
                    <CardHeader>
                      <CardTitle className="flex items-center gap-2">
                        <PieChart className="w-5 h-5" />
                        Distribuição de Desempenho
                      </CardTitle>
                    </CardHeader>
                    <CardContent>
                      <ResponsiveContainer width="100%" height={300}>
                        <RechartsPieChart>
                          <Pie
                            data={dadosDistribuicao}
                            cx="50%"
                            cy="50%"
                            labelLine={false}
                            label={({ name, value }) => `${name}: ${value}`}
                            outerRadius={100}
                            fill="#8884d8"
                            dataKey="value"
                          >
                            {dadosDistribuicao.map((entry, index) => (
                              <Cell key={`cell-${index}`} fill={entry.color} />
                            ))}
                          </Pie>
                          <Tooltip />
                        </RechartsPieChart>
                      </ResponsiveContainer>
                    </CardContent>
                  </Card>

                  <Card className="shadow-lg">
                    <CardHeader>
                      <CardTitle className="flex items-center gap-2">
                        <BarChart3 className="w-5 h-5" />
                        Média por Disciplina
                      </CardTitle>
                    </CardHeader>
                    <CardContent>
                      <ResponsiveContainer width="100%" height={300}>
                        <BarChart data={dadosDisciplinas}>
                          <CartesianGrid strokeDasharray="3 3" />
                          <XAxis dataKey="disciplina" angle={-45} textAnchor="end" height={100} />
                          <YAxis domain={[0, 10]} />
                          <Tooltip />
                          <Bar dataKey="media" fill="#3b82f6" />
                        </BarChart>
                      </ResponsiveContainer>
                    </CardContent>
                  </Card>
                </div>

                {/* Tabela de Alunos */}
                <Card className="shadow-lg">
                  <CardHeader>
                    <CardTitle>Lista de Alunos</CardTitle>
                    <CardDescription>Todos os alunos do período selecionado</CardDescription>
                  </CardHeader>
                  <CardContent>
                    <div className="overflow-x-auto">
                      <Table>
                        <TableHeader>
                          <TableRow>
                            <TableHead>Nome</TableHead>
                            <TableHead className="text-center">Média Geral</TableHead>
                            <TableHead className="text-center">Total de Faltas</TableHead>
                            <TableHead className="text-center">Status</TableHead>
                          </TableRow>
                        </TableHeader>
                        <TableBody>
                          {alunos.map((aluno) => (
                            <TableRow key={aluno.id}>
                              <TableCell className="font-medium">{aluno.nome}</TableCell>
                              <TableCell className="text-center">
                                <Badge variant={aluno.media_geral >= 6 ? 'default' : aluno.media_geral >= 6 ? 'secondary' : 'destructive'}>
                                  {aluno.media_geral.toFixed(1)}
                                </Badge>
                              </TableCell>
                              <TableCell className="text-center">{aluno.total_faltas.toFixed(0)}</TableCell>
                              <TableCell className="text-center">
                                {aluno.media_geral >= 6 ? (
                                  <Badge className="bg-green-500">Aprovado</Badge>
                                ) : aluno.media_geral >= 6 ? (
                                  <Badge className="bg-orange-500">Recuperação</Badge>
                                ) : (
                                  <Badge variant="destructive">Reprovado</Badge>
                                )}
                              </TableCell>
                            </TableRow>
                          ))}
                        </TableBody>
                      </Table>
                    </div>
                  </CardContent>
                </Card>
              </>
            )}
          </TabsContent>

          {/* Tab: Buscar Aluno */}
          <TabsContent value="busca" className="space-y-6">
            <Card className="shadow-lg">
              <CardHeader>
                <CardTitle>Buscar Aluno</CardTitle>
                <CardDescription>Digite o nome do aluno para ver seus detalhes (máximo 2 alunos)</CardDescription>
              </CardHeader>
              <CardContent>
                <form onSubmit={handleSearch} className="flex gap-2">
                  <Input
                    placeholder="Digite o nome do aluno..."
                    value={searchTerm}
                    onChange={(e) => setSearchTerm(e.target.value)}
                    className="flex-1"
                  />
                  <Button type="submit" className="gap-2">
                    <Search className="w-4 h-4" />
                    Buscar
                  </Button>
                </form>
              </CardContent>
            </Card>

            {detalhesAlunos.length > 0 && (
              <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                {detalhesAlunos.map((aluno, index) => (
                  <Card key={index} className="shadow-lg">
                    <CardHeader>
                      <CardTitle>{aluno.nome}</CardTitle>
                      <CardDescription>Detalhes do desempenho no período selecionado</CardDescription>
                    </CardHeader>
                    <CardContent className="space-y-4">
                      <div className="grid grid-cols-2 gap-4">
                        <div className="bg-blue-50 p-4 rounded-lg">
                          <p className="text-sm text-slate-600">Média Geral</p>
                          <p className="text-2xl font-bold text-blue-600">{aluno.media_geral.toFixed(1)}</p>
                        </div>
                        <div className="bg-purple-50 p-4 rounded-lg">
                          <p className="text-sm text-slate-600">Total de Faltas</p>
                          <p className="text-2xl font-bold text-purple-600">{aluno.total_faltas.toFixed(0)}</p>
                        </div>
                      </div>

                      {aluno.maior_nota && (
                        <div className="grid grid-cols-2 gap-4">
                          <div className="bg-green-50 p-4 rounded-lg">
                            <p className="text-sm text-slate-600">Maior Nota</p>
                            <p className="text-lg font-bold text-green-600">{aluno.maior_nota.disciplina}</p>
                            <p className="text-xl font-bold text-green-600">{aluno.maior_nota.valor.toFixed(1)}</p>
                          </div>
                          <div className="bg-red-50 p-4 rounded-lg">
                            <p className="text-sm text-slate-600">Menor Nota</p>
                            <p className="text-lg font-bold text-red-600">{aluno.menor_nota.disciplina}</p>
                            <p className="text-xl font-bold text-red-600">{aluno.menor_nota.valor.toFixed(1)}</p>
                          </div>
                        </div>
                      )}

                      <div>
                        <h4 className="font-semibold mb-3">Notas por Disciplina</h4>
                        <ResponsiveContainer width="100%" height={250}>
                          <BarChart data={aluno.notas.filter(n => n.valor > 0)}>
                            <CartesianGrid strokeDasharray="3 3" />
                            <XAxis dataKey="disciplina" angle={-45} textAnchor="end" height={100} />
                            <YAxis domain={[0, 10]} />
                            <Tooltip />
                            <Bar dataKey="valor" fill="#8b5cf6" />
                          </BarChart>
                        </ResponsiveContainer>
                      </div>

                      <Button 
                        className="w-full" 
                        variant="outline"
                        onClick={() => {
                          carregarHistorico(aluno.nome);
                          setActiveTab('comparacao');
                        }}
                      >
                        Ver Histórico Completo
                      </Button>
                    </CardContent>
                  </Card>
                ))}
              </div>
            )}
          </TabsContent>

          {/* Tab: Comparação */}
          <TabsContent value="comparacao" className="space-y-6">
            <Card className="shadow-lg">
              <CardHeader>
                <CardTitle>Comparação de Desempenho Entre Bimestres</CardTitle>
                <CardDescription>Visualize a evolução do aluno ao longo dos bimestres</CardDescription>
              </CardHeader>
              <CardContent>
                {!historicoAluno ? (
                  <div className="text-center py-12">
                    <LineChart className="w-16 h-16 mx-auto text-slate-300 mb-4" />
                    <p className="text-slate-500">Busque um aluno na aba "Buscar Aluno" e clique em "Ver Histórico Completo"</p>
                  </div>
                ) : (
                  <div className="space-y-6">
                    <div className="bg-gradient-to-r from-blue-50 to-indigo-50 p-6 rounded-lg">
                      <h3 className="text-2xl font-bold text-slate-900 mb-2">{historicoAluno.nome}</h3>
                      <p className="text-slate-600">Histórico de {historicoAluno.historico.length} período(s)</p>
                    </div>

                    {/* Gráfico de Evolução */}
                    <Card>
                      <CardHeader>
                        <CardTitle>Evolução da Média Geral</CardTitle>
                      </CardHeader>
                      <CardContent>
                        <ResponsiveContainer width="100%" height={300}>
                          <RechartsLineChart data={historicoAluno.historico.map(h => ({
                            periodo: `${h.periodo.numero}º Bim`,
                            media: h.aluno.media_geral
                          }))}>
                            <CartesianGrid strokeDasharray="3 3" />
                            <XAxis dataKey="periodo" />
                            <YAxis domain={[0, 10]} />
                            <Tooltip />
                            <Legend />
                            <Line type="monotone" dataKey="media" stroke="#3b82f6" strokeWidth={3} />
                          </RechartsLineChart>
                        </ResponsiveContainer>
                      </CardContent>
                    </Card>

                    {/* Tabela Comparativa */}
                    <Card>
                      <CardHeader>
                        <CardTitle>Comparação Detalhada por Bimestre</CardTitle>
                      </CardHeader>
                      <CardContent>
                        <div className="overflow-x-auto">
                          <Table>
                            <TableHeader>
                              <TableRow>
                                <TableHead>Bimestre</TableHead>
                                <TableHead className="text-center">Média Geral</TableHead>
                                <TableHead className="text-center">Total de Faltas</TableHead>
                                <TableHead className="text-center">Status</TableHead>
                              </TableRow>
                            </TableHeader>
                            <TableBody>
                              {historicoAluno.historico.map((h, index) => (
                                <TableRow key={index}>
                                  <TableCell className="font-medium">{h.periodo.numero}º Bimestre - {h.periodo.ano_letivo}</TableCell>
                                  <TableCell className="text-center">
                                    <Badge variant={h.aluno.media_geral >= 6 ? 'default' : h.aluno.media_geral >= 6 ? 'secondary' : 'destructive'}>
                                      {h.aluno.media_geral.toFixed(1)}
                                    </Badge>
                                  </TableCell>
                                  <TableCell className="text-center">{h.aluno.total_faltas.toFixed(0)}</TableCell>
                                  <TableCell className="text-center">
                                    {h.aluno.media_geral >= 6 ? (
                                      <Badge className="bg-green-500">Aprovado</Badge>
                                    ) : h.aluno.media_geral >= 6 ? (
                                      <Badge className="bg-orange-500">Recuperação</Badge>
                                    ) : (
                                      <Badge variant="destructive">Reprovado</Badge>
                                    )}
                                  </TableCell>
                                </TableRow>
                              ))}
                            </TableBody>
                          </Table>
                        </div>
                      </CardContent>
                    </Card>
                  </div>
                )}
              </CardContent>
            </Card>
          </TabsContent>

        </Tabs>
      </div>

      {/* Modal de Upload */}
      {showUploadModal && (
        <ProcessarPDF 
          onClose={() => setShowUploadModal(false)}
          onSuccess={async () => {
            setShowUploadModal(false);
            await carregarPeriodos();
          }}
        />
      )}

      {/* Modal de Relatórios Individuais */}
      {showRelatorioModal && (
        <div className="fixed inset-0 z-50">
          <RelatorioSimplificado 
            periodoId={periodoSelecionado} 
            onClose={() => setShowRelatorioModal(false)}
          />
        </div>
      )}
    </div>
  );
}
