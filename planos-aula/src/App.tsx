import React, { useState, useEffect } from 'react';
import Header from './components/Header';
import Sidebar from './components/Sidebar';
import Dashboard from './components/Dashboard';
import PlanoForm from './components/PlanoForm';
import PlanosList from './components/PlanosList';
import PlanoView from './components/PlanoView';
import { planosService } from './services/planosService';
import { PlanoAula, DashboardStats } from './types';

type ViewType = 'dashboard' | 'planos' | 'novo-plano' | 'editar-plano' | 'visualizar-plano' | 'buscar' | 'disciplinas' | 'relatorios';

function App() {
  const [activeView, setActiveView] = useState<ViewType>('dashboard');
  const [planos, setPlanos] = useState<PlanoAula[]>([]);
  const [stats, setStats] = useState<DashboardStats>({
    totalPlanos: 0,
    planosFinalizados: 0,
    planosRascunho: 0,
    planosAplicados: 0,
    disciplinas: [],
    series: []
  });
  const [selectedPlano, setSelectedPlano] = useState<PlanoAula | null>(null);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = () => {
    const planosData = planosService.getAllPlanos();
    const statsData = planosService.getDashboardStats();
    setPlanos(planosData);
    setStats(statsData);
  };

  const handleViewChange = (view: string) => {
    setActiveView(view as ViewType);
    setSelectedPlano(null);
  };

  const handleSavePlano = (planoData: Omit<PlanoAula, 'id' | 'dataCriacao' | 'dataUltimaEdicao'>) => {
    if (selectedPlano) {
      // Editar plano existente
      planosService.updatePlano(selectedPlano.id, planoData);
    } else {
      // Criar novo plano
      planosService.createPlano(planoData);
    }
    
    loadData();
    setActiveView('planos');
    setSelectedPlano(null);
  };

  const handleEditPlano = (plano: PlanoAula) => {
    setSelectedPlano(plano);
    setActiveView('editar-plano');
  };

  const handleViewPlano = (plano: PlanoAula) => {
    setSelectedPlano(plano);
    setActiveView('visualizar-plano');
  };

  const handleDeletePlano = (id: string) => {
    if (window.confirm('Tem certeza que deseja excluir este plano de aula?')) {
      planosService.deletePlano(id);
      loadData();
      if (selectedPlano?.id === id) {
        setSelectedPlano(null);
        setActiveView('planos');
      }
    }
  };

  const handleCancelForm = () => {
    setSelectedPlano(null);
    setActiveView('planos');
  };

  const handleBackFromView = () => {
    setSelectedPlano(null);
    setActiveView('planos');
  };

  const renderContent = () => {
    switch (activeView) {
      case 'dashboard':
        return (
          <Dashboard
            stats={stats}
            recentPlanos={planosService.getRecentPlanos()}
            onViewPlano={handleViewPlano}
          />
        );

      case 'planos':
      case 'buscar':
        return (
          <PlanosList
            planos={planos}
            onEdit={handleEditPlano}
            onDelete={handleDeletePlano}
            onView={handleViewPlano}
          />
        );

      case 'novo-plano':
        return (
          <PlanoForm
            onSave={handleSavePlano}
            onCancel={handleCancelForm}
          />
        );

      case 'editar-plano':
        return selectedPlano ? (
          <PlanoForm
            plano={selectedPlano}
            onSave={handleSavePlano}
            onCancel={handleCancelForm}
          />
        ) : null;

      case 'visualizar-plano':
        return selectedPlano ? (
          <PlanoView
            plano={selectedPlano}
            onBack={handleBackFromView}
            onEdit={() => handleEditPlano(selectedPlano)}
            onDelete={() => handleDeletePlano(selectedPlano.id)}
          />
        ) : null;

      case 'disciplinas':
        return (
          <div className="p-6">
            <h2 className="text-2xl font-bold text-gray-900 mb-4">Disciplinas</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {stats.disciplinas.map((disciplina, index) => {
                const planosCount = planos.filter(p => p.disciplina === disciplina).length;
                return (
                  <div key={index} className="bg-white p-6 rounded-lg shadow border border-gray-200">
                    <h3 className="text-lg font-medium text-gray-900 mb-2">{disciplina}</h3>
                    <p className="text-sm text-gray-600">{planosCount} plano(s)</p>
                  </div>
                );
              })}
            </div>
          </div>
        );

      case 'relatorios':
        return (
          <div className="p-6">
            <h2 className="text-2xl font-bold text-gray-900 mb-4">Relatórios</h2>
            <div className="bg-white p-6 rounded-lg shadow border border-gray-200">
              <h3 className="text-lg font-medium text-gray-900 mb-4">Estatísticas Gerais</h3>
              <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                <div className="text-center">
                  <div className="text-2xl font-bold text-primary-600">{stats.totalPlanos}</div>
                  <div className="text-sm text-gray-600">Total de Planos</div>
                </div>
                <div className="text-center">
                  <div className="text-2xl font-bold text-green-600">{stats.planosFinalizados}</div>
                  <div className="text-sm text-gray-600">Finalizados</div>
                </div>
                <div className="text-center">
                  <div className="text-2xl font-bold text-yellow-600">{stats.planosRascunho}</div>
                  <div className="text-sm text-gray-600">Rascunhos</div>
                </div>
                <div className="text-center">
                  <div className="text-2xl font-bold text-purple-600">{stats.planosAplicados}</div>
                  <div className="text-sm text-gray-600">Aplicados</div>
                </div>
              </div>
            </div>
          </div>
        );

      default:
        return <Dashboard stats={stats} recentPlanos={planosService.getRecentPlanos()} onViewPlano={handleViewPlano} />;
    }
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <Header />
      <div className="flex">
        <Sidebar activeView={activeView} onViewChange={handleViewChange} />
        <main className="flex-1 overflow-auto">
          {renderContent()}
        </main>
      </div>
    </div>
  );
}

export default App;
