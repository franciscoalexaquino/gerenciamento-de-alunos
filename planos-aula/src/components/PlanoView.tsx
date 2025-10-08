import React from 'react';
import { 
  ArrowLeft, 
  Edit, 
  Trash2, 
  Calendar, 
  Clock, 
  BookOpen, 
  Target,
  Users,
  CheckSquare,
  FileText,
  Tag
} from 'lucide-react';
import { PlanoAula } from '../types';

interface PlanoViewProps {
  plano: PlanoAula;
  onBack: () => void;
  onEdit: () => void;
  onDelete: () => void;
}

const PlanoView: React.FC<PlanoViewProps> = ({ plano, onBack, onEdit, onDelete }) => {
  const getStatusBadge = (status: string) => {
    const badges = {
      rascunho: 'bg-yellow-100 text-yellow-800',
      finalizado: 'bg-green-100 text-green-800',
      aplicado: 'bg-purple-100 text-purple-800'
    };
    return badges[status as keyof typeof badges] || 'bg-gray-100 text-gray-800';
  };

  return (
    <div className="p-6">
      {/* Header */}
      <div className="mb-6">
        <div className="flex items-center justify-between mb-4">
          <button
            onClick={onBack}
            className="flex items-center text-gray-600 hover:text-gray-900"
          >
            <ArrowLeft className="h-4 w-4 mr-2" />
            Voltar
          </button>
          <div className="flex items-center space-x-2">
            <button
              onClick={onEdit}
              className="px-3 py-2 text-sm font-medium text-blue-700 bg-blue-100 rounded-md hover:bg-blue-200"
            >
              <Edit className="h-4 w-4 mr-2 inline" />
              Editar
            </button>
            <button
              onClick={onDelete}
              className="px-3 py-2 text-sm font-medium text-red-700 bg-red-100 rounded-md hover:bg-red-200"
            >
              <Trash2 className="h-4 w-4 mr-2 inline" />
              Excluir
            </button>
          </div>
        </div>

        <div className="flex items-start justify-between">
          <div>
            <h1 className="text-3xl font-bold text-gray-900 mb-2">{plano.titulo}</h1>
            <div className="flex items-center space-x-4 text-sm text-gray-600">
              <div className="flex items-center">
                <BookOpen className="h-4 w-4 mr-1" />
                {plano.disciplina}
              </div>
              <div className="flex items-center">
                <Users className="h-4 w-4 mr-1" />
                {plano.serie}
              </div>
              <div className="flex items-center">
                <Clock className="h-4 w-4 mr-1" />
                {plano.duracao} minutos
              </div>
              <div className="flex items-center">
                <Calendar className="h-4 w-4 mr-1" />
                {new Date(plano.dataUltimaEdicao).toLocaleDateString('pt-BR')}
              </div>
            </div>
          </div>
          <span className={`px-3 py-1 text-sm font-medium rounded-full ${getStatusBadge(plano.status)}`}>
            {plano.status}
          </span>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Conteúdo Principal */}
        <div className="lg:col-span-2 space-y-6">
          {/* Objetivos */}
          <div className="bg-white rounded-lg shadow border border-gray-200 p-6">
            <h2 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
              <Target className="h-5 w-5 mr-2 text-primary-600" />
              Objetivos
            </h2>
            <ul className="space-y-2">
              {plano.objetivos.map((objetivo, index) => (
                <li key={index} className="flex items-start">
                  <CheckSquare className="h-4 w-4 text-green-600 mr-2 mt-0.5 flex-shrink-0" />
                  <span className="text-gray-700">{objetivo}</span>
                </li>
              ))}
            </ul>
          </div>

          {/* Conteúdo */}
          <div className="bg-white rounded-lg shadow border border-gray-200 p-6">
            <h2 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
              <FileText className="h-5 w-5 mr-2 text-primary-600" />
              Conteúdo
            </h2>
            <div className="prose prose-sm max-w-none">
              <p className="text-gray-700 whitespace-pre-wrap">{plano.conteudo}</p>
            </div>
          </div>

          {/* Metodologia */}
          <div className="bg-white rounded-lg shadow border border-gray-200 p-6">
            <h2 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
              <Users className="h-5 w-5 mr-2 text-primary-600" />
              Metodologia
            </h2>
            <div className="prose prose-sm max-w-none">
              <p className="text-gray-700 whitespace-pre-wrap">{plano.metodologia}</p>
            </div>
          </div>

          {/* Avaliação */}
          <div className="bg-white rounded-lg shadow border border-gray-200 p-6">
            <h2 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
              <CheckSquare className="h-5 w-5 mr-2 text-primary-600" />
              Avaliação
            </h2>
            <div className="prose prose-sm max-w-none">
              <p className="text-gray-700 whitespace-pre-wrap">{plano.avaliacao}</p>
            </div>
          </div>

          {/* Observações */}
          {plano.observacoes && (
            <div className="bg-white rounded-lg shadow border border-gray-200 p-6">
              <h2 className="text-lg font-semibold text-gray-900 mb-4">
                Observações
              </h2>
              <div className="prose prose-sm max-w-none">
                <p className="text-gray-700 whitespace-pre-wrap">{plano.observacoes}</p>
              </div>
            </div>
          )}
        </div>

        {/* Sidebar */}
        <div className="space-y-6">
          {/* Recursos */}
          {plano.recursos.length > 0 && (
            <div className="bg-white rounded-lg shadow border border-gray-200 p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">
                Recursos Necessários
              </h3>
              <ul className="space-y-2">
                {plano.recursos.map((recurso, index) => (
                  <li key={index} className="flex items-center text-sm text-gray-700">
                    <div className="h-2 w-2 bg-primary-600 rounded-full mr-3 flex-shrink-0"></div>
                    {recurso}
                  </li>
                ))}
              </ul>
            </div>
          )}

          {/* Tags */}
          {plano.tags.length > 0 && (
            <div className="bg-white rounded-lg shadow border border-gray-200 p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
                <Tag className="h-4 w-4 mr-2" />
                Tags
              </h3>
              <div className="flex flex-wrap gap-2">
                {plano.tags.map((tag, index) => (
                  <span
                    key={index}
                    className="px-2 py-1 text-xs font-medium bg-primary-100 text-primary-800 rounded-full"
                  >
                    {tag}
                  </span>
                ))}
              </div>
            </div>
          )}

          {/* Informações */}
          <div className="bg-white rounded-lg shadow border border-gray-200 p-6">
            <h3 className="text-lg font-semibold text-gray-900 mb-4">
              Informações
            </h3>
            <div className="space-y-3 text-sm">
              <div>
                <span className="font-medium text-gray-700">Criado em:</span>
                <p className="text-gray-600">
                  {new Date(plano.dataCriacao).toLocaleDateString('pt-BR', {
                    day: '2-digit',
                    month: '2-digit',
                    year: 'numeric',
                    hour: '2-digit',
                    minute: '2-digit'
                  })}
                </p>
              </div>
              <div>
                <span className="font-medium text-gray-700">Última edição:</span>
                <p className="text-gray-600">
                  {new Date(plano.dataUltimaEdicao).toLocaleDateString('pt-BR', {
                    day: '2-digit',
                    month: '2-digit',
                    year: 'numeric',
                    hour: '2-digit',
                    minute: '2-digit'
                  })}
                </p>
              </div>
              <div>
                <span className="font-medium text-gray-700">Status:</span>
                <p className="text-gray-600 capitalize">{plano.status}</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default PlanoView;