import { useState, useEffect } from 'react'
import Layout from '../components/Layout'
import api from '../api/axios'
import { useAuth } from '../context/AuthContext'
import ExpertProcess from '../components/ExpertProcess'
import RecommendationCard from '../components/RecommendationCard'
import RiskBadge from '../components/RiskBadge'
import { DollarSign, Play, RefreshCw, CheckCircle2, TrendingUp, TrendingDown } from 'lucide-react'

export default function FinancialAssistant() {
  const { user } = useAuth()
  const [tab, setTab] = useState('analysis')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')

  const [formData, setFormData] = useState({
    monthly_revenue: 950000,
    monthly_expenses: 870000,
    operating_costs: 140000,
    outstanding_payments: 210000,
    prev_revenue: 900000,
    prev_expenses: 820000,
    period_month: 6,
    period_year: 2026,
  })

  // What-If State
  const [isWhatIf, setIsWhatIf] = useState(false)
  const [whatIfData, setWhatIfData] = useState({ ...formData })
  const [whatIfResult, setWhatIfResult] = useState(null)
  const [whatIfLoading, setWhatIfLoading] = useState(false)

  // Records Table State
  const [records, setRecords] = useState([])

  const fetchRecords = async () => {
    try {
      const orgId = user?.organization_id
      const res = await api.get(`/financial/?page=1&per_page=12${orgId ? `&org_id=${orgId}` : ''}`)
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
        module: 'financial',
        input_data: {
          ...formData,
          organization_id: user?.organization_id || 1,
        },
      }
      const res = await api.post('/analysis/run', payload)
      setResult(res.data)
      setWhatIfData({ ...formData })
      setWhatIfResult(null)
    } catch (err) {
      setError(err.response?.data?.error || 'Analysis failed. Please check inputs.')
    } finally {
      setLoading(false)
    }
  }

  const handleRunWhatIf = async () => {
    setWhatIfLoading(true)
    try {
      const payload = {
        module: 'financial',
        is_whatif: true,
        whatif_original_id: result?.analysis_id,
        input_data: {
          ...whatIfData,
          organization_id: user?.organization_id || 1,
        },
      }
      const res = await api.post('/analysis/run', payload)
      setWhatIfResult(res.data)
    } catch (err) {
      console.error(err)
    } finally {
      setWhatIfLoading(false)
    }
  }

  return (
    <Layout title="Financial Decision Assistant">
      {/* Tabs */}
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
          Financial Health Evaluation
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
          Historical Financial Periods
        </button>
      </div>

      {tab === 'analysis' ? (
        <div>
          <div className="neu-raised" style={{ padding: 28, marginBottom: 24 }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 10, marginBottom: 20 }}>
              <DollarSign size={22} color="#526DFF" />
              <h2 style={{ margin: 0, fontSize: 18, fontWeight: 700, color: '#252B3B' }}>
                Financial Health & Risk Indicator Form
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
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>MONTHLY REVENUE (₹)</label>
                  <input type="number" step="any" className="neu-input" value={formData.monthly_revenue} onChange={e => setFormData({ ...formData, monthly_revenue: parseFloat(e.target.value) || 0 })} required />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>MONTHLY EXPENSES (₹)</label>
                  <input type="number" step="any" className="neu-input" value={formData.monthly_expenses} onChange={e => setFormData({ ...formData, monthly_expenses: parseFloat(e.target.value) || 0 })} required />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>OPERATING COSTS (₹)</label>
                  <input type="number" step="any" className="neu-input" value={formData.operating_costs} onChange={e => setFormData({ ...formData, operating_costs: parseFloat(e.target.value) || 0 })} />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>OUTSTANDING PAYMENTS (₹)</label>
                  <input type="number" step="any" className="neu-input" value={formData.outstanding_payments} onChange={e => setFormData({ ...formData, outstanding_payments: parseFloat(e.target.value) || 0 })} />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>PREVIOUS MONTH REVENUE (₹)</label>
                  <input type="number" step="any" className="neu-input" value={formData.prev_revenue} onChange={e => setFormData({ ...formData, prev_revenue: parseFloat(e.target.value) || 0 })} />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>PREVIOUS MONTH EXPENSES (₹)</label>
                  <input type="number" step="any" className="neu-input" value={formData.prev_expenses} onChange={e => setFormData({ ...formData, prev_expenses: parseFloat(e.target.value) || 0 })} />
                </div>
              </div>

              <div style={{ display: 'flex', gap: 14 }}>
                <button type="submit" className="neu-btn neu-btn-primary" style={{ padding: '12px 28px', fontSize: 14, fontWeight: 700, display: 'flex', alignItems: 'center', gap: 8 }} disabled={loading}>
                  <Play size={16} fill="white" />
                  {loading ? 'Evaluating Rules...' : 'Run Financial Analysis'}
                </button>
                <button type="button" className="neu-btn" style={{ padding: '12px 20px', fontSize: 14, fontWeight: 600 }}
                  onClick={() => setFormData({ monthly_revenue: 800000, monthly_expenses: 920000, operating_costs: 200000, outstanding_payments: 280000, prev_revenue: 950000, prev_expenses: 850000, period_month: 6, period_year: 2026 })}>
                  Simulate Financial Loss Case
                </button>
              </div>
            </form>
          </div>

          {result && (
            <div>
              <ExpertProcess active="rec" />

              {/* Summary KPIs */}
              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: 20, marginBottom: 24 }}>
                <div className="neu-raised" style={{ padding: 20 }}>
                  <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', marginBottom: 6 }}>NET PROFIT / LOSS</div>
                  <div style={{ fontSize: 24, fontWeight: 800, color: result.calculated_data?.net_profit >= 0 ? '#38A982' : '#E56B75' }}>
                    ₹{result.calculated_data?.net_profit?.toLocaleString()}
                  </div>
                </div>
                <div className="neu-raised" style={{ padding: 20 }}>
                  <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', marginBottom: 6 }}>PROFIT MARGIN</div>
                  <div style={{ fontSize: 24, fontWeight: 800, color: result.calculated_data?.profit_margin >= 10 ? '#38A982' : '#E5A93D' }}>
                    {result.calculated_data?.profit_margin?.toFixed(2)}%
                  </div>
                </div>
                <div className="neu-raised" style={{ padding: 20 }}>
                  <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', marginBottom: 6 }}>REVENUE GROWTH</div>
                  <div style={{ fontSize: 24, fontWeight: 800, color: result.calculated_data?.revenue_growth >= 0 ? '#38A982' : '#E56B75', display: 'flex', alignItems: 'center', gap: 6 }}>
                    {result.calculated_data?.revenue_growth >= 0 ? <TrendingUp size={20} /> : <TrendingDown size={20} />}
                    {result.calculated_data?.revenue_growth?.toFixed(2)}%
                  </div>
                </div>
                <div className="neu-raised" style={{ padding: 20 }}>
                  <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', marginBottom: 6 }}>EXPENSE GROWTH</div>
                  <div style={{ fontSize: 24, fontWeight: 800, color: result.calculated_data?.expense_growth > 15 ? '#E56B75' : '#38A982' }}>
                    {result.calculated_data?.expense_growth?.toFixed(2)}%
                  </div>
                </div>
              </div>

              {/* Status Banner */}
              <div className="neu-raised" style={{ padding: 20, marginBottom: 24, display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
                  <span style={{ fontSize: 14, fontWeight: 700, color: '#7B8497' }}>FINANCIAL HEALTH STATUS:</span>
                  <span style={{ fontSize: 18, fontWeight: 800, color: '#252B3B' }}>{result.overall_status}</span>
                  <RiskBadge level={result.risk_level} />
                </div>
                <button
                  className="neu-btn"
                  style={{ padding: '8px 16px', fontSize: 13, fontWeight: 700, color: '#526DFF', display: 'flex', alignItems: 'center', gap: 6 }}
                  onClick={() => setIsWhatIf(!isWhatIf)}
                >
                  <RefreshCw size={15} />
                  {isWhatIf ? 'Close What-If' : 'Test What-If Revenue Scenario'}
                </button>
              </div>

              {/* What-If Section */}
              {isWhatIf && (
                <div className="neu-raised" style={{ padding: 24, marginBottom: 24, background: '#EFF2F7' }}>
                  <h3 style={{ margin: '0 0 16px', fontSize: 16, fontWeight: 800, color: '#526DFF' }}>
                    What-If Hypothetical Scenario
                  </h3>
                  <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 24 }}>
                    <div>
                      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12, marginBottom: 16 }}>
                        <div>
                          <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497' }}>Hypothetical Revenue</label>
                          <input type="number" className="neu-input" value={whatIfData.monthly_revenue} onChange={e => setWhatIfData({ ...whatIfData, monthly_revenue: parseFloat(e.target.value) || 0 })} />
                        </div>
                        <div>
                          <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497' }}>Hypothetical Expenses</label>
                          <input type="number" className="neu-input" value={whatIfData.monthly_expenses} onChange={e => setWhatIfData({ ...whatIfData, monthly_expenses: parseFloat(e.target.value) || 0 })} />
                        </div>
                      </div>
                      <button className="neu-btn neu-btn-primary" style={{ padding: '8px 18px', fontSize: 13, fontWeight: 700 }} onClick={handleRunWhatIf} disabled={whatIfLoading}>
                        {whatIfLoading ? 'Simulating...' : 'Recalculate Scenario'}
                      </button>
                    </div>

                    <div>
                      {whatIfResult ? (
                        <div style={{ background: '#E8ECF2', padding: 16, borderRadius: 12 }}>
                          <div style={{ display: 'flex', gap: 8, alignItems: 'center', marginBottom: 8 }}>
                            <span style={{ fontSize: 13, fontWeight: 700 }}>Simulated Profit:</span>
                            <span style={{ fontWeight: 800, color: whatIfResult.calculated_data?.net_profit >= 0 ? '#38A982' : '#E56B75' }}>
                              ₹{whatIfResult.calculated_data?.net_profit?.toLocaleString()}
                            </span>
                            <RiskBadge level={whatIfResult.risk_level} />
                          </div>
                          <div style={{ fontSize: 12, color: '#252B3B' }}>
                            Triggered Rules: <strong>{whatIfResult.rules_triggered_count}</strong>
                          </div>
                        </div>
                      ) : (
                        <div style={{ fontSize: 13, color: '#7B8497', padding: 16 }}>
                          Enter prospective revenue and expense targets to compare profit margin changes.
                        </div>
                      )}
                    </div>
                  </div>
                </div>
              )}

              {/* Recommendations */}
              <h3 style={{ fontSize: 16, fontWeight: 800, color: '#252B3B', marginBottom: 16 }}>
                Financial Rules Evaluated ({result.recommendations?.length || 0} Triggered)
              </h3>
              {result.recommendations?.length === 0 ? (
                <div className="neu-raised" style={{ padding: 24, textAlign: 'center', color: '#38A982' }}>
                  <CheckCircle2 size={36} style={{ margin: '0 auto 10px' }} />
                  <div style={{ fontSize: 16, fontWeight: 700 }}>Healthy Financial Position</div>
                  <div style={{ fontSize: 13, color: '#7B8497', marginTop: 4 }}>
                    No financial danger rules fired. Profit margins and expense growth remain in compliant boundaries.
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
          <h3 style={{ margin: '0 0 16px', fontSize: 16, fontWeight: 700, color: '#252B3B' }}>Financial Period Registry</h3>
          <table className="neu-table">
            <thead>
              <tr>
                <th>Period</th>
                <th>Revenue</th>
                <th>Expenses</th>
                <th>Net Profit</th>
                <th>Outstanding</th>
              </tr>
            </thead>
            <tbody>
              {records.map(r => (
                <tr key={r.id}>
                  <td style={{ fontWeight: 700, color: '#526DFF' }}>{r.period_year}-{r.period_month.toString().padStart(2, '0')}</td>
                  <td>₹{r.monthly_revenue?.toLocaleString()}</td>
                  <td>₹{r.monthly_expenses?.toLocaleString()}</td>
                  <td style={{ fontWeight: 700, color: (r.monthly_revenue - r.monthly_expenses) >= 0 ? '#38A982' : '#E56B75' }}>
                    ₹{(r.monthly_revenue - r.monthly_expenses)?.toLocaleString()}
                  </td>
                  <td>₹{r.outstanding_payments?.toLocaleString()}</td>
                </tr>
              ))}
              {records.length === 0 && (
                <tr>
                  <td colSpan={5} style={{ textAlign: 'center', padding: 24, color: '#7B8497' }}>
                    No recorded periods found.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      )}
    </Layout>
  )
}

