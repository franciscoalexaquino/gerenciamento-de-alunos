import React from 'react';
import { 
  Home, 
  FileText, 
  Plus, 
  Search, 
  BookOpen, 
  BarChart3,
  Filter
} from 'lucide-react';

interface SidebarProps {
  activeView: string;
  onViewChange: (view: string) => void;
}

const Sidebar: React.FC<SidebarProps> = ({ activeView, onViewChange }) => {
  const menuItems = [
    { id: 'dashboard', label: 'Dashboard', icon: Home },
    { id: 'planos', label: 'Meus Planos', icon: FileText },
    { id: 'novo-plano', label: 'Novo Plano', icon: Plus },
    { id: 'buscar', label: 'Buscar', icon: Search },
    { id: 'disciplinas', label: 'Disciplinas', icon: BookOpen },
    { id: 'relatorios', label: 'Relatórios', icon: BarChart3 },
  ];

  return (
    <div className="bg-white w-64 min-h-screen shadow-sm border-r border-gray-200">
      <nav className="mt-8 px-4">
        <ul className="space-y-2">
          {menuItems.map((item) => {
            const Icon = item.icon;
            const isActive = activeView === item.id;
            
            return (
              <li key={item.id}>
                <button
                  onClick={() => onViewChange(item.id)}
                  className={`w-full flex items-center px-4 py-2 text-sm font-medium rounded-md transition-colors ${
                    isActive
                      ? 'bg-primary-100 text-primary-700 border-r-2 border-primary-600'
                      : 'text-gray-600 hover:bg-gray-50 hover:text-gray-900'
                  }`}
                >
                  <Icon className={`mr-3 h-5 w-5 ${isActive ? 'text-primary-600' : 'text-gray-400'}`} />
                  {item.label}
                </button>
              </li>
            );
          })}
        </ul>
      </nav>

      {/* Filtros rápidos */}
      <div className="mt-8 px-4">
        <h3 className="text-xs font-semibold text-gray-500 uppercase tracking-wide mb-3">
          Filtros Rápidos
        </h3>
        <div className="space-y-1">
          <button className="w-full flex items-center px-2 py-1 text-sm text-gray-600 hover:bg-gray-50 rounded">
            <Filter className="mr-2 h-4 w-4" />
            Rascunhos
          </button>
          <button className="w-full flex items-center px-2 py-1 text-sm text-gray-600 hover:bg-gray-50 rounded">
            <Filter className="mr-2 h-4 w-4" />
            Finalizados
          </button>
          <button className="w-full flex items-center px-2 py-1 text-sm text-gray-600 hover:bg-gray-50 rounded">
            <Filter className="mr-2 h-4 w-4" />
            Aplicados
          </button>
        </div>
      </div>
    </div>
  );
};

export default Sidebar;