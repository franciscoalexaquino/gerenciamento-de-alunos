import React, { useEffect, useState } from 'react'
import { Login } from './auth/Login'
import { Dashboard } from './dashboard/Dashboard'
import { api } from './shared/api'

export const App: React.FC = () => {
  const [auth, setAuth] = useState<{ authenticated: boolean, username?: string }>({ authenticated: false })

  useEffect(() => {
    api.get('/api/auth/check-session', { withCredentials: true }).then(r => {
      setAuth(r.data)
    }).catch(() => setAuth({ authenticated: false }))
  }, [])

  if (!auth.authenticated) {
    return <Login onLoggedIn={() => setAuth({ authenticated: true })} />
  }

  return <Dashboard />
}
