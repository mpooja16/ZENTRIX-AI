
import { useEffect, useState } from 'react'
import { isAxiosError } from 'axios'
import {
  ShieldCheck,
  RefreshCw,
  CheckCircle2,
  AlertTriangle,
  Play,
  Activity,
} from 'lucide-react'
import { zentrixAPI } from '../services/api'

type RecoveryPlan = {
  mode?: string
  severity?: string
  primary_cause?: string
  recommended_action?: string
  approval_required?: boolean
  action_plan?: {
    resource: string
    recommended_action: string
    reason: string
    priority: string
    operator_approval_required: boolean
    executed: boolean
  }[]
  safety_note?: string
}

function Recovery() {
  const [plan, setPlan] = useState<RecoveryPlan | null>(null)
  const [loading, setLoading] = useState(false)
  const [executing, setExecuting] = useState(false)
  const [result, setResult] = useState('')
  const [verified, setVerified] = useState(false)
  const [error, setError] = useState('')

  // Load the latest saved recovery plan without creating a new incident.
  const loadPlan = async () => {
    setLoading(true)
    setError('')

    try {
      const response = await zentrixAPI.incidents(1)
      const latestIncident = response.data.items?.[0]

      if (!latestIncident) {
        setPlan(null)
        setError('No saved recovery plan found. Run a system analysis first.')
        return
      }

      const detail = await zentrixAPI.incidentDetail(latestIncident.id)
      setPlan(detail.data.payload?.recovery ?? null)
    } catch {
      setError('Could not load the latest saved recovery plan. Check backend.')
    } finally {
      setLoading(false)
    }
  }

      useEffect(() => {
  const initialLoad = window.setTimeout(() => {
    void loadPlan()
  }, 0)

  return () => window.clearTimeout(initialLoad)
}, [])

  // Restart only the dedicated ZENTRIX test service after operator approval.
  const executeRecovery = async () => {
    const approved = window.confirm(
      'Do you approve restarting the dedicated ZENTRIX test service?'
    )

    if (!approved) return

    setExecuting(true)
    setResult('')
    setVerified(false)
    setError('')

        try {
      const response = await zentrixAPI.executeTestServiceRecovery()

      setResult(response.data.message)
      setVerified(true)
    } catch (err: unknown) {
      const fallback = 'Recovery execution failed. Check the backend.'

      if (isAxiosError<{ detail?: string | { message?: string } }>(err)) {
        const detail = err.response?.data?.detail

        setError(
          typeof detail === 'string'
            ? detail
            : detail?.message ?? fallback
        )
      } else {
        setError(fallback)
      }
    } finally {
      setExecuting(false)
    }
  }
  return (
    <div className="page-container">
      <header className="topbar">
        <div>
          <div className="eyebrow">SYSTEM WORKSPACE / RECOVERY</div>
          <h1>Automated Recovery</h1>
          <p>AI recommendations with human-approved recovery execution.</p>
        </div>
      </header>

      {/* Recovery intelligence */}
      <section className="panel">
        <div className="panel-heading">
          <h3>
            <ShieldCheck size={20} /> Recovery Intelligence
          </h3>

          <button
            className="action-button"
            onClick={() => void loadPlan()}
            disabled={loading}
          >
            <RefreshCw size={16} />
            {loading ? 'Loading...' : 'Refresh Recovery Plan'}
          </button>
        </div>

        {error && (
          <p>
            <AlertTriangle size={18} /> {error}
          </p>
        )}

        {plan && (
          <>
            <div className="metric-grid">
              <article className="metric-card">
                <span>Severity</span>
                <div className="metric-value">
                  {plan.severity ?? '--'}
                </div>
              </article>

              <article className="metric-card">
                <span>Primary Cause</span>
                <div className="metric-value">
                  {plan.primary_cause ?? '--'}
                </div>
              </article>

              <article className="metric-card">
                <span>Execution Mode</span>
                <div className="metric-value">
                  {plan.mode ?? 'DRY_RUN'}
                </div>
              </article>
            </div>

            <h3>Recommended Action</h3>
            <p>
              {plan.recommended_action ?? 'No recommendation available.'}
            </p>

            <h3>AI Recovery Action Plan</h3>

            {plan.action_plan?.length ? (
              plan.action_plan.map((action, index) => (
                <article
                  className="metric-card"
                  key={`${action.resource}-${index}`}
                >
                  <div className="metric-heading">
                    <strong>{action.resource}</strong>
                    <span>{action.priority}</span>
                  </div>

                  <p>{action.recommended_action}</p>
                  <small>Reason: {action.reason}</small>
                  <small>
                    Approval required:{' '}
                    {action.operator_approval_required ? 'Yes' : 'No'}
                  </small>
                  <small>
                    Executed: {action.executed ? 'Yes' : 'No'}
                  </small>
                </article>
              ))
            ) : (
              <p>No recovery actions recommended by the AI.</p>
            )}

            <p>{plan.safety_note}</p>
          </>
        )}

        {!plan && !loading && !error && (
          <div className="empty-state">
            <Activity size={28} />
            <strong>No recovery plan loaded</strong>
            <span>Refresh to retrieve the latest saved plan.</span>
          </div>
        )}
      </section>

      {/* Controlled test-service recovery */}
      <section className="panel">
        <div className="panel-heading">
          <h3>
            <ShieldCheck size={20} /> Test Service Recovery
          </h3>
        </div>

        <p>
          This operation restarts only the dedicated ZENTRIX test service
          running on localhost port 8010.
        </p>

        <button
          className="action-button"
          onClick={() => void executeRecovery()}
          disabled={executing}
        >
          <Play size={16} />
          {executing ? 'Restarting...' : 'Approve & Restart Test Service'}
        </button>

        {result && (
          <p>
            <CheckCircle2 size={18} /> {result}
          </p>
        )}

        {verified && (
          <p>
            <CheckCircle2 size={18} />
            Recovery verification: Test service is healthy.
          </p>
        )}

        {error && (
          <p>
            <AlertTriangle size={18} /> {error}
          </p>
        )}
      </section>
    </div>
  )
}

export default Recovery
