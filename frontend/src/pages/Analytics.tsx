
import { Activity, Cpu, MemoryStick, HardDrive, TrendingUp } from 'lucide-react'

type AnalyticsProps = {
  metrics?: {
    cpu_percent?: number
    memory_percent?: number
    disk_percent?: number
  }
}

function Analytics({ metrics = {} }: AnalyticsProps) {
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
          <p>Monitor resource utilisation and system performance.</p>
        </div>
      </header>

      <section className="metric-grid">
        {cards.map((card) => {
          const Icon = card.icon
          return (
            <article className="metric-card" key={card.name}>
              <div className="metric-heading">
                <span>{card.name}</span>
                <div className="metric-icon"><Icon size={19} /></div>
              </div>
              <div className="metric-value">
                {typeof card.value === 'number' ? card.value.toFixed(1) : '--'}
                <span>%</span>
              </div>
              <div className="metric-track">
                <div
                  className="metric-fill"
                  style={{ width: `${Math.min(100, Math.max(0, card.value ?? 0))}%` }}
                />
              </div>
            </article>
          )
        })}
      </section>

      <section className="panel">
        <div className="panel-heading">
          <div>
            <h3><TrendingUp size={18} /> System Performance</h3>
            <p>Current resource utilisation overview.</p>
          </div>
          <Activity size={22} />
        </div>
        <p>Live metrics are displayed above using the monitoring API.</p>
      </section>
    </div>
  )
}

export default Analytics
