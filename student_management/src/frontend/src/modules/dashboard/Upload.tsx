import React, { useState } from 'react'
import { api } from '../shared/api'

export const Upload: React.FC<{ onUploaded: () => void }> = ({ onUploaded }) => {
  const [file, setFile] = useState<File | null>(null)
  const [period, setPeriod] = useState('2025-B1')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const send = async () => {
    if (!file) return
    setLoading(true)
    setError(null)
    const form = new FormData()
    form.append('pdf', file)
    form.append('period_name', period)
    try {
      await api.post('/api/upload-pdf', form, { headers: { 'Content-Type': 'multipart/form-data' } })
      onUploaded()
      setFile(null)
    } catch (err: any) {
      setError(err?.response?.data?.error || 'Erro no upload')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
      <input type="text" value={period} onChange={e => setPeriod(e.target.value)} placeholder="Período" />
      <input type="file" accept="application/pdf" onChange={e => setFile(e.target.files?.[0] || null)} />
      <button onClick={send} disabled={!file || loading}>{loading ? 'Enviando...' : 'Enviar PDF'}</button>
      {error && <span style={{ color: 'red' }}>{error}</span>}
    </div>
  )
}
