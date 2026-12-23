
import { useCallback, useEffect, useState } from 'react'
import {
  Activity,
  AlertTriangle,
  CheckCircle2,
  Cpu,
  Database,
  HardDrive,
  MemoryStick,
  RefreshCw,
  Server,
  ShieldCheck,
  TrendingUp,
  XCircle,
  Bot,
} from 'lucide-react'

import { zentrixAPI } from './services/api'
import Incidents from './pages/Incidents'
import Analytics from './pages/Analytics'
import Recovery from './pages/Recovery'
import AIAgents from './pages/AIAgents'

import './App.css'

type Metrics = {
  cpu_percent?: number
  memory_percent?: number
  disk_percent?: number
  timestamp?: string
}

type Incident = {
  id: number
  timestamp: string
  severity: string
  is_anomaly: number
}

function App() {
  const [activePage, setActivePage] = useState('Overview')
  const [metrics, setMetrics] = useState<Metrics>({})
  const [incidents, setIncidents] = useState<Incident[]>([])
  const [apiStatus, setApiStatus] = useState(false)
  const [loading, setLoading] = useState(true)
  const [analyzing, setAnalyzing] = useState(false)
  const [message, setMessage] = useState('')

  const loadDashboard = useCallback(async () => {
    try {
      const [health, metricResponse, incidentResponse] =
        await Promise.all([
          zentrixAPI.health(),
          zentrixAPI.currentMetrics(),
          zentrixAPI.incidents(25),
        ])

      setApiStatus(health.data.status === 'healthy')
      setMetrics(metricResponse.data)
      setIncidents(incidentResponse.data.items ?? [])
    } catch {
      setApiStatus(false)
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    const initialLoad = window.setTimeout(() => {
      void loadDashboard()
    }, 0)

    const timer = window.setInterval(() => {
      void loadDashboard()
    }, 10000)

    return () => {
      window.clearTimeout(initialLoad)
      window.clearInterval(timer)
    }
  }, [loadDashboard])

  const runAnalysis = async () => {
    setAnalyzing(true)
    setMessage('')

    try {
      await zentrixAPI.analyze()
      setMessage('System analysis completed successfully.')
      await loadDashboard()
    } catch {
      setMessage(
        'Analysis failed. Check that the FastAPI backend is running.'
      )
    } finally {
      setAnalyzing(false)
    }
  }

  const metricCards = [
    {
      name: 'CPU Usage',
      value: metrics.cpu_percent,
      icon: Cpu,
      unit: '%',
    },
    {
      name: 'Memory Usage',
      value: metrics.memory_percent,
      icon: MemoryStick,
      unit: '%',
    },
    {
      name: 'Disk Usage',
      value: metrics.disk_percent,
      icon: HardDrive,
      unit: '%',
    },
  ]

  const riskClass = (severity: string) => {
    const value = severity.toLowerCase()

    if (value === 'critical') return 'critical'
    if (value === 'warning') return 'warning'

    return 'normal'
  }

  return (
    <div className="app-shell">
      <aside className="sidebar">

        <div className="brand">
          <div className="brand-icon">
            <Activity size={24} />
          </div>

          <div>
            <h2>ZENTRIX</h2>
            <span>AI RELIABILITY PLATFORM</span>
          </div>
        </div>

        <button
          className={`nav-item ${activePage === 'Overview' ? 'active' : ''}`}
          onClick={() => setActivePage('Overview')}
        >
          <Activity size={18} /> Overview
        </button>

        <button
          className={`nav-item ${activePage === 'Incidents' ? 'active' : ''}`}
          onClick={() => setActivePage('Incidents')}
        >
          <AlertTriangle size={18} /> Incidents
        </button>

        <button
          className={`nav-item ${activePage === 'Analytics' ? 'active' : ''}`}
          onClick={() => setActivePage('Analytics')}
        >
          <TrendingUp size={18} /> Analytics
        </button>

        <button
          className={`nav-item ${activePage === 'Recovery' ? 'active' : ''}`}
          onClick={() => setActivePage('Recovery')}
        >
          <ShieldCheck size={18} /> Recovery
        </button>

        <button
          className={`nav-item ${activePage === 'AI Agents' ? 'active' : ''}`}
          onClick={() => setActivePage('AI Agents')}
        >
          <Bot size={18} /> AI Agents
        </button>

        <div className="sidebar-bottom">
          <div className="system-mini">
            <span
              className={`status-dot ${apiStatus ? 'online' : 'offline'}`}
            />

            <div>
              <strong>Backend status</strong>
              <small>
                {apiStatus ? 'Connected' : 'Disconnected'}
              </small>
            </div>
          </div>

          <small className="version">
            ZENTRIX AI · Research Prototype
          </small>
        </div>
      </aside>

      <main className="main-content">

        {activePage === 'Incidents' ? (
          <Incidents />

        ) : activePage === 'Analytics' ? (
          <Analytics metrics={metrics} />

        ) : activePage === 'Recovery' ? (
          <Recovery />

        ) : activePage === 'AI Agents' ? (
          <AIAgents />

        ) : (

          <>
            <header className="topbar">
              <div>
                <div className="eyebrow">
                  SYSTEM WORKSPACE / OVERVIEW
                </div>

                <h1>Reliability Overview</h1>

                <p>
                  Monitor system health and investigate potential failures.
                </p>
              </div>

              <div className="top-actions">
                <span
                  className={`connection ${apiStatus ? 'connected' : 'disconnected'}`}
                >
                  <span className="status-dot" />
                  {apiStatus ? 'API Connected' : 'API Offline'}
                </span>

                <button
                  className="refresh-btn"
                  onClick={() => void loadDashboard()}
                >
                  <RefreshCw size={16} /> Refresh
                </button>
              </div>
            </header>

            <section className="welcome-row">
              <div>
                <h2>System monitoring</h2>
                <p>
                  Live host telemetry · Automatically refreshed every 10 seconds
                </p>
              </div>

              <button
                className="analyze-btn"
                onClick={runAnalysis}
                disabled={analyzing || !apiStatus}
              >
                <Activity size={17} />
                {analyzing ? 'Analyzing...' : 'Run AI Analysis'}
              </button>
            </section>

            {message && (
              <div className="notice">{message}</div>
            )}

            <section className="metric-grid">
              {metricCards.map((metric) => {
                const Icon = metric.icon
                const value = metric.value

                return (
                  <article className="metric-card" key={metric.name}>
                    <div className="metric-heading">
                      <span>{metric.name}</span>

                      <div className="metric-icon">
                        <Icon size={19} />
                      </div>
                    </div>

                    <div className="metric-value">
                      {typeof value === 'number'
                        ? value.toFixed(1)
                        : '--'}
                      <span>{metric.unit}</span>
                    </div>

                    <div className="metric-track">
                      <div
                        className={`metric-fill ${
                          (value ?? 0) >= 90
                            ? 'danger'
                            : (value ?? 0) >= 75
                              ? 'caution'
                              : ''
                        }`}
                        style={{
                          width: `${Math.min(
                            100,
                            Math.max(0, value ?? 0)
                          )}%`,
                        }}
                      />
                    </div>

                    <small>
                      {(value ?? 0) >= 90
                        ? 'High utilisation'
                        : (value ?? 0) >= 75
                          ? 'Elevated utilisation'
                          : 'Resource utilisation'}
                    </small>
                  </article>
                )
              })}
            </section>

            <section className="content-grid">
              <article className="panel system-panel">
                <div className="panel-heading">
                  <div>
                    <h3>System health</h3>
                    <p>Current monitoring service status</p>
                  </div>

                  <Server size={20} />
                </div>

                <div className="health-status">
                  {apiStatus ? (
                    <CheckCircle2
                      size={34}
                      className="success-icon"
                    />
                  ) : (
                    <XCircle
                      size={34}
                      className="error-icon"
                    />
                  )}

                  <div>
                    <strong>
                      {apiStatus
                        ? 'Backend operational'
                        : 'Backend unavailable'}
                    </strong>

                    <span>
                      {apiStatus
                        ? 'FastAPI service is responding.'
                        : 'Start the backend to restore monitoring.'}
                    </span>
                  </div>
                </div>

                <div className="health-detail">
                  <span>
                    <Database size={15} />
                    Database-backed monitoring
                  </span>
                  <span>
                    {apiStatus ? 'Connection active' : 'No connection'}
                  </span>
                </div>

                <div className="health-detail">
                  <span>
                    <ShieldCheck size={15} />
                    Recovery mode
                  </span>
                  <span>Approval gated</span>
                </div>

                <div className="health-detail">
                  <span>
                    <Activity size={15} />
                    Data collection
                  </span>
                  <span>
                    {loading ? 'Loading...' : 'Telemetry endpoint'}
                  </span>
                </div>
              </article>

              <article className="panel incidents-panel">
                <div className="panel-heading">
                  <div>
                    <h3>Recent incidents</h3>
                    <p>Latest recorded system analyses</p>
                  </div>

                  <span className="count-badge">
                    {incidents.length} records
                  </span>
                </div>

                {incidents.length === 0 ? (
                  <div className="empty-state">
                    <CheckCircle2 size={28} />
                    <strong>No incidents recorded</strong>
                    <span>
                      Run an analysis to create an incident record.
                    </span>
                  </div>
                ) : (
                  <div className="incident-list">
                    {incidents.slice(0, 8).map((incident) => (
                      <div
                        className="incident-row"
                        key={incident.id}
                      >
                        <div className="incident-symbol">
                          <AlertTriangle size={17} />
                        </div>

                        <div className="incident-info">
                          <strong>
                            Incident #{incident.id}
                          </strong>

                          <span>
                            {new Date(
                              incident.timestamp
                            ).toLocaleString()}
                          </span>
                        </div>

                        <span
                          className={`severity ${riskClass(
                            incident.severity
                          )}`}
                        >
                          {incident.severity}
                        </span>
                      </div>
                    ))}
                  </div>
                )}
              </article>
            </section>

            <footer className="footer">
              <span>
                ZENTRIX AI · Intelligent Software Reliability Monitoring
              </span>

              <span>
                Last telemetry:{' '}
                {metrics.timestamp
                  ? new Date(metrics.timestamp).toLocaleTimeString()
                  : '--'}
              </span>
            </footer>
          </>
        )}
      </main>
    </div>
  )
}

export default App
