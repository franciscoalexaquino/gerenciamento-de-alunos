import React, { useState } from 'react';
import { 
  Search, 
  Filter, 
  Edit, 
  Trash2, 
  Eye, 
  Calendar,
  Clock,
  BookOpen,
  Tag
} from 'lucide-react';
import { PlanoAula, FiltrosPlano } from '../types';

interface PlanosListProps {
  planos: PlanoAula[];
  onEdit: (plano: PlanoAula) => void;
  onDelete: (id: string) => void;
  onView: (plano: PlanoAula) => void;
}

const PlanosList: React.FC<PlanosListProps> = ({ planos, onEdit, onDelete, onView }) => {
  const [filtros, setFiltros] = useState<FiltrosPlano>({});
  const [showFilters, setShowFilters] = useState(false);

  const getStatusBadge = (status: string) => {
    const badges = {
      rascunho: 'bg-yellow-100 text-yellow-800',
      finalizado: 'bg-green-100 text-green-800',
      aplicado: 'bg-purple-100 text-purple-800'
    };
    return badges[status as keyof typeof badges] || 'bg-gray-100 text-gray-800';
  };

  const filteredPlanos = planos.filter(plano => {
    if (filtros.busca && !plano.titulo.toLowerCase().includes(filtros.busca.toLowerCase()) &&
        !plano.disciplina.toLowerCase().includes(filtros.busca.toLowerCase()) &&
        !plano.conteudo.toLowerCase().includes(filtros.busca.toLowerCase())) {
      return false;
    }
    if (filtros.disciplina && plano.disciplina !== filtros.disciplina) return false;
    if (filtros.serie && plano.serie !== filtros.serie) return false;
    if (filtros.status && plano.status !== filtros.status) return false;
    return true;
  });

  const disciplinas = [...new Set(planos.map(p => p.disciplina))];
  const series = [...new Set(planos.map(p => p.serie))];

  return (
    <div className="p-6">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">Meus Planos de Aula</h2>
        <p className="text-gray-600">Gerencie todos os seus planos de aula</p>
      </div>

      {/* Barra de busca e filtros */}
      <div className="mb-6 space-y-4">
        <div className="flex flex-col sm:flex-row gap-4">
          <div className="flex-1 relative">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 h-4 w-4" />
            <input
              type="text"
              placeholder="Buscar planos..."
              value={filtros.busca || ''}
              onChange={(e) => setFiltros(prev => ({ ...prev, busca: e.target.value }))}
              className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            />
          </div>
          <button
            onClick={() => setShowFilters(!showFilters)}
            className="px-4 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded-md hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
          >
            <Filter className="h-4 w-4 mr-2 inline" />
            Filtros
          </button>
        </div>

        {showFilters && (
          <div className="bg-gray-50 p-4 rounded-md">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Disciplina
                </label>
                <select
                  value={filtros.disciplina || ''}
                  onChange={(e) => setFiltros(prev => ({ ...prev, disciplina: e.target.value || undefined }))}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                >
                  <option value="">Todas</option>
                  {disciplinas.map(disciplina => (
                    <option key={disciplina} value={disciplina}>{disciplina}</option>
                  ))}
                </select>
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Série
                </label>
                <select
                  value={filtros.serie || ''}
                  onChange={(e) => setFiltros(prev => ({ ...prev, serie: e.target.value || undefined }))}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                >
                  <option value="">Todas</option>
                  {series.map(serie => (
                    <option key={serie} value={serie}>{serie}</option>
                  ))}
                </select>
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Status
                </label>
                <select
                  value={filtros.status || ''}
                  onChange={(e) => setFiltros(prev => ({ ...prev, status: e.target.value || undefined }))}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                >
                  <option value="">Todos</option>
                  <option value="rascunho">Rascunho</option>
                  <option value="finalizado">Finalizado</option>
                  <option value="aplicado">Aplicado</option>
                </select>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Lista de planos */}
      {filteredPlanos.length === 0 ? (
        <div className="text-center py-12">
          <BookOpen className="mx-auto h-12 w-12 text-gray-400" />
          <h3 className="mt-2 text-sm font-medium text-gray-900">Nenhum plano encontrado</h3>
          <p className="mt-1 text-sm text-gray-500">
            {planos.length === 0 
              ? 'Comece criando seu primeiro plano de aula.'
              : 'Tente ajustar os filtros de busca.'
            }
          </p>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {filteredPlanos.map((plano) => (
            <div key={plano.id} className="bg-white rounded-lg shadow border border-gray-200 hover:shadow-md transition-shadow">
              <div className="p-6">
                <div className="flex items-start justify-between mb-4">
                  <h3 className="text-lg font-medium text-gray-900 line-clamp-2">
                    {plano.titulo}
                  </h3>
                  <span className={`px-2 py-1 text-xs font-medium rounded-full ${getStatusBadge(plano.status)}`}>
                    {plano.status}
                  </span>
                </div>

                <div className="space-y-2 mb-4">
                  <div className="flex items-center text-sm text-gray-600">
                    <BookOpen className="h-4 w-4 mr-2" />
                    {plano.disciplina}
                  </div>
                  <div className="flex items-center text-sm text-gray-600">
                    <Calendar className="h-4 w-4 mr-2" />
                    {plano.serie}
                  </div>
                  <div className="flex items-center text-sm text-gray-600">
                    <Clock className="h-4 w-4 mr-2" />
                    {plano.duracao} min
                  </div>
                </div>

                {plano.tags.length > 0 && (
                  <div className="mb-4">
                    <div className="flex items-center flex-wrap gap-1">
                      <Tag className="h-3 w-3 text-gray-400" />
                      {plano.tags.slice(0, 3).map((tag, index) => (
                        <span key={index} className="text-xs bg-gray-100 text-gray-600 px-2 py-1 rounded">
                          {tag}
                        </span>
                      ))}
                      {plano.tags.length > 3 && (
                        <span className="text-xs text-gray-500">+{plano.tags.length - 3}</span>
                      )}
                    </div>
                  </div>
                )}

                <p className="text-sm text-gray-600 line-clamp-3 mb-4">
                  {plano.conteudo}
                </p>

                <div className="flex items-center justify-between">
                  <span className="text-xs text-gray-500">
                    {new Date(plano.dataUltimaEdicao).toLocaleDateString('pt-BR')}
                  </span>
                  <div className="flex items-center space-x-2">
                    <button
                      onClick={() => onView(plano)}
                      className="p-1 text-gray-400 hover:text-primary-600 hover:bg-primary-50 rounded"
                      title="Visualizar"
                    >
                      <Eye className="h-4 w-4" />
                    </button>
                    <button
                      onClick={() => onEdit(plano)}
                      className="p-1 text-gray-400 hover:text-blue-600 hover:bg-blue-50 rounded"
                      title="Editar"
                    >
                      <Edit className="h-4 w-4" />
                    </button>
                    <button
                      onClick={() => onDelete(plano.id)}
                      className="p-1 text-gray-400 hover:text-red-600 hover:bg-red-50 rounded"
                      title="Excluir"
                    >
                      <Trash2 className="h-4 w-4" />
                    </button>
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default PlanosList;