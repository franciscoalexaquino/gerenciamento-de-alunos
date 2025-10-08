import React from 'react';
import { 
  FileText, 
  CheckCircle, 
  Clock, 
  BookOpen,
  TrendingUp,
  Calendar
} from 'lucide-react';
import { DashboardStats, PlanoAula } from '../types';

interface DashboardProps {
  stats: DashboardStats;
  recentPlanos: PlanoAula[];
  onViewPlano: (plano: PlanoAula) => void;
}

const Dashboard: React.FC<DashboardProps> = ({ stats, recentPlanos, onViewPlano }) => {
  const statCards = [
    {
      title: 'Total de Planos',
      value: stats.totalPlanos,
      icon: FileText,
      color: 'bg-blue-500',
      textColor: 'text-blue-600',
      bgColor: 'bg-blue-50'
    },
    {
      title: 'Finalizados',
      value: stats.planosFinalizados,
      icon: CheckCircle,
      color: 'bg-green-500',
      textColor: 'text-green-600',
      bgColor: 'bg-green-50'
    },
    {
      title: 'Rascunhos',
      value: stats.planosRascunho,
      icon: Clock,
      color: 'bg-yellow-500',
      textColor: 'text-yellow-600',
      bgColor: 'bg-yellow-50'
    },
    {
      title: 'Aplicados',
      value: stats.planosAplicados,
      icon: TrendingUp,
      color: 'bg-purple-500',
      textColor: 'text-purple-600',
      bgColor: 'bg-purple-50'
    }
  ];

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
      <div className="mb-8">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">Dashboard</h2>
        <p className="text-gray-600">Visão geral dos seus planos de aula</p>
      </div>

      {/* Cards de estatísticas */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        {statCards.map((card, index) => {
          const Icon = card.icon;
          return (
            <div key={index} className={`${card.bgColor} rounded-lg p-6`}>
              <div className="flex items-center">
                <div className={`${card.color} rounded-md p-3`}>
                  <Icon className="h-6 w-6 text-white" />
                </div>
                <div className="ml-4">
                  <p className="text-sm font-medium text-gray-600">{card.title}</p>
                  <p className={`text-2xl font-bold ${card.textColor}`}>{card.value}</p>
                </div>
              </div>
            </div>
          );
        })}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Planos Recentes */}
        <div className="bg-white rounded-lg shadow border border-gray-200">
          <div className="px-6 py-4 border-b border-gray-200">
            <h3 className="text-lg font-medium text-gray-900">Planos Recentes</h3>
          </div>
          <div className="p-6">
            {recentPlanos.length === 0 ? (
              <p className="text-gray-500 text-center py-4">Nenhum plano encontrado</p>
            ) : (
              <div className="space-y-4">
                {recentPlanos.slice(0, 5).map((plano) => (
                  <div 
                    key={plano.id} 
                    className="flex items-center justify-between p-3 hover:bg-gray-50 rounded-md cursor-pointer"
                    onClick={() => onViewPlano(plano)}
                  >
                    <div className="flex-1">
                      <h4 className="text-sm font-medium text-gray-900">{plano.titulo}</h4>
                      <p className="text-xs text-gray-500">{plano.disciplina} - {plano.serie}</p>
                    </div>
                    <div className="flex items-center space-x-2">
                      <span className={`px-2 py-1 text-xs font-medium rounded-full ${getStatusBadge(plano.status)}`}>
                        {plano.status}
                      </span>
                      <Calendar className="h-4 w-4 text-gray-400" />
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>

        {/* Disciplinas */}
        <div className="bg-white rounded-lg shadow border border-gray-200">
          <div className="px-6 py-4 border-b border-gray-200">
            <h3 className="text-lg font-medium text-gray-900">Disciplinas</h3>
          </div>
          <div className="p-6">
            {stats.disciplinas.length === 0 ? (
              <p className="text-gray-500 text-center py-4">Nenhuma disciplina encontrada</p>
            ) : (
              <div className="space-y-2">
                {stats.disciplinas.map((disciplina, index) => (
                  <div key={index} className="flex items-center p-2 hover:bg-gray-50 rounded-md">
                    <BookOpen className="h-4 w-4 text-primary-600 mr-3" />
                    <span className="text-sm text-gray-900">{disciplina}</span>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;