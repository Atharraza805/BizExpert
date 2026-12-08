export default function ExpertProcess({ active }) {
  const steps = [
    { label: 'USER INPUT', key: 'input' },
    { label: 'KNOWLEDGE BASE', key: 'kb' },
    { label: 'INFERENCE ENGINE', key: 'engine' },
    { label: 'MATCHED RULE', key: 'rule' },
    { label: 'RECOMMENDATION', key: 'rec' },
  ]

  return (
    <div style={{
      display: 'flex', alignItems: 'center', gap: 10,
      flexWrap: 'wrap', justifyContent: 'center',
      padding: '16px 0',
      marginBottom: '20px',
    }}>
      {steps.map((step, i) => {
        const isCurrent = active === step.key
        return (
          <div key={step.key} style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            <div style={{
              padding: '10px 18px',
              borderRadius: 12,
              fontSize: 12,
              fontWeight: 700,
              letterSpacing: '0.5px',
              background: isCurrent ? '#526DFF' : '#E8ECF2',
              color: isCurrent ? '#FFFFFF' : '#7B8497',
              boxShadow: isCurrent
                ? '-4px -4px 10px rgba(107,131,255,0.4), 4px 4px 10px rgba(50,65,180,0.4)'
                : '-4px -4px 10px rgba(255,255,255,0.85), 4px 4px 10px rgba(163,177,198,0.45)',
              transition: 'all 0.3s ease',
            }}>
              {step.label}
            </div>
            {i < steps.length - 1 && (
              <span style={{ color: '#526DFF', fontWeight: 800, fontSize: 18 }}>→</span>
            )}
          </div>
        )
      })}
    </div>
  )
}

