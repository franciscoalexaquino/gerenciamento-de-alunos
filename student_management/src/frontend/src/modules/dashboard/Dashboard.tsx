import React, { useEffect, useMemo, useState } from 'react'
import { api } from '../shared/api'
import { Upload } from './Upload'
import { PieChart, Pie, Cell, BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts'

const STATUS_COLORS: Record<string, string> = {
  'Aprovado': '#22c55e',
  'Recuperação': '#eab308',
  'Reprovado': '#ef4444'
}

export const Dashboard: React.FC = () => {
  const [periods, setPeriods] = useState<Array<{ id: number, name: string }>>([])
  const [selected, setSelected] = useState<number | null>(null)
  const [stats, setStats] = useState<any | null>(null)
  const [students, setStudents] = useState<any[]>([])

  const loadPeriods = async () => {
    const r = await api.get('/api/periodos')
    setPeriods(r.data)
    if (r.data.length && !selected) setSelected(r.data[0].id)
  }
  useEffect(() => { loadPeriods() }, [])

  useEffect(() => {
    if (!selected) return
    api.get(`/api/periodos/${selected}/estatisticas`).then(r => setStats(r.data))
    api.get(`/api/periodos/${selected}/alunos`).then(r => setStudents(r.data))
  }, [selected])

  const statusPie = useMemo(() => {
    if (!stats) return []
    return Object.entries(stats.status_distribution).map(([name, value]) => ({ name, value }))
  }, [stats])

  const disciplineBars = useMemo(() => {
    if (!stats) return []
    return Object.entries(stats.discipline_averages).map(([name, avg]) => ({ name, avg }))
  }, [stats])

  return (
    <div style={{ maxWidth: 1200, margin: '24px auto', padding: 16, fontFamily: 'system-ui, sans-serif' }}>
      <h2>Dashboard</h2>
      <Upload onUploaded={loadPeriods} />
      <div style={{ margin: '16px 0' }}>
        <label>Período: </label>
        <select value={selected ?? ''} onChange={e => setSelected(Number(e.target.value))}>
          {periods.map(p => <option key={p.id} value={p.id}>{p.name}</option>)}
        </select>
      </div>

      {stats && (
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 16 }}>
          <div>
            <h3>Distribuição de Status</h3>
            <ResponsiveContainer width="100%" height={280}>
              <PieChart>
                <Pie data={statusPie} dataKey="value" nameKey="name" label>
                  {statusPie.map((entry, idx) => (
                    <Cell key={`cell-${idx}`} fill={STATUS_COLORS[entry.name] || '#94a3b8'} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </div>

          <div>
            <h3>Média por Disciplina</h3>
            <ResponsiveContainer width="100%" height={280}>
              <BarChart data={disciplineBars}>
                <XAxis dataKey="name" angle={-20} height={60} interval={0} />
                <YAxis domain={[0, 10]} />
                <Tooltip />
                <Bar dataKey="avg" fill="#3b82f6" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      )}

      <div style={{ marginTop: 24 }}>
        <h3>Alunos</h3>
        <table width="100%" cellPadding={8} style={{ borderCollapse: 'collapse' }}>
          <thead>
            <tr>
              <th style={{ textAlign: 'left' }}>Nome</th>
              <th>Média</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {students.map(s => (
              <tr key={s.student_id} style={{ borderTop: '1px solid #e5e7eb' }}>
                <td>{s.name}</td>
                <td>{s.average}</td>
                <td style={{ color: STATUS_COLORS[s.status] || '#111827' }}>{s.status}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}
