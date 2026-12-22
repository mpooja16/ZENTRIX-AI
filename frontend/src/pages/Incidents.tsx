
import { useEffect, useRef, useState } from 'react'
import {
  AlertTriangle, CheckCircle2, Clock, Search,
  RefreshCw, Activity, ChevronRight, ShieldAlert,
} from 'lucide-react'
import { zentrixAPI } from '../services/api'
import './Incidents.css'

type Incident = {
  id: number
  timestamp: string
  severity: string
  is_anomaly: number
}

type IncidentDetail = Incident & {
  payload?: {
    metrics?: {
      cpu_percent?: number
      memory_percent?: number
      disk_percent?: number
    }
    detection?: {
      anomaly_score?: number
      model?: string
      anomalous_metrics?: string[]
    }
    diagnosis?: {
      primary_cause?: string
      confidence_score?: number
      probable_causes?: string[]
      recovery_recommendation?: string
      limitations?: string
    }
    recovery?: {
      mode?: string
      executed?: boolean
      recommended_action?: string
      safety_note?: string
    }
  }
}

function Incidents() {
  const [incidents, setIncidents] = useState<Incident[]>([])
  const [selected, setSelected] = useState<IncidentDetail | null>(null)
  const [filter, setFilter] = useState('all')
  const [search, setSearch] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const detailRef = useRef<HTMLElement | null>(null)

  const loadIncidents = async () => {
    setLoading(true)
    setError('')
    try {
      const response = await zentrixAPI.incidents(100)
      setIncidents(response.data.items ?? [])
    } catch {
      setError('Unable to load incidents. Check the backend connection.')
    } finally {
      setLoading(false)
    }
  }

 useEffect(() => {
  let cancelled = false

  const fetchIncidents = async () => {
    try {
      const response = await zentrixAPI.incidents(100)

      if (!cancelled) {
        setIncidents(response.data.items ?? [])
      }
    } catch {
      if (!cancelled) {
        setError('Unable to load incidents. Check the backend connection.')
      }
    } finally {
      if (!cancelled) {
        setLoading(false)
      }
    }
  }

  void fetchIncidents()

  return () => {
    cancelled = true
  }
}, [])
  const openIncident = async (id: number) => {
  const incident = incidents.find(item => item.id === id)

  if (!incident) return

  // Open the detail panel immediately
  setSelected(incident as IncidentDetail)
  setError('')

  try {
    const response = await zentrixAPI.incidentDetail(id)
    setSelected(response.data)
  } catch (err) {
    console.error('Incident detail error:', err)
    setError(`Could not load full details for incident #${id}.`)
  }
}

  const filtered = incidents.filter((incident) => {
    const matchesFilter =
      filter === 'all' || incident.severity.toLowerCase() === filter
    const matchesSearch = incident.id.toString().includes(search)
    return matchesFilter && matchesSearch
  })

  const severityClass = (severity: string) => {
    const value = severity.toLowerCase()
    return value === 'critical' ? 'critical'
      : value === 'warning' ? 'warning' : 'normal'
  }

  return (
    <div className="incidents-page">
      <header className="incidents-header">
        <div>
          <span className="eyebrow">SYSTEM WORKSPACE / INCIDENTS</span>
          <h1>Incident Management</h1>
          <p>Investigate detected anomalies and system reliability events.</p>
        </div>
        <button className="refresh-btn" onClick={() => void loadIncidents()}>
          <RefreshCw size={16} /> Refresh
        </button>
      </header>

      <div className="incident-stats">
        <div className="incident-stat">
          <Activity size={20} />
          <span>Total incidents</span>
          <strong>{incidents.length}</strong>
        </div>
        <div className="incident-stat">
          <AlertTriangle size={20} />
          <span>Warnings</span>
          <strong>{incidents.filter(i => i.severity.toLowerCase() === 'warning').length}</strong>
        </div>
        <div className="incident-stat">
          <ShieldAlert size={20} />
          <span>Critical</span>
          <strong>{incidents.filter(i => i.severity.toLowerCase() === 'critical').length}</strong>
        </div>
      </div>

      <section className="incidents-panel">
        <div className="incident-toolbar">
          <div>
            <h3>Recorded incidents</h3>
            <p>Live records from the ZENTRIX database</p>
          </div>
          <div className="incident-controls">
            <div className="incident-search">
              <Search size={16} />
              <input
                placeholder="Search ID..."
                value={search}
                onChange={e => setSearch(e.target.value)}
              />
            </div>
            <select value={filter} onChange={e => setFilter(e.target.value)}>
              <option value="all">All severity</option>
              <option value="warning">Warning</option>
              <option value="critical">Critical</option>
              <option value="normal">Normal</option>
            </select>
          </div>
        </div>

        {error && <div className="incident-error">{error}</div>}

        {loading ? (
          <div className="incident-empty">Loading incidents...</div>
        ) : filtered.length === 0 ? (
          <div className="incident-empty">
            <CheckCircle2 size={28} />
            <strong>No matching incidents</strong>
            <span>Try another filter or run a system analysis.</span>
          </div>
        ) : (
          <div className="incident-table">
            {filtered.map(incident => (
              <button
  type="button"
  className={`incident-table-row ${selected?.id === incident.id ? 'selected' : ''}`}
  key={incident.id}
  onClick={() => openIncident(incident.id)}
>
                <div className="incident-row-icon">
                  <AlertTriangle size={18} />
                </div>
                <div className="incident-row-main">
                  <strong>Incident #{incident.id}</strong>
                  <span>
                    <Clock size={13} />
                    {new Date(incident.timestamp).toLocaleString()}
                  </span>
                </div>
                <span className={`severity ${severityClass(incident.severity)}`}>
                  {incident.severity}
                </span>
                <span className="view-details">
  View Details <ChevronRight size={17} />
</span>
              </button>
            ))}
          </div>
        )}
      </section>

      {selected && (
        <section className="incident-detail" ref={detailRef}>
          <div className="incident-detail-heading">
            <div>
              <span className="eyebrow">INCIDENT INVESTIGATION</span>
              <h2>Incident #{selected.id}</h2>
              <p>{new Date(selected.timestamp).toLocaleString()}</p>
            </div>
            <span className={`severity ${severityClass(selected.severity)}`}>
              {selected.severity}
            </span>
          </div>

          <h3>System metrics at detection</h3>
          <div className="detail-metrics">
            {[
              ['CPU', selected.payload?.metrics?.cpu_percent],
              ['Memory', selected.payload?.metrics?.memory_percent],
              ['Disk', selected.payload?.metrics?.disk_percent],
            ].map(([name, value]) => (
              <div className="detail-metric" key={String(name)}>
                <span>{name}</span>
                <strong>{typeof value === 'number' ? `${value.toFixed(1)}%` : '--'}</strong>
              </div>
            ))}
          </div>

          <h3>AI-assisted diagnosis</h3>
          <div className="diagnosis-card">
            <span className="eyebrow">PROBABLE PRIMARY CAUSE</span>
            <h2>{selected.payload?.diagnosis?.primary_cause ?? 'Not available'}</h2>
            <p>
              Heuristic confidence score:{' '}
              {selected.payload?.diagnosis?.confidence_score?.toFixed(2) ?? '--'}
            </p>
            <h4>Probable causes</h4>
            {selected.payload?.diagnosis?.probable_causes?.length ? (
              <ul>
                {selected.payload.diagnosis.probable_causes.map((cause, index) => (
                  <li key={index}>{cause}</li>
                ))}
              </ul>
            ) : <p>No probable causes recorded.</p>}
          </div>

          <h3>Recommended recovery</h3>
          <div className="diagnosis-card">
            <p>
              {selected.payload?.diagnosis?.recovery_recommendation ??
                selected.payload?.recovery?.recommended_action ??
                'No recommendation available.'}
            </p>
            <span className="dry-run-label">
              Mode: {selected.payload?.recovery?.mode ?? 'Not available'}
            </span>
            <p className="safety-note">
              {selected.payload?.recovery?.safety_note ??
                'Review recommendations before taking action.'}
            </p>
          </div>

          <p className="limitation-note">
            {selected.payload?.diagnosis?.limitations}
          </p>
        </section>
      )}
    </div>
  )
}

export default Incidents
