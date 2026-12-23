
import { useCallback, useEffect, useState } from 'react'
import {
  Activity, Cpu, MemoryStick, HardDrive, TrendingUp, RefreshCw,
} from 'lucide-react'
import {
  ResponsiveContainer, LineChart, Line, XAxis, YAxis,
  CartesianGrid, Tooltip, Legend,
} from 'recharts'
import { zentrixAPI } from '../services/api'

type Metrics = {
  cpu_percent?: number
  memory_percent?: number
  disk_percent?: number
}

type Sample = Metrics & {
  timestamp?: string
}

type AnalyticsProps = {
  metrics?: Metrics
}

function Analytics({ metrics = {} }: AnalyticsProps) {
  const [history, setHistory] = useState<Sample[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  const loadHistory = useCallback(async () => {
    try {
      setError('')
      const response = await zentrixAPI.telemetryHistory(50)
      const samples = response.data.samples

      setHistory(
        samples.map((sample: Sample, index: number) => ({
          ...sample,
          time: sample.timestamp
            ? new Date(sample.timestamp).toLocaleTimeString()
            : `Sample ${index + 1}`,
        }))
      )
    } catch {
      setError('Unable to load historical telemetry.')
    } finally {
      setLoading(false)
    }
  }, [])
useEffect(() => {
  const timer = window.setTimeout(() => {
    void loadHistory()
  }, 0)

  return () => window.clearTimeout(timer)
}, [loadHistory])
  const cards = [
    { name: 'CPU Usage', value: metrics.cpu_percent, icon: Cpu },
    { name: 'Memory Usage', value: metrics.memory_percent, icon: MemoryStick },
    { name: 'Disk Usage', value: metrics.disk_percent, icon: HardDrive },
  ]

  return (
    <div className="page-container">
      <header className="topbar">
        <div>
          <div className="eyebrow">SYSTEM WORKSPACE / ANALYTICS</div>
          <h1>Performance Analytics</h1>
          <p>Live resource utilisation and historical telemetry trends.</p>
        </div>
        <button className="action-button" onClick={() => void loadHistory()}>
          <RefreshCw size={16} /> Refresh
        </button>
      </header>

      <section className="metric-grid">
        {cards.map((card) => {
          const Icon = card.icon
          const value = card.value

          return (
            <article className="metric-card" key={card.name}>
              <div className="metric-heading">
                <span>{card.name}</span>
                <div className="metric-icon"><Icon size={19} /></div>
              </div>
              <div className="metric-value">
                {typeof value === 'number' ? value.toFixed(1) : '--'}
                <span>%</span>
              </div>
              <div className="metric-track">
                <div
                  className="metric-fill"
                  style={{
                    width: `${Math.min(100, Math.max(0, value ?? 0))}%`,
                  }}
                />
              </div>
            </article>
          )
        })}
      </section>

      <section className="panel">
        <div className="panel-heading">
          <div>
            <h3><TrendingUp size={18} /> Historical System Performance</h3>
            <p>CPU, memory and disk utilisation from stored telemetry samples.</p>
          </div>
          <Activity size={22} />
        </div>

        {loading ? (
          <p>Loading historical telemetry...</p>
        ) : error ? (
          <p>{error}</p>
        ) : history.length === 0 ? (
          <p>No historical samples available yet. Keep monitoring active.</p>
        ) : (
          <>
            <div style={{ width: '100%', height: 320, marginTop: 20 }}>
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={history}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="time" />
                  <YAxis domain={[0, 100]} unit="%" />
                  <Tooltip />
                  <Legend />
                  <Line
                    type="monotone"
                    dataKey="cpu_percent"
                    name="CPU"
                    stroke="#3b82f6"
                    strokeWidth={2}
                    dot={false}
                  />
                  <Line
                    type="monotone"
                    dataKey="memory_percent"
                    name="Memory"
                    stroke="#a855f7"
                    strokeWidth={2}
                    dot={false}
                  />
                  <Line
                    type="monotone"
                    dataKey="disk_percent"
                    name="Disk"
                    stroke="#10b981"
                    strokeWidth={2}
                    dot={false}
                  />
                </LineChart>
              </ResponsiveContainer>
            </div>
            <p>Displaying {history.length} stored telemetry samples.</p>
          </>
        )}
      </section>
    </div>
  )
}

export default Analytics
