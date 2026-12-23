
import { useState } from 'react'
import axios from 'axios'
import {
  Activity,
  BrainCircuit,
  Bot,
  CheckCircle2,
  Clock,
  RefreshCw,
  Search,
  ShieldCheck,
  TrendingUp,
  AlertCircle,
} from 'lucide-react'
import type { LucideIcon } from 'lucide-react'
import { zentrixAPI } from '../services/api'
import './AIAgents.css'

type Data = Record<string, unknown>

function asData(value: unknown): Data {
  if (value !== null && typeof value === 'object' && !Array.isArray(value)) {
    return value as Data
  }

  return {}
}

function displayValue(value: unknown, fallback = '--'): string {
  if (typeof value === 'string' || typeof value === 'number') {
    return String(value)
  }

  return fallback
}

interface Agent {
  name: string
  description: string
  icon: LucideIcon
  key: string
}

const agents: Agent[] = [
  {
    name: 'Monitoring Agent',
    description: 'Collects and organises system telemetry.',
    icon: Activity,
    key: 'monitoring',
  },
  {
    name: 'Anomaly Detection Agent',
    description: 'Identifies unusual system behaviour.',
    icon: BrainCircuit,
    key: 'detection',
  },
  {
    name: 'Prediction Agent',
    description: 'Estimates short-term metric trends.',
    icon: TrendingUp,
    key: 'prediction',
  },
  {
    name: 'Root Cause Analysis Agent',
    description: 'Investigates probable causes using available evidence.',
    icon: Search,
    key: 'diagnosis',
  },
  {
    name: 'Recovery Planning Agent',
    description: 'Creates an approval-gated recovery plan.',
    icon: ShieldCheck,
    key: 'recovery',
  },
]

function formatPercent(value: unknown): string {
  const number = Number(value)

  if (value === undefined || value === null || !Number.isFinite(number)) {
    return '--'
  }

  return `${number.toFixed(1)}%`
}

