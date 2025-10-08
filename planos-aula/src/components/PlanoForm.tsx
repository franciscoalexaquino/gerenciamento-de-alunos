import React, { useState, useEffect } from 'react';
import { Save, X, Plus, Trash2 } from 'lucide-react';
import { PlanoAula } from '../types';

interface PlanoFormProps {
  plano?: PlanoAula;
  onSave: (plano: Omit<PlanoAula, 'id' | 'dataCriacao' | 'dataUltimaEdicao'>) => void;
  onCancel: () => void;
}

const PlanoForm: React.FC<PlanoFormProps> = ({ plano, onSave, onCancel }) => {
  const [formData, setFormData] = useState({
    titulo: '',
    disciplina: '',
    serie: '',
    duracao: 50,
    objetivos: [''],
    conteudo: '',
    metodologia: '',
    recursos: [''],
    avaliacao: '',
    observacoes: '',
    status: 'rascunho' as const,
    tags: ['']
  });

  useEffect(() => {
    if (plano) {
      setFormData({
        titulo: plano.titulo,
        disciplina: plano.disciplina,
        serie: plano.serie,
        duracao: plano.duracao,
        objetivos: plano.objetivos.length > 0 ? plano.objetivos : [''],
        conteudo: plano.conteudo,
        metodologia: plano.metodologia,
        recursos: plano.recursos.length > 0 ? plano.recursos : [''],
        avaliacao: plano.avaliacao,
        observacoes: plano.observacoes || '',
        status: plano.status,
        tags: plano.tags.length > 0 ? plano.tags : ['']
      });
    }
  }, [plano]);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    
    const cleanedData = {
      ...formData,
      objetivos: formData.objetivos.filter(obj => obj.trim() !== ''),
      recursos: formData.recursos.filter(rec => rec.trim() !== ''),
      tags: formData.tags.filter(tag => tag.trim() !== '')
    };

    onSave(cleanedData);
  };

  const addArrayItem = (field: 'objetivos' | 'recursos' | 'tags') => {
    setFormData(prev => ({
      ...prev,
      [field]: [...prev[field], '']
    }));
  };

  const removeArrayItem = (field: 'objetivos' | 'recursos' | 'tags', index: number) => {
    setFormData(prev => ({
      ...prev,
      [field]: prev[field].filter((_, i) => i !== index)
    }));
  };

  const updateArrayItem = (field: 'objetivos' | 'recursos' | 'tags', index: number, value: string) => {
    setFormData(prev => ({
      ...prev,
      [field]: prev[field].map((item, i) => i === index ? value : item)
    }));
  };

  const disciplinas = [
    'Matemática', 'Português', 'História', 'Geografia', 'Ciências',
    'Física', 'Química', 'Biologia', 'Inglês', 'Educação Física',
    'Arte', 'Filosofia', 'Sociologia'
  ];

  const series = [
    '1º Ano EF', '2º Ano EF', '3º Ano EF', '4º Ano EF', '5º Ano EF',
    '6º Ano EF', '7º Ano EF', '8º Ano EF', '9º Ano EF',
    '1º Ano EM', '2º Ano EM', '3º Ano EM'
  ];

  return (
    <div className="p-6">
      <div className="mb-6">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">
          {plano ? 'Editar Plano de Aula' : 'Novo Plano de Aula'}
        </h2>
        <p className="text-gray-600">Preencha os dados do plano de aula</p>
      </div>

      <form onSubmit={handleSubmit} className="space-y-6">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Título */}
          <div className="lg:col-span-2">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Título do Plano *
            </label>
            <input
              type="text"
              required
              value={formData.titulo}
              onChange={(e) => setFormData(prev => ({ ...prev, titulo: e.target.value }))}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
              placeholder="Ex: Introdução à Álgebra Linear"
            />
          </div>

          {/* Disciplina */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Disciplina *
            </label>
            <select
              required
              value={formData.disciplina}
              onChange={(e) => setFormData(prev => ({ ...prev, disciplina: e.target.value }))}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            >
              <option value="">Selecione uma disciplina</option>
              {disciplinas.map(disciplina => (
                <option key={disciplina} value={disciplina}>{disciplina}</option>
              ))}
            </select>
          </div>

          {/* Série */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Série *
            </label>
            <select
              required
              value={formData.serie}
              onChange={(e) => setFormData(prev => ({ ...prev, serie: e.target.value }))}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            >
              <option value="">Selecione uma série</option>
              {series.map(serie => (
                <option key={serie} value={serie}>{serie}</option>
              ))}
            </select>
          </div>

          {/* Duração */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Duração (minutos) *
            </label>
            <input
              type="number"
              required
              min="1"
              value={formData.duracao}
              onChange={(e) => setFormData(prev => ({ ...prev, duracao: parseInt(e.target.value) }))}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            />
          </div>

          {/* Status */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Status
            </label>
            <select
              value={formData.status}
              onChange={(e) => setFormData(prev => ({ ...prev, status: e.target.value as any }))}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            >
              <option value="rascunho">Rascunho</option>
              <option value="finalizado">Finalizado</option>
              <option value="aplicado">Aplicado</option>
            </select>
          </div>
        </div>

        {/* Objetivos */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Objetivos *
          </label>
          {formData.objetivos.map((objetivo, index) => (
            <div key={index} className="flex items-center space-x-2 mb-2">
              <input
                type="text"
                value={objetivo}
                onChange={(e) => updateArrayItem('objetivos', index, e.target.value)}
                className="flex-1 px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                placeholder="Digite um objetivo"
              />
              {formData.objetivos.length > 1 && (
                <button
                  type="button"
                  onClick={() => removeArrayItem('objetivos', index)}
                  className="p-2 text-red-600 hover:bg-red-50 rounded-md"
                >
                  <Trash2 className="h-4 w-4" />
                </button>
              )}
            </div>
          ))}
          <button
            type="button"
            onClick={() => addArrayItem('objetivos')}
            className="flex items-center text-primary-600 hover:text-primary-700 text-sm"
          >
            <Plus className="h-4 w-4 mr-1" />
            Adicionar objetivo
          </button>
        </div>

        {/* Conteúdo */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Conteúdo *
          </label>
          <textarea
            required
            rows={4}
            value={formData.conteudo}
            onChange={(e) => setFormData(prev => ({ ...prev, conteudo: e.target.value }))}
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            placeholder="Descreva o conteúdo que será abordado na aula"
          />
        </div>

        {/* Metodologia */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Metodologia *
          </label>
          <textarea
            required
            rows={4}
            value={formData.metodologia}
            onChange={(e) => setFormData(prev => ({ ...prev, metodologia: e.target.value }))}
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            placeholder="Descreva como a aula será conduzida"
          />
        </div>

        {/* Recursos */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Recursos Necessários
          </label>
          {formData.recursos.map((recurso, index) => (
            <div key={index} className="flex items-center space-x-2 mb-2">
              <input
                type="text"
                value={recurso}
                onChange={(e) => updateArrayItem('recursos', index, e.target.value)}
                className="flex-1 px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                placeholder="Digite um recurso"
              />
              {formData.recursos.length > 1 && (
                <button
                  type="button"
                  onClick={() => removeArrayItem('recursos', index)}
                  className="p-2 text-red-600 hover:bg-red-50 rounded-md"
                >
                  <Trash2 className="h-4 w-4" />
                </button>
              )}
            </div>
          ))}
          <button
            type="button"
            onClick={() => addArrayItem('recursos')}
            className="flex items-center text-primary-600 hover:text-primary-700 text-sm"
          >
            <Plus className="h-4 w-4 mr-1" />
            Adicionar recurso
          </button>
        </div>

        {/* Avaliação */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Avaliação *
          </label>
          <textarea
            required
            rows={3}
            value={formData.avaliacao}
            onChange={(e) => setFormData(prev => ({ ...prev, avaliacao: e.target.value }))}
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            placeholder="Como os alunos serão avaliados?"
          />
        </div>

        {/* Tags */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Tags
          </label>
          {formData.tags.map((tag, index) => (
            <div key={index} className="flex items-center space-x-2 mb-2">
              <input
                type="text"
                value={tag}
                onChange={(e) => updateArrayItem('tags', index, e.target.value)}
                className="flex-1 px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                placeholder="Digite uma tag"
              />
              {formData.tags.length > 1 && (
                <button
                  type="button"
                  onClick={() => removeArrayItem('tags', index)}
                  className="p-2 text-red-600 hover:bg-red-50 rounded-md"
                >
                  <Trash2 className="h-4 w-4" />
                </button>
              )}
            </div>
          ))}
          <button
            type="button"
            onClick={() => addArrayItem('tags')}
            className="flex items-center text-primary-600 hover:text-primary-700 text-sm"
          >
            <Plus className="h-4 w-4 mr-1" />
            Adicionar tag
          </button>
        </div>

        {/* Observações */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Observações
          </label>
          <textarea
            rows={3}
            value={formData.observacoes}
            onChange={(e) => setFormData(prev => ({ ...prev, observacoes: e.target.value }))}
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            placeholder="Observações adicionais (opcional)"
          />
        </div>

        {/* Botões */}
        <div className="flex justify-end space-x-4 pt-6 border-t border-gray-200">
          <button
            type="button"
            onClick={onCancel}
            className="px-4 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded-md hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
          >
            <X className="h-4 w-4 mr-2 inline" />
            Cancelar
          </button>
          <button
            type="submit"
            className="px-4 py-2 text-sm font-medium text-white bg-primary-600 border border-transparent rounded-md hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-primary-500 focus:ring-offset-2"
          >
            <Save className="h-4 w-4 mr-2 inline" />
            Salvar Plano
          </button>
        </div>
      </form>
    </div>
  );
};

export default PlanoForm;