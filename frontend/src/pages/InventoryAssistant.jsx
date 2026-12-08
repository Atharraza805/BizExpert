import { useState, useEffect } from 'react'
import Layout from '../components/Layout'
import api from '../api/axios'
import { useAuth } from '../context/AuthContext'
import ExpertProcess from '../components/ExpertProcess'
import RecommendationCard from '../components/RecommendationCard'
import RiskBadge from '../components/RiskBadge'
import { Package, Play, RefreshCw, Upload, CheckCircle2, AlertTriangle, HelpCircle } from 'lucide-react'

export default function InventoryAssistant() {
  const { user } = useAuth()
  const [tab, setTab] = useState('analysis') // 'analysis' | 'records'
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')

  // Form State
  const [formData, setFormData] = useState({
    product_name: 'Premium Copy Paper',
    category: 'Office Supplies',
    current_stock: 18,
    min_stock: 50,
    max_stock: 200,
    monthly_sales: 65,
    avg_daily_demand: 3.5,
    expiry_date: '',
  })

  // What-If State
  const [isWhatIf, setIsWhatIf] = useState(false)
  const [whatIfData, setWhatIfData] = useState({ ...formData })
  const [whatIfResult, setWhatIfResult] = useState(null)
  const [whatIfLoading, setWhatIfLoading] = useState(false)

  // Records Table State
  const [records, setRecords] = useState([])
  const [recordPage, setRecordPage] = useState(1)
  const [recordTotal, setRecordTotal] = useState(0)

  const fetchRecords = async () => {
    try {
      const orgId = user?.organization_id
      const res = await api.get(`/inventory/?page=${recordPage}&per_page=10${orgId ? `&org_id=${orgId}` : ''}`)
      setRecords(res.data.items || [])
      setRecordTotal(res.data.total || 0)
    } catch (e) {
      console.error(e)
    }
  }

  useEffect(() => {
    if (tab === 'records') {
      fetchRecords()
    }
  }, [tab, recordPage])

  const handleRunAnalysis = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    try {
      const payload = {
        module: 'inventory',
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
        module: 'inventory',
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

  const handleCsvImport = async (e) => {
    const file = e.target.files[0]
    if (!file) return
    const fd = new FormData()
    fd.append('file', file)
    fd.append('organization_id', user?.organization_id || 1)
    try {
      await api.post('/inventory/import-csv', fd, {
        headers: { 'Content-Type': 'multipart/form-data' }
      })
      alert('CSV Imported successfully!')
      fetchRecords()
    } catch (err) {
      alert(err.response?.data?.error || 'CSV import failed.')
    }
  }

  return (
    <Layout title="Inventory Decision Assistant">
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
          Expert Analysis & What-If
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
          Inventory Catalog & Records
        </button>
      </div>

      {tab === 'analysis' ? (
        <div>
          {/* Form Card */}
          <div className="neu-raised" style={{ padding: 28, marginBottom: 24 }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 10, marginBottom: 20 }}>
              <Package size={22} color="#526DFF" />
              <h2 style={{ margin: 0, fontSize: 18, fontWeight: 700, color: '#252B3B' }}>
                Inventory Expert System Evaluation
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
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>PRODUCT NAME</label>
                  <input type="text" className="neu-input" value={formData.product_name} onChange={e => setFormData({ ...formData, product_name: e.target.value })} required />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>CATEGORY</label>
                  <input type="text" className="neu-input" value={formData.category} onChange={e => setFormData({ ...formData, category: e.target.value })} />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>CURRENT STOCK (UNITS)</label>
                  <input type="number" step="any" className="neu-input" value={formData.current_stock} onChange={e => setFormData({ ...formData, current_stock: parseFloat(e.target.value) || 0 })} required />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>MINIMUM STOCK LEVEL</label>
                  <input type="number" step="any" className="neu-input" value={formData.min_stock} onChange={e => setFormData({ ...formData, min_stock: parseFloat(e.target.value) || 0 })} required />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>MAXIMUM STOCK LEVEL</label>
                  <input type="number" step="any" className="neu-input" value={formData.max_stock} onChange={e => setFormData({ ...formData, max_stock: parseFloat(e.target.value) || 0 })} required />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>MONTHLY SALES</label>
                  <input type="number" step="any" className="neu-input" value={formData.monthly_sales} onChange={e => setFormData({ ...formData, monthly_sales: parseFloat(e.target.value) || 0 })} />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>AVG DAILY DEMAND</label>
                  <input type="number" step="any" className="neu-input" value={formData.avg_daily_demand} onChange={e => setFormData({ ...formData, avg_daily_demand: parseFloat(e.target.value) || 0 })} />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>EXPIRY DATE (OPTIONAL)</label>
                  <input type="date" className="neu-input" value={formData.expiry_date} onChange={e => setFormData({ ...formData, expiry_date: e.target.value })} />
                </div>
              </div>

              <div style={{ display: 'flex', gap: 14 }}>
                <button type="submit" className="neu-btn neu-btn-primary" style={{ padding: '12px 28px', fontSize: 14, fontWeight: 700, display: 'flex', alignItems: 'center', gap: 8 }} disabled={loading}>
                  <Play size={16} fill="white" />
                  {loading ? 'Evaluating Rules...' : 'Run Expert Analysis'}
                </button>
                <button type="button" className="neu-btn" style={{ padding: '12px 20px', fontSize: 14, fontWeight: 600 }}
                  onClick={() => setFormData({ product_name: 'Sample Item', category: 'General', current_stock: 12, min_stock: 30, max_stock: 120, monthly_sales: 45, avg_daily_demand: 2.5, expiry_date: '' })}>
                  Load Sample Values
                </button>
              </div>
            </form>
          </div>

          {/* Analysis Results */}
          {result && (
            <div>
              <ExpertProcess active="rec" />

              {/* Status Header */}
              <div className="neu-raised" style={{ padding: 24, marginBottom: 24, display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: 16 }}>
                <div>
                  <div style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', marginBottom: 4 }}>OVERALL INVENTORY STATUS</div>
                  <div style={{ fontSize: 22, fontWeight: 800, color: '#252B3B', display: 'flex', alignItems: 'center', gap: 10 }}>
                    {result.overall_status}
                    <RiskBadge level={result.risk_level} />
                  </div>
                </div>

                {/* Derived facts */}
                <div style={{ display: 'flex', gap: 20, flexWrap: 'wrap' }}>
                  <div style={{ textAlign: 'center' }}>
                    <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497' }}>DAYS OF STOCK</div>
                    <div style={{ fontSize: 18, fontWeight: 800, color: '#526DFF' }}>
                      {result.calculated_data?.days_of_stock < 900 ? result.calculated_data?.days_of_stock?.toFixed(1) : '∞'}
                    </div>
                  </div>
                  <div style={{ textAlign: 'center' }}>
                    <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497' }}>STOCK DEFICIT</div>
                    <div style={{ fontSize: 18, fontWeight: 800, color: result.calculated_data?.stock_deficit > 0 ? '#E56B75' : '#38A982' }}>
                      {result.calculated_data?.stock_deficit || 0}
                    </div>
                  </div>
                  <div style={{ textAlign: 'center' }}>
                    <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497' }}>RULES TRIGGERED</div>
                    <div style={{ fontSize: 18, fontWeight: 800, color: '#252B3B' }}>
                      {result.rules_triggered_count}
                    </div>
                  </div>
                </div>

                <button
                  className="neu-btn"
                  style={{ padding: '8px 18px', fontSize: 13, fontWeight: 700, color: '#526DFF', display: 'flex', alignItems: 'center', gap: 6 }}
                  onClick={() => setIsWhatIf(!isWhatIf)}
                >
                  <RefreshCw size={15} />
                  {isWhatIf ? 'Hide What-If Mode' : 'Explore What-If Scenario'}
                </button>
              </div>

              {/* What-If Side-by-Side Comparison */}
              {isWhatIf && (
                <div className="neu-raised" style={{ padding: 24, marginBottom: 24, background: '#EFF2F7' }}>
                  <h3 style={{ margin: '0 0 16px', fontSize: 16, fontWeight: 800, color: '#526DFF' }}>
                    What-If Hypothetical Scenario Analysis
                  </h3>
                  <p style={{ fontSize: 13, color: '#7B8497', marginBottom: 20 }}>
                    Adjust stock and demand hypothetically to preview rule triggers without modifying database inventory records.
                  </p>

                  <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 24 }}>
                    {/* What if inputs */}
                    <div>
                      <h4 style={{ margin: '0 0 12px', fontSize: 14, fontWeight: 700, color: '#252B3B' }}>Hypothetical Values</h4>
                      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12, marginBottom: 16 }}>
                        <div>
                          <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497' }}>Current Stock</label>
                          <input type="number" className="neu-input" value={whatIfData.current_stock} onChange={e => setWhatIfData({ ...whatIfData, current_stock: parseFloat(e.target.value) || 0 })} />
                        </div>
                        <div>
                          <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497' }}>Min Stock</label>
                          <input type="number" className="neu-input" value={whatIfData.min_stock} onChange={e => setWhatIfData({ ...whatIfData, min_stock: parseFloat(e.target.value) || 0 })} />
                        </div>
                        <div>
                          <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497' }}>Avg Daily Demand</label>
                          <input type="number" className="neu-input" value={whatIfData.avg_daily_demand} onChange={e => setWhatIfData({ ...whatIfData, avg_daily_demand: parseFloat(e.target.value) || 0 })} />
                        </div>
                        <div>
                          <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497' }}>Monthly Sales</label>
                          <input type="number" className="neu-input" value={whatIfData.monthly_sales} onChange={e => setWhatIfData({ ...whatIfData, monthly_sales: parseFloat(e.target.value) || 0 })} />
                        </div>
                      </div>
                      <button className="neu-btn neu-btn-primary" style={{ padding: '8px 18px', fontSize: 13, fontWeight: 700 }} onClick={handleRunWhatIf} disabled={whatIfLoading}>
                        {whatIfLoading ? 'Evaluating...' : 'Simulate What-If'}
                      </button>
                    </div>

                    {/* What-If Outcome */}
                    <div>
                      <h4 style={{ margin: '0 0 12px', fontSize: 14, fontWeight: 700, color: '#252B3B' }}>Simulated Outcome</h4>
                      {whatIfResult ? (
                        <div style={{ background: '#E8ECF2', padding: 16, borderRadius: 12, boxShadow: 'inset 2px 2px 5px rgba(163,177,198,0.3)' }}>
                          <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginBottom: 8 }}>
                            <span style={{ fontSize: 13, fontWeight: 700 }}>Status:</span>
                            <span style={{ fontWeight: 800 }}>{whatIfResult.overall_status}</span>
                            <RiskBadge level={whatIfResult.risk_level} />
                          </div>
                          <div style={{ fontSize: 13, color: '#252B3B', marginBottom: 8 }}>
                            Rules Triggered: <strong>{whatIfResult.rules_triggered_count}</strong> (Original: {result.rules_triggered_count})
                          </div>
                          {whatIfResult.recommendations?.map(r => (
                            <div key={r.rule_id} style={{ fontSize: 12, color: '#526DFF', fontWeight: 600, marginTop: 4 }}>
                              • [{r.rule_id}] {r.rule_name}
                            </div>
                          ))}
                        </div>
                      ) : (
                        <div style={{ fontSize: 13, color: '#7B8497', fontStyle: 'italic', padding: 16 }}>
                          Modify inputs and click Simulate to preview outcomes.
                        </div>
                      )}
                    </div>
                  </div>
                </div>
              )}

              {/* Recommendations list */}
              <h3 style={{ fontSize: 16, fontWeight: 800, color: '#252B3B', marginBottom: 16 }}>
                Expert Recommendations & Rule Firings ({result.recommendations?.length || 0})
              </h3>

              {result.recommendations?.length === 0 ? (
                <div className="neu-raised" style={{ padding: 24, textAlign: 'center', color: '#38A982' }}>
                  <CheckCircle2 size={36} style={{ margin: '0 auto 10px' }} />
                  <div style={{ fontSize: 16, fontWeight: 700 }}>Optimal Stock Condition</div>
                  <div style={{ fontSize: 13, color: '#7B8497', marginTop: 4 }}>
                    No inventory rules triggered. Stock levels align with current demand and limits.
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
        /* Records Tab */
        <div className="neu-raised" style={{ padding: 24 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 20 }}>
            <h3 style={{ margin: 0, fontSize: 16, fontWeight: 700, color: '#252B3B' }}>Product Inventory Database</h3>
            <label className="neu-btn" style={{ padding: '8px 16px', fontSize: 13, fontWeight: 700, color: '#526DFF', display: 'flex', alignItems: 'center', gap: 6, cursor: 'pointer' }}>
              <Upload size={16} /> Import CSV
              <input type="file" accept=".csv" style={{ display: 'none' }} onChange={handleCsvImport} />
            </label>
          </div>

          <table className="neu-table">
            <thead>
              <tr>
                <th>Product Name</th>
                <th>Category</th>
                <th>Current Stock</th>
                <th>Min / Max</th>
                <th>Daily Demand</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {records.map(r => (
                <tr key={r.id}>
                  <td style={{ fontWeight: 600, color: '#252B3B' }}>{r.product_name}</td>
                  <td>{r.category || '—'}</td>
                  <td style={{ fontWeight: 700 }}>{r.current_stock}</td>
                  <td>{r.min_stock} / {r.max_stock}</td>
                  <td>{r.avg_daily_demand}</td>
                  <td>
                    {r.current_stock < r.min_stock ? (
                      <span className="badge badge-high">LOW STOCK</span>
                    ) : r.current_stock > r.max_stock ? (
                      <span className="badge badge-medium">OVERSTOCK</span>
                    ) : (
                      <span className="badge badge-low">ADEQUATE</span>
                    )}
                  </td>
                </tr>
              ))}
              {records.length === 0 && (
                <tr>
                  <td colSpan={6} style={{ textAlign: 'center', padding: 24, color: '#7B8497' }}>
                    No products registered. Use CSV import or run analysis.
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

