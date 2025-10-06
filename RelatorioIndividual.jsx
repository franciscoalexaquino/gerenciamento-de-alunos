import { useState, useEffect } from 'react';
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from './ui/card';
import { Button } from './ui/button';
import { Badge } from './ui/badge';
import { ExternalLink, FileText } from 'lucide-react';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from './ui/table';

export default function RelatorioIndividual({ periodoId }) {
  const [alunos, setAlunos] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (periodoId) {
      carregarAlunos();
    }
  }, [periodoId]);

  const carregarAlunos = async () => {
    try {
      const response = await fetch(`/api/periodos/${periodoId}/alunos`, {
        credentials: 'include'
      });
      const data = await response.json();
      // Ordenar por nome
      data.sort((a, b) => a.nome.localeCompare(b.nome));
      setAlunos(data);
      setLoading(false);
    } catch (error) {
      console.error('Erro ao carregar alunos:', error);
      setLoading(false);
    }
  };

  const abrirRelatorio = (aluno) => {
    const url = `/relatorio?periodo=${periodoId}&aluno=${encodeURIComponent(aluno.nome)}`;
    window.open(url, '_blank');
  };

  if (loading) {
    return (
      <div className="text-center py-12">
        <p className="text-slate-500">Carregando alunos...</p>
      </div>
    );
  }

  if (alunos.length === 0) {
    return (
      <Card>
        <CardContent className="pt-6">
          <div className="text-center py-12">
            <FileText className="w-16 h-16 mx-auto text-slate-300 mb-4" />
            <p className="text-slate-500">Nenhum aluno encontrado neste período</p>
          </div>
        </CardContent>
      </Card>
    );
  }

  return (
    <div className="space-y-6">
      <Card>
        <CardHeader>
          <CardTitle>Relatórios Individuais de Desempenho</CardTitle>
          <CardDescription>
            Clique em "Ver Relatório" para abrir o relatório completo do aluno em uma nova aba
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="overflow-x-auto">
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead className="w-12">#</TableHead>
                  <TableHead>Nome do Aluno</TableHead>
                  <TableHead className="text-center">Média Geral</TableHead>
                  <TableHead className="text-center">Total de Faltas</TableHead>
                  <TableHead className="text-center">Status</TableHead>
                  <TableHead className="text-center">Disciplinas &lt; 6</TableHead>
                  <TableHead className="text-center">Ação</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {alunos.map((aluno, index) => {
                  const disciplinasAbaixoDe6 = Object.values(aluno.notas).filter(n => n < 6).length;
                  
                  return (
                    <TableRow key={aluno.id} className="hover:bg-slate-50">
                      <TableCell className="font-medium text-slate-500">
                        {index + 1}
                      </TableCell>
                      <TableCell className="font-medium">
                        {aluno.nome}
                      </TableCell>
                      <TableCell className="text-center">
                        <Badge variant={aluno.media_geral >= 6 ? 'default' : 'destructive'}>
                          {aluno.media_geral.toFixed(1)}
                        </Badge>
                      </TableCell>
                      <TableCell className="text-center">
                        {aluno.total_faltas.toFixed(0)}
                      </TableCell>
                      <TableCell className="text-center">
                        {aluno.media_geral >= 6 ? (
                          <Badge className="bg-green-500">Aprovado</Badge>
                        ) : (
                          <Badge variant="destructive">Reprovado</Badge>
                        )}
                      </TableCell>
                      <TableCell className="text-center">
                        <Badge variant={disciplinasAbaixoDe6 > 0 ? 'destructive' : 'secondary'}>
                          {disciplinasAbaixoDe6} de {Object.keys(aluno.notas).length}
                        </Badge>
                      </TableCell>
                      <TableCell className="text-center">
                        <Button
                          size="sm"
                          onClick={() => abrirRelatorio(aluno)}
                          className="gap-2"
                        >
                          <ExternalLink className="w-4 h-4" />
                          Ver Relatório
                        </Button>
                      </TableCell>
                    </TableRow>
                  );
                })}
              </TableBody>
            </Table>
          </div>
        </CardContent>
      </Card>

      {/* Estatísticas Gerais */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Total de Alunos</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold">{alunos.length}</div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Aprovados</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-green-600">
              {alunos.filter(a => a.media_geral >= 6).length}
            </div>
            <p className="text-sm text-slate-600">
              {((alunos.filter(a => a.media_geral >= 6).length / alunos.length) * 100).toFixed(1)}%
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Reprovados</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-red-600">
              {alunos.filter(a => a.media_geral < 6).length}
            </div>
            <p className="text-sm text-slate-600">
              {((alunos.filter(a => a.media_geral < 6).length / alunos.length) * 100).toFixed(1)}%
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium text-slate-600">Média da Turma</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-blue-600">
              {(alunos.reduce((sum, a) => sum + a.media_geral, 0) / alunos.length).toFixed(1)}
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Distribuição por Disciplinas Abaixo de 6 */}
      <Card>
        <CardHeader>
          <CardTitle>Distribuição de Alunos por Disciplinas Abaixo de 6</CardTitle>
          <CardDescription>Quantos alunos têm 1, 2, 3, 4 ou 5+ disciplinas com nota abaixo de 6</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-2 md:grid-cols-6 gap-4">
            {[0, 1, 2, 3, 4, '5+'].map((num) => {
              const count = num === '5+' 
                ? alunos.filter(a => Object.values(a.notas).filter(n => n < 6).length >= 5).length
                : alunos.filter(a => Object.values(a.notas).filter(n => n < 6).length === num).length;
              
              return (
                <div key={num} className="p-4 border rounded-lg text-center hover:shadow-md transition-shadow">
                  <p className="text-sm text-slate-600 mb-2">
                    {num === 0 ? 'Nenhuma' : num === '5+' ? '5 ou mais' : `${num} disciplina${num > 1 ? 's' : ''}`}
                  </p>
                  <p className={`text-3xl font-bold ${num === 0 ? 'text-green-600' : 'text-orange-600'}`}>
                    {count}
                  </p>
                  <p className="text-xs text-slate-500 mt-1">
                    {alunos.length > 0 ? ((count / alunos.length) * 100).toFixed(0) : 0}%
                  </p>
                </div>
              );
            })}
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
