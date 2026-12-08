import { useState } from 'react'
import Layout from '../components/Layout'
import api from '../api/axios'
import { useAuth } from '../context/AuthContext'
import ExpertProcess from '../components/ExpertProcess'
import RecommendationCard from '../components/RecommendationCard'
import RiskBadge from '../components/RiskBadge'
import { AlertTriangle, Plus, Trash2, Play, CheckCircle2 } from 'lucide-react'
import { PieChart, Pie, Cell, ResponsiveContainer, Tooltip, Legend } from 'recharts'

const RISK_CATEGORIES = [
  'Financial Risk',
  'Operational Risk',
  'Inventory Risk',
  'Employee Risk',
  'Sales Risk',
  'Customer Risk',
  'Information Security Risk',
]

const COLORS = { low: '#38A982', medium: '#E5A93D', high: '#E56B75', critical: '#C0392B' }

export default function RiskAnalysis() {
  const { user } = useAuth()
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')

  const [risks, setRisks] = useState([
    {
      risk_category: 'Financial Risk',
      risk_name: 'Cash Flow Shortage due to delayed vendor receivables',
      probability: 4,
      impact: 5,
      mitigation: 'Negotiate shorter invoice turnaround terms and set up revolving credit line.',
    },
    {
      risk_category: 'Operational Risk',
      risk_name: 'Key Supplier Disruption for core office products',
      probability: 3,
      impact: 4,
      mitigation: 'Identify and onboard secondary regional backup supplier.',
    },
    {
      risk_category: 'Information Security Risk',
      risk_name: 'Unpatched endpoints and lack of multi-factor enforcement',
      probability: 3,
      impact: 5,
      mitigation: 'Implement automated patch schedule and mandate MFA across all personnel.',
    },
    {
      risk_category: 'Employee Risk',
      risk_name: 'High staff turnover in critical warehouse roles',
      probability: 2,
      impact: 3,
      mitigation: 'Conduct retention interview reviews and adjust overtime compensation.',
    },
  ])

  const handleAddRisk = () => {
    setRisks([
      ...risks,
      {
        risk_category: 'Operational Risk',
        risk_name: '',
        probability: 3,
        impact: 3,
        mitigation: '',
      },
    ])
  }

  const handleRemoveRisk = (index) => {
    setRisks(risks.filter((_, i) => i !== index))
  }

  const handleRiskChange = (index, field, value) => {
    const updated = [...risks]
    updated[index][field] = value
    setRisks(updated)
  }

  const handleRunAnalysis = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    try {
      const payload = {
        module: 'risk',
        input_data: {
          risks,
          organization_id: user?.organization_id || 1,
        },
      }
      const res = await api.post('/analysis/run', payload)
      setResult(res.data)
    } catch (err) {
      setError(err.response?.data?.error || 'Risk evaluation failed.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <Layout title="Business Risk Analysis Assistant">
      <div className="neu-raised" style={{ padding: 28, marginBottom: 24 }}>
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: 20 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            <AlertTriangle size={22} color="#E56B75" />
            <h2 style={{ margin: 0, fontSize: 18, fontWeight: 700, color: '#252B3B' }}>
              Multi-Module Organizational Risk Matrix Evaluator
            </h2>
          </div>
          <button
            type="button"
            className="neu-btn"
            style={{ padding: '8px 16px', fontSize: 13, fontWeight: 700, color: '#526DFF', display: 'flex', alignItems: 'center', gap: 6 }}
            onClick={handleAddRisk}
          >
            <Plus size={16} /> Add Risk Item
          </button>
        </div>

        {error && (
          <div style={{ background: 'rgba(229,107,117,0.1)', border: '1px solid rgba(229,107,117,0.3)', borderRadius: 10, padding: 12, marginBottom: 18, color: '#E56B75', fontSize: 13 }}>
            {error}
          </div>
        )}

        <form onSubmit={handleRunAnalysis}>
          {risks.map((risk, index) => (
            <div
              key={index}
              style={{
                background: '#E8ECF2',
                boxShadow: 'inset 2px 2px 6px rgba(163,177,198,0.3), inset -2px -2px 6px rgba(255,255,255,0.85)',
                borderRadius: 14,
                padding: 18,
                marginBottom: 16,
              }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 }}>
                <span style={{ fontSize: 13, fontWeight: 800, color: '#526DFF' }}>Risk Factor #{index + 1}</span>
                {risks.length > 1 && (
                  <button
                    type="button"
                    onClick={() => handleRemoveRisk(index)}
                    style={{ background: 'none', border: 'none', cursor: 'pointer', color: '#E56B75' }}
                  >
                    <Trash2 size={16} />
                  </button>
                )}
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: 14, marginBottom: 12 }}>
                <div>
                  <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>CATEGORY</label>
                  <select
                    className="neu-input"
                    value={risk.risk_category}
                    onChange={e => handleRiskChange(index, 'risk_category', e.target.value)}
                  >
                    {RISK_CATEGORIES.map(c => <option key={c} value={c}>{c}</option>)}
                  </select>
                </div>
                <div style={{ gridColumn: 'span 2' }}>
                  <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>RISK DESCRIPTION</label>
                  <input
                    type="text"
                    className="neu-input"
                    value={risk.risk_name}
                    placeholder="e.g. Failure in primary database node"
                    onChange={e => handleRiskChange(index, 'risk_name', e.target.value)}
                    required
                  />
                </div>
                <div>
                  <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>PROBABILITY (1-5)</label>
                  <input
                    type="number"
                    min="1"
                    max="5"
                    className="neu-input"
                    value={risk.probability}
                    onChange={e => handleRiskChange(index, 'probability', parseInt(e.target.value) || 1)}
                    required
                  />
                </div>
                <div>
                  <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>IMPACT (1-5)</label>
                  <input
                    type="number"
                    min="1"
                    max="5"
                    className="neu-input"
                    value={risk.impact}
                    onChange={e => handleRiskChange(index, 'impact', parseInt(e.target.value) || 1)}
                    required
                  />
                </div>
              </div>

              <div>
                <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>RECOMMENDED MITIGATION</label>
                <input
                  type="text"
                  className="neu-input"
                  value={risk.mitigation}
                  placeholder="Proactive management steps"
                  onChange={e => handleRiskChange(index, 'mitigation', e.target.value)}
                />
              </div>
            </div>
          ))}

          <button
            type="submit"
            className="neu-btn neu-btn-primary"
            style={{ padding: '12px 28px', fontSize: 14, fontWeight: 700, display: 'flex', alignItems: 'center', gap: 8 }}
            disabled={loading}
          >
            <Play size={16} fill="white" />
            {loading ? 'Evaluating Risks...' : 'Run Risk Analysis Engine'}
          </button>
        </form>
      </div>

      {result && (
        <div>
          <ExpertProcess active="rec" />

          {/* Assessed Risks Register */}
          <div className="neu-raised" style={{ padding: 24, marginBottom: 24 }}>
            <h3 style={{ margin: '0 0 16px', fontSize: 16, fontWeight: 800, color: '#252B3B' }}>
              Evaluated Risk Register (Probability × Impact Matrix)
            </h3>

            <table className="neu-table">
              <thead>
                <tr>
                  <th>Category</th>
                  <th>Identified Risk</th>
                  <th>Probability</th>
                  <th>Impact</th>
                  <th>Score</th>
                  <th>Classification</th>
                  <th>Mitigation Plan</th>
                </tr>
              </thead>
              <tbody>
                {result.assessed_risks?.map((r, idx) => (
                  <tr key={idx}>
                    <td style={{ fontWeight: 600, color: '#526DFF' }}>{r.risk_category}</td>
                    <td style={{ fontWeight: 500, color: '#252B3B' }}>{r.risk_name}</td>
                    <td>{r.probability}</td>
                    <td>{r.impact}</td>
                    <td style={{ fontWeight: 800 }}>{r.risk_score}</td>
                    <td>
                      <RiskBadge level={r.classification} />
                    </td>
                    <td style={{ fontSize: 13, color: '#7B8497' }}>{r.mitigation}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          {/* Expert System Level Recommendations */}
          <h3 style={{ fontSize: 16, fontWeight: 800, color: '#252B3B', marginBottom: 16 }}>
            Organizational Risk Rules Fired ({result.recommendations?.length || 0})
          </h3>
          {result.recommendations?.length === 0 ? (
            <div className="neu-raised" style={{ padding: 24, textAlign: 'center', color: '#38A982' }}>
              <CheckCircle2 size={36} style={{ margin: '0 auto 10px' }} />
              <div style={{ fontSize: 16, fontWeight: 700 }}>Risks Controlled</div>
              <div style={{ fontSize: 13, color: '#7B8497', marginTop: 4 }}>
                No organizational critical thresholds exceeded. Maintain periodic review.
              </div>
            </div>
          ) : (
            result.recommendations?.map((rec, idx) => (
              <RecommendationCard key={idx} rec={rec} />
            ))
          )}
        </div>
      )}
    </Layout>
  )
}

