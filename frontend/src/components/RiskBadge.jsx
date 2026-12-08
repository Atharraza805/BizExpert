const configs = {
  low:      { label: 'LOW',      class: 'badge-low' },
  medium:   { label: 'MEDIUM',   class: 'badge-medium' },
  high:     { label: 'HIGH',     class: 'badge-high' },
  critical: { label: 'CRITICAL', class: 'badge-critical' },
}

export default function RiskBadge({ level }) {
  const cfg = configs[level] || configs['low']
  return <span className={`badge ${cfg.class}`}>{cfg.label}</span>
}

