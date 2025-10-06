import { useState } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { Input } from './ui/input';
import { Label } from './ui/label';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from './ui/select';

export default function ProcessarPDF({ onClose, onSuccess }) {
  const [pdfFile, setPdfFile] = useState(null);
  const [bimestre, setBimestre] = useState('1');
  const [anoLetivo, setAnoLetivo] = useState('2025');
  const [processing, setProcessing] = useState(false);
  const [message, setMessage] = useState('');

  const handleFileChange = (e) => {
    const file = e.target.files[0];
    if (file && file.type === 'application/pdf') {
      setPdfFile(file);
      setMessage('');
    } else {
      setMessage('❌ Por favor, selecione um arquivo PDF válido');
    }
  };

  const handleSubmit = async () => {
    if (!pdfFile) {
      setMessage('❌ Selecione um arquivo PDF');
      return;
    }
    
    setProcessing(true);
    setMessage('🔄 Enviando PDF para processamento...');
    
    try {
      const formData = new FormData();
      formData.append('pdf', pdfFile);
      formData.append('periodo', bimestre);
      formData.append('ano_letivo', anoLetivo);
      
      const response = await fetch('/api/upload-pdf', {
        method: 'POST',
        credentials: 'include',
        body: formData
      });
      
      const data = await response.json();
      
      if (response.ok) {
        setMessage(`✅ ${data.message}`);
        setTimeout(() => {
          onSuccess();
        }, 1500);
      } else {
        setMessage(`❌ Erro: ${data.error}`);
        setProcessing(false);
      }
    } catch (error) {
      setMessage(`❌ Erro ao enviar: ${error.message}`);
      setProcessing(false);
    }
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
      <Card className="w-full max-w-2xl">
        <CardHeader>
          <CardTitle>Processar PDF e Adicionar Bimestre</CardTitle>
          <CardDescription>
            O PDF será processado no servidor. Aguarde o processamento.
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div>
            <Label htmlFor="bimestre">Bimestre</Label>
            <Select value={bimestre} onValueChange={setBimestre}>
              <SelectTrigger>
                <SelectValue />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="1">1º Bimestre</SelectItem>
                <SelectItem value="2">2º Bimestre</SelectItem>
                <SelectItem value="3">3º Bimestre</SelectItem>
                <SelectItem value="4">4º Bimestre</SelectItem>
              </SelectContent>
            </Select>
          </div>

          <div>
            <Label htmlFor="anoLetivo">Ano Letivo</Label>
            <Input
              id="anoLetivo"
              type="number"
              value={anoLetivo}
              onChange={(e) => setAnoLetivo(e.target.value)}
            />
          </div>

          <div>
            <Label htmlFor="pdf">Arquivo PDF</Label>
            <Input
              id="pdf"
              type="file"
              accept=".pdf"
              onChange={handleFileChange}
            />
            {pdfFile && (
              <p className="text-sm text-gray-600 mt-1">
                Arquivo selecionado: {pdfFile.name}
              </p>
            )}
          </div>

          {message && (
            <div className={`p-3 rounded ${
              message.startsWith('✅') ? 'bg-green-100 text-green-800' :
              message.startsWith('❌') ? 'bg-red-100 text-red-800' :
              'bg-blue-100 text-blue-800'
            }`}>
              {message}
            </div>
          )}

          <div className="flex gap-2 justify-end">
            <Button variant="outline" onClick={onClose} disabled={processing}>
              Cancelar
            </Button>
            <Button onClick={handleSubmit} disabled={processing || !pdfFile}>
              {processing ? 'Processando...' : 'Processar PDF'}
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