function AIAgents() {
  const [result, setResult] = useState<Data | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const runAgents = async () => {
    if (loading) return

    try {
      setLoading(true)
      setError('')

      const response = await zentrixAPI.multiAgentAnalyze()

      setResult(response.data)
    } catch (err: unknown) {
      console.error('Multi-agent analysis failed:', err)

      if (axios.isAxiosError(err)) {
        const detail = err.response?.data?.detail

        setError(
          typeof detail === 'string'
            ? detail
            : err.message || 'Multi-agent analysis failed.',
        )
      } else if (err instanceof Error) {
        setError(err.message)
      } else {
        setError('Unable to execute multi-agent analysis.')
      }
    } finally {
      setLoading(false)
    }
  }

 const analysis = asData(result?.multi_agent_analysis)
const agentReports = asData(analysis.agents)

const completedCount = agents.filter(
  (agent) => asData(agentReports[agent.key]).status === 'completed',
).length

const predictionReport = asData(agentReports.prediction)
const forecast = asData(predictionReport.forecasts)

const diagnosisReport = asData(agentReports.diagnosis)
const diagnosis = asData(
  diagnosisReport.diagnosis ||
  diagnosisReport.result ||
  diagnosisReport,
)

const recoveryReport = asData(agentReports.recovery)
const recovery = asData(
  recoveryReport.recovery ||
  recoveryReport.recovery_plan ||
  recoveryReport.result ||
  recoveryReport,
)

const metrics = asData(result?.metrics)

const hasResult = analysis.status === 'completed'
  return (
    <div className="ai-agents-page">

      {/* Page Header */}
      <div className="page-heading">
        <div>
          <span className="section-eyebrow">
            INTELLIGENCE WORKSPACE / MULTI-AGENT SYSTEM
          </span>

          <h1>AI Agent Orchestration</h1>

          <p>
            Five specialised agents working through a shared analysis context.
          </p>
        </div>

        <button
          className="run-analysis-btn"
          onClick={runAgents}
          disabled={loading}
        >
          {loading ? (
            <>
              <RefreshCw className="spin" size={17} />
              Running Analysis...
            </>
          ) : (
            <>
              <Bot size={18} />
              Run Multi-Agent Analysis
            </>
          )}
        </button>
      </div>

      {/* Error Message */}
      {error && (
        <div className="agent-error">
          <AlertCircle size={18} />
          <span>{error}</span>
        </div>
      )}

      {/* Summary Cards */}
      <div className="agent-summary-grid">

        <div className="agent-summary-card">
          <span>Specialist Agents</span>
          <strong>05</strong>
          <small>Coordinated components</small>
        </div>

        <div className="agent-summary-card">
          <span>Execution Status</span>

          <strong>
            {loading
              ? 'Running'
              : hasResult
                ? 'Completed'
                : 'Waiting'}
          </strong>

          <small>
            {hasResult
              ? `${completedCount} of 5 agents completed`
              : 'Awaiting execution'}
          </small>
        </div>

        <div className="agent-summary-card">
          <span>Incident Reference</span>
          <strong>{displayValue(result?.incident_id)}</strong>
          <small>Generated analysis record</small>
        </div>

      </div>

      {/* Agent Pipeline */}
      <section className="agent-section">

        <div className="agent-section-heading">
          <div>
            <h2>Agent Execution Pipeline</h2>
            <p>
              Specialised roles and their latest execution status.
            </p>
          </div>

          <span className="agent-count">5 AGENTS</span>
        </div>

        <div className="agent-pipeline">

          {agents.map((agent, index) => {
            const Icon = agent.icon
            const report = asData(agentReports[agent.key])
            const completed = report?.status === 'completed'

            return (
              <div className="agent-card" key={agent.key}>

                <div className="agent-card-top">
                  <div className="agent-icon">
                    <Icon size={21} />
                  </div>

                  <span
                    className={`agent-status ${
                      completed ? 'completed' : 'waiting'
                    }`}
                  >
                    {completed ? (
                      <CheckCircle2 size={13} />
                    ) : (
                      <Clock size={13} />
                    )}

                    {completed ? 'Completed' : 'Not run'}
                  </span>
                </div>

                <span className="agent-number">
                  AGENT {String(index + 1).padStart(2, '0')}
                </span>

                <h3>{agent.name}</h3>
                <p>{agent.description}</p>

              </div>
            )
          })}

        </div>
      </section>

      {/* Telemetry Forecasts */}
      <section className="agent-section">

        <div className="agent-section-heading">
          <div>
            <h2>Telemetry Forecasts</h2>
            <p>
              Short-horizon linear trend estimates from recent samples.
            </p>
          </div>
        </div>

        <div className="forecast-grid">

          {[
            {
              name: 'CPU',
              key: 'cpu_percent',
              current: metrics.cpu_percent,
            },
            {
              name: 'MEMORY',
              key: 'memory_percent',
              current: metrics.memory_percent,
            },
            {
              name: 'DISK',
              key: 'disk_percent',
              current: metrics.disk_percent,
            },
          ].map((item) => {

            const forecastItem = asData(forecast[item.key])

const predicted = forecastItem.predicted_value

const current =
  forecastItem.current_value ?? item.current

            return (
              <div className="forecast-card" key={item.key}>

                <span>{item.name} FORECAST</span>

                <strong>{formatPercent(predicted)}</strong>

                <small>
                  Current: {formatPercent(current)}
                </small>

                <p>
                  {hasResult
                    ? 'Estimated from recent telemetry'
                    : 'Awaiting analysis'}
                </p>

              </div>
            )
          })}

        </div>

        <p className="forecast-note">
          Forecasts are sample-based estimates, not guaranteed failure
          predictions or trained ML outputs.
        </p>

      </section>

      {/* Root Cause Analysis */}
      <section className="agent-section">

        <div className="agent-section-heading">
          <div>
            <h2>Root Cause Analysis</h2>
            <p>
              Diagnosis generated from system evidence.
            </p>
          </div>
        </div>

        {hasResult ? (
          <div className="agent-result-card">

          <h3>
  {displayValue(diagnosis.primary_cause, 'Diagnosis completed')}
</h3>

            <p>
              Confidence score:{' '}
              {displayValue(diagnosis.confidence_score)}
            </p>

            <details>
              <summary>View diagnosis report</summary>

              <pre>
                {JSON.stringify(diagnosisReport, null, 2)}
              </pre>
            </details>

          </div>
        ) : (
          <div className="agent-empty">
            Run an analysis to view diagnosis.
          </div>
        )}

      </section>

      {/* Recovery Plan */}
      <section className="agent-section">

        <div className="agent-section-heading">
          <div>
            <h2>Recovery Plan</h2>
            <p>
              Operator-controlled recovery recommendation.
            </p>
          </div>
        </div>

        {hasResult ? (
          <div className="agent-result-card">

          <h3>{displayValue(recovery.mode, 'DRY_RUN')}</h3>

            <p>
              Execution:{' '}
              {recovery.executed ? 'Executed' : 'Not executed'}
            </p>

            <p>
              Operator approval required:{' '}
              {recovery.approval_required ? 'Yes' : 'No'}
            </p>

            <details>
              <summary>View recovery report</summary>

              <pre>
                {JSON.stringify(recoveryReport, null, 2)}
              </pre>
            </details>

          </div>
        ) : (
          <div className="agent-empty">
            Run an analysis to view recovery planning.
          </div>
        )}

      </section>

    </div>
  )
}

export default AIAgents
