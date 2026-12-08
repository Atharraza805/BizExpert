import { useState, useEffect } from 'react'
import Layout from '../components/Layout'
import api from '../api/axios'
import { useAuth } from '../context/AuthContext'
import ExpertProcess from '../components/ExpertProcess'
import RecommendationCard from '../components/RecommendationCard'
import RiskBadge from '../components/RiskBadge'
import { TrendingUp, Play, CheckCircle2, DollarSign, Target, MessageSquare } from 'lucide-react'

export default function SalesAssistant() {
  const { user } = useAuth()
  const [tab, setTab] = useState('analysis')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')

  const [formData, setFormData] = useState({
    current_sales: 510000,
    prev_sales: 560000,
    marketing_expenses: 65000,
    prev_marketing_expenses: 58000,
    total_customers: 420,
    converted_customers: 65,
    customer_complaints: 18,
    prev_complaints: 6,
    feedback_score: 3.8,
    prev_feedback_score: 4.6,
  })

  // Records Table State
  const [records, setRecords] = useState([])

  const fetchRecords = async () => {
    try {
      const orgId = user?.organization_id
      const res = await api.get(`/sales/?page=1&per_page=12${orgId ? `&org_id=${orgId}` : ''}`)
      setRecords(res.data.items || [])
    } catch (e) {
      console.error(e)
    }
  }

  useEffect(() => {
    if (tab === 'records') fetchRecords()
  }, [tab])

  const handleRunAnalysis = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    try {
      const payload = {
        module: 'sales',
        input_data: {
          ...formData,
          organization_id: user?.organization_id || 1,
        },
      }
      const res = await api.post('/analysis/run', payload)
      setResult(res.data)
    } catch (err) {
      setError(err.response?.data?.error || 'Analysis failed. Please check inputs.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <Layout title="Sales & Marketing Decision Assistant">
      <div style={{ display: 'flex', gap: 16, marginBottom: 24 }}>
        <button
          className="neu-btn"
          style={{
            padding: '10px 24px', fontWeight: 700, fontSize: 14,
            boxShadow: tab === 'analysis' ? 'inset 4px 4px 8px rgba(163,177,198,0.35), inset -4px -4px 8px rgba(255,255,255,0.85)' : undefined,
            color: tab === 'analysis' ? '#526DFF' : '#7B8497',
          }}
          onClick={() => setTab('analysis')}
        >
          Sales Performance & Campaign Evaluation
        </button>
        <button
          className="neu-btn"
          style={{
            padding: '10px 24px', fontWeight: 700, fontSize: 14,
            boxShadow: tab === 'records' ? 'inset 4px 4px 8px rgba(163,177,198,0.35), inset -4px -4px 8px rgba(255,255,255,0.85)' : undefined,
            color: tab === 'records' ? '#526DFF' : '#7B8497',
          }}
          onClick={() => setTab('records')}
        >
          Historical Sales Data
        </button>
      </div>

      {tab === 'analysis' ? (
        <div>
          <div className="neu-raised" style={{ padding: 28, marginBottom: 24 }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 10, marginBottom: 20 }}>
              <TrendingUp size={22} color="#526DFF" />
              <h2 style={{ margin: 0, fontSize: 18, fontWeight: 700, color: '#252B3B' }}>
                Sales Performance, Conversion & Customer Experience Form
              </h2>
            </div>

            {error && (
              <div style={{ background: 'rgba(229,107,117,0.1)', border: '1px solid rgba(229,107,117,0.3)', borderRadius: 10, padding: 12, marginBottom: 18, color: '#E56B75', fontSize: 13 }}>
                {error}
              </div>
            )}

            <form onSubmit={handleRunAnalysis}>
              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: 18, marginBottom: 24 }}>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>CURRENT MONTH SALES (₹)</label>
                  <input type="number" step="any" className="neu-input" value={formData.current_sales} onChange={e => setFormData({ ...formData, current_sales: parseFloat(e.target.value) || 0 })} required />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>PREVIOUS MONTH SALES (₹)</label>
                  <input type="number" step="any" className="neu-input" value={formData.prev_sales} onChange={e => setFormData({ ...formData, prev_sales: parseFloat(e.target.value) || 0 })} required />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>MARKETING EXPENSES (₹)</label>
                  <input type="number" step="any" className="neu-input" value={formData.marketing_expenses} onChange={e => setFormData({ ...formData, marketing_expenses: parseFloat(e.target.value) || 0 })} />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>PREV MARKETING EXPENSES (₹)</label>
                  <input type="number" step="any" className="neu-input" value={formData.prev_marketing_expenses} onChange={e => setFormData({ ...formData, prev_marketing_expenses: parseFloat(e.target.value) || 0 })} />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>TOTAL CUSTOMERS REACHED</label>
                  <input type="number" className="neu-input" value={formData.total_customers} onChange={e => setFormData({ ...formData, total_customers: parseInt(e.target.value) || 0 })} />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>CONVERTED CUSTOMERS</label>
                  <input type="number" className="neu-input" value={formData.converted_customers} onChange={e => setFormData({ ...formData, converted_customers: parseInt(e.target.value) || 0 })} />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>CUSTOMER COMPLAINTS</label>
                  <input type="number" className="neu-input" value={formData.customer_complaints} onChange={e => setFormData({ ...formData, customer_complaints: parseInt(e.target.value) || 0 })} />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>PREVIOUS COMPLAINTS</label>
                  <input type="number" className="neu-input" value={formData.prev_complaints} onChange={e => setFormData({ ...formData, prev_complaints: parseInt(e.target.value) || 0 })} />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>FEEDBACK SCORE (1.0 - 5.0)</label>
                  <input type="number" step="0.1" min="1" max="5" className="neu-input" value={formData.feedback_score} onChange={e => setFormData({ ...formData, feedback_score: parseFloat(e.target.value) || 0 })} />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>PREV FEEDBACK SCORE</label>
                  <input type="number" step="0.1" min="1" max="5" className="neu-input" value={formData.prev_feedback_score} onChange={e => setFormData({ ...formData, prev_feedback_score: parseFloat(e.target.value) || 0 })} />
                </div>
              </div>

              <div style={{ display: 'flex', gap: 14 }}>
                <button type="submit" className="neu-btn neu-btn-primary" style={{ padding: '12px 28px', fontSize: 14, fontWeight: 700, display: 'flex', alignItems: 'center', gap: 8 }} disabled={loading}>
                  <Play size={16} fill="white" />
                  {loading ? 'Evaluating Sales Rules...' : 'Run Sales & Marketing Analysis'}
                </button>
              </div>
            </form>
          </div>

          {result && (
            <div>
              <ExpertProcess active="rec" />

              {/* KPIs */}
              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: 20, marginBottom: 24 }}>
                <div className="neu-raised" style={{ padding: 20 }}>
                  <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', marginBottom: 6 }}>SALES GROWTH</div>
                  <div style={{ fontSize: 24, fontWeight: 800, color: result.calculated_data?.sales_growth >= 0 ? '#38A982' : '#E56B75' }}>
                    {result.calculated_data?.sales_growth?.toFixed(2)}%
                  </div>
                </div>
                <div className="neu-raised" style={{ padding: 20 }}>
                  <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', marginBottom: 6 }}>CONVERSION RATE</div>
                  <div style={{ fontSize: 24, fontWeight: 800, color: result.calculated_data?.conversion_rate >= 20 ? '#38A982' : '#E5A93D' }}>
                    {result.calculated_data?.conversion_rate?.toFixed(2)}%
                  </div>
                </div>
                <div className="neu-raised" style={{ padding: 20 }}>
                  <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', marginBottom: 6 }}>MARKETING EXPENSE RATIO</div>
                  <div style={{ fontSize: 24, fontWeight: 800, color: '#526DFF' }}>
                    {result.calculated_data?.marketing_expense_ratio?.toFixed(2)}%
                  </div>
                </div>
                <div className="neu-raised" style={{ padding: 20 }}>
                  <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', marginBottom: 6 }}>COMPLAINT DELTA</div>
                  <div style={{ fontSize: 24, fontWeight: 800, color: result.calculated_data?.complaint_growth <= 0 ? '#38A982' : '#E56B75' }}>
                    {result.calculated_data?.complaint_growth > 0 ? '+' : ''}{result.calculated_data?.complaint_growth?.toFixed(1)}%
                  </div>
                </div>
              </div>

              {/* Status */}
              <div className="neu-raised" style={{ padding: 20, marginBottom: 24, display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
                  <span style={{ fontSize: 14, fontWeight: 700, color: '#7B8497' }}>SALES & MARKETING ASSESSMENT:</span>
                  <span style={{ fontSize: 18, fontWeight: 800, color: '#252B3B' }}>{result.overall_status}</span>
                  <RiskBadge level={result.risk_level} />
                </div>
              </div>

              <h3 style={{ fontSize: 16, fontWeight: 800, color: '#252B3B', marginBottom: 16 }}>
                Evaluated Actionable Recommendations ({result.recommendations?.length || 0})
              </h3>
              {result.recommendations?.length === 0 ? (
                <div className="neu-raised" style={{ padding: 24, textAlign: 'center', color: '#38A982' }}>
                  <CheckCircle2 size={36} style={{ margin: '0 auto 10px' }} />
                  <div style={{ fontSize: 16, fontWeight: 700 }}>Optimal Sales Performance</div>
                  <div style={{ fontSize: 13, color: '#7B8497', marginTop: 4 }}>
                    Conversion metrics and campaign ROI remain within desired managerial tolerances.
                  </div>
                </div>
              ) : (
                result.recommendations?.map((rec, idx) => (
                  <RecommendationCard key={idx} rec={rec} />
                ))
              )}
            </div>
          )}
        </div>
      ) : (
        <div className="neu-raised" style={{ padding: 24 }}>
          <h3 style={{ margin: '0 0 16px', fontSize: 16, fontWeight: 700, color: '#252B3B' }}>Historical Sales Periods</h3>
          <table className="neu-table">
            <thead>
              <tr>
                <th>Period</th>
                <th>Current Sales</th>
                <th>Marketing</th>
                <th>Customers</th>
                <th>Converted</th>
                <th>Complaints</th>
                <th>Feedback</th>
              </tr>
            </thead>
            <tbody>
              {records.map(r => (
                <tr key={r.id}>
                  <td style={{ fontWeight: 700, color: '#526DFF' }}>{r.period_year}-{r.period_month.toString().padStart(2, '0')}</td>
                  <td>₹{r.current_sales?.toLocaleString()}</td>
                  <td>₹{r.marketing_expenses?.toLocaleString()}</td>
                  <td>{r.total_customers}</td>
                  <td style={{ fontWeight: 600 }}>{r.converted_customers}</td>
                  <td>{r.customer_complaints}</td>
                  <td>★ {r.feedback_score?.toFixed(1)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </Layout>
  )
}

