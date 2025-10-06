import React, { useState } from 'react'
import { api } from '../shared/api'

export const Login: React.FC<{ onLoggedIn: () => void }> = ({ onLoggedIn }) => {
  const [username, setUsername] = useState('professor')
  const [password, setPassword] = useState('123')
  const [error, setError] = useState<string | null>(null)

  const submit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError(null)
    try {
      await api.post('/api/auth/login', { username, password })
      onLoggedIn()
    } catch (err: any) {
      setError(err?.response?.data?.error || 'Erro ao entrar')
    }
  }

  return (
    <div style={{ maxWidth: 360, margin: '64px auto', fontFamily: 'system-ui, sans-serif' }}>
      <h1>Entrar</h1>
      <form onSubmit={submit}>
        <label>Usuário</label>
        <input value={username} onChange={e => setUsername(e.target.value)} style={{ width: '100%', padding: 8, marginBottom: 8 }} />
        <label>Senha</label>
        <input type="password" value={password} onChange={e => setPassword(e.target.value)} style={{ width: '100%', padding: 8, marginBottom: 8 }} />
        {error && <div style={{ color: 'red', marginBottom: 8 }}>{error}</div>}
        <button type="submit">Entrar</button>
      </form>
    </div>
  )
}
