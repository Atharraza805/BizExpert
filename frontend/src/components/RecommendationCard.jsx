import RiskBadge from './RiskBadge'
import { AlertCircle, CheckCircle, Info, Zap } from 'lucide-react'

const priorityIcons = {
  low: Info,
  medium: AlertCircle,
  high: AlertCircle,
  critical: Zap,
}

export default function RecommendationCard({ rec }) {
  const Icon = priorityIcons[rec.priority] || Info
  const colors = {
    low: '#38A982', medium: '#E5A93D', high: '#E56B75', critical: '#C0392B'
  }
  const color = colors[rec.risk_level] || colors.medium

  return (
    <div className="result-card" style={{ borderLeft: `5px solid ${color}` }}>
      <div style={{ display: 'flex', alignItems: 'flex-start', gap: 14, marginBottom: 14 }}>
        <div style={{
          width: 40, height: 40, borderRadius: '50%',
          background: `${color}20`,
          display: 'flex', alignItems: 'center', justifyContent: 'center',
          flexShrink: 0,
        }}>
          <Icon size={20} color={color} />
        </div>
        <div style={{ flex: 1 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10, flexWrap: 'wrap', marginBottom: 4 }}>
            <span style={{ fontSize: 14, fontWeight: 800, color: '#526DFF' }}>[{rec.rule_id}]</span>
            <span style={{ fontSize: 15, fontWeight: 700, color: '#252B3B' }}>{rec.rule_name}</span>
            <RiskBadge level={rec.risk_level} />
            <span className={`badge badge-${rec.priority}`} style={{ fontSize: 11 }}>
              {rec.priority?.toUpperCase()} PRIORITY
            </span>
          </div>
        </div>
      </div>

      <div style={{ marginBottom: 12 }}>
        <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', letterSpacing: '0.5px', marginBottom: 4 }}>IDENTIFIED PROBLEM</div>
        <div style={{ fontSize: 14, color: '#252B3B', fontWeight: 500 }}>{rec.problem}</div>
      </div>

      <div style={{ marginBottom: 12 }}>
        <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', letterSpacing: '0.5px', marginBottom: 4 }}>RECOMMENDED ACTION</div>
        <div style={{ fontSize: 14, color: '#252B3B', fontWeight: 500, lineHeight: 1.5 }}>{rec.action}</div>
      </div>

      <details style={{ marginTop: 8 }}>
        <summary style={{ fontSize: 12, fontWeight: 700, color: '#526DFF', cursor: 'pointer', marginBottom: 6, outline: 'none' }}>
          View Explanation & Evaluation Details
        </summary>
        <div style={{
          background: '#E8ECF2',
          boxShadow: 'inset 3px 3px 6px rgba(163,177,198,0.35), inset -3px -3px 6px rgba(255,255,255,0.85)',
          borderRadius: 10, padding: 14,
          fontSize: 13, color: '#252B3B',
          lineHeight: 1.6,
          whiteSpace: 'pre-wrap',
        }}>
          {rec.explanation}
        </div>
      </details>

      {rec.input_values && Object.keys(rec.input_values).length > 0 && (
        <div style={{ marginTop: 14, display: 'flex', flexWrap: 'wrap', gap: 8 }}>
          {Object.entries(rec.input_values).map(([k, v]) => (
            <span key={k} style={{
              background: 'rgba(82,109,255,0.08)',
              borderRadius: 8, padding: '4px 10px',
              fontSize: 11, color: '#526DFF', fontWeight: 600,
            }}>
              {k.replace(/_/g, ' ')}: <strong>{typeof v === 'number' ? v.toFixed(2) : v}</strong>
            </span>
          ))}
        </div>
      )}
    </div>
  )
}

