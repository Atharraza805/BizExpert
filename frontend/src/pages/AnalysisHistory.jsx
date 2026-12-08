import { useState, useEffect } from 'react'
import Layout from '../components/Layout'
import api from '../api/axios'
import RiskBadge from '../components/RiskBadge'
import RecommendationCard from '../components/RecommendationCard'
import { History, Eye, Trash2, Calendar, FileDown } from 'lucide-react'

export default function AnalysisHistory() {
  const [history, setHistory] = useState([])
  const [loading, setLoading] = useState(false)
  const [moduleFilter, setModuleFilter] = useState('')
  const [selectedAnalysis, setSelectedAnalysis] = useState(null)

  const fetchHistory = async () => {
    setLoading(true)
    try {
      const res = await api.get(`/analysis/history?per_page=50${moduleFilter ? `&module=${moduleFilter}` : ''}`)
      setHistory(res.data.items || [])
    } catch (e) {
      console.error(e)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchHistory()
  }, [moduleFilter])

  const handleDelete = async (id) => {
    if (!window.confirm('Delete this historical analysis record?')) return
    try {
      await api.delete(`/analysis/history/${id}`)
      if (selectedAnalysis?.id === id) setSelectedAnalysis(null)
      fetchHistory()
    } catch (e) {
      console.error(e)
    }
  }

  const handleDownloadPdf = async (id) => {
    try {
      const res = await api.get(`/reports/generate/${id}`, { responseType: 'blob' })
      const url = window.URL.createObjectURL(new Blob([res.data]))
      const link = document.createElement('a')
      link.href = url
      link.setAttribute('download', `bizexpert_report_${id}.pdf`)
      document.body.appendChild(link)
      link.click()
    } catch (e) {
      alert('PDF generation error.')
    }
  }

  return (
    <Layout title="Analysis History & Decision Audits">
      <div className="neu-raised" style={{ padding: 24, marginBottom: 24 }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 14 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            <History size={22} color="#526DFF" />
            <h2 style={{ margin: 0, fontSize: 18, fontWeight: 700, color: '#252B3B' }}>
              Historical Expert Evaluations & Decisions
            </h2>
          </div>

          <select
            className="neu-input"
            style={{ width: 180 }}
            value={moduleFilter}
            onChange={e => setModuleFilter(e.target.value)}
          >
            <option value="">All Modules</option>
            <option value="inventory">Inventory</option>
            <option value="financial">Financial</option>
            <option value="employee">Employee</option>
            <option value="sales">Sales & Marketing</option>
            <option value="risk">Business Risk</option>
          </select>
        </div>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: selectedAnalysis ? '1fr 1fr' : '1fr', gap: 24 }}>
        {/* Table */}
        <div className="neu-raised" style={{ padding: 24 }}>
          <table className="neu-table">
            <thead>
              <tr>
                <th>Date / Time</th>
                <th>Module</th>
                <th>Status</th>
                <th>Risk</th>
                <th>Rules Triggered</th>
                <th>Type</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {history.map(item => (
                <tr key={item.id}>
                  <td style={{ fontSize: 12, color: '#7B8497', whiteSpace: 'nowrap' }}>
                    {item.created_at ? new Date(item.created_at).toLocaleString() : '—'}
                  </td>
                  <td style={{ fontWeight: 700, color: '#526DFF' }}>
                    {item.module?.toUpperCase()}
                  </td>
                  <td style={{ fontWeight: 600 }}>{item.overall_status || 'Evaluated'}</td>
                  <td>
                    <RiskBadge level={item.risk_level} />
                  </td>
                  <td style={{ fontWeight: 700, textAlign: 'center' }}>{item.rules_triggered_count}</td>
                  <td>
                    {item.is_whatif ? (
                      <span className="badge badge-medium">WHAT-IF</span>
                    ) : (
                      <span className="badge badge-info">ACTUAL</span>
                    )}
                  </td>
                  <td>
                    <div style={{ display: 'flex', gap: 6 }}>
                      <button
                        className="neu-btn"
                        style={{ padding: '6px', color: '#526DFF' }}
                        title="View Details"
                        onClick={() => setSelectedAnalysis(item)}
                      >
                        <Eye size={14} />
                      </button>
                      <button
                        className="neu-btn"
                        style={{ padding: '6px', color: '#38A982' }}
                        title="Download PDF"
                        onClick={() => handleDownloadPdf(item.id)}
                      >
                        <FileDown size={14} />
                      </button>
                      <button
                        className="neu-btn"
                        style={{ padding: '6px', color: '#E56B75' }}
                        title="Delete"
                        onClick={() => handleDelete(item.id)}
                      >
                        <Trash2 size={14} />
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
              {history.length === 0 && (
                <tr>
                  <td colSpan={7} style={{ textAlign: 'center', padding: 24, color: '#7B8497' }}>
                    No evaluations recorded yet. Run any assistant to generate historical logs.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>

        {/* Selected Details View */}
        {selectedAnalysis && (
          <div className="neu-raised" style={{ padding: 24, maxHeight: '80vh', overflowY: 'auto' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
              <div>
                <span style={{ fontSize: 12, fontWeight: 700, color: '#526DFF' }}>ANALYSIS #{selectedAnalysis.id}</span>
                <h3 style={{ margin: '2px 0 0', fontSize: 18, fontWeight: 800, color: '#252B3B' }}>
                  {selectedAnalysis.module?.toUpperCase()} Module Details
                </h3>
              </div>
              <button
                className="neu-btn"
                style={{ padding: '6px 12px', fontSize: 12, fontWeight: 700 }}
                onClick={() => setSelectedAnalysis(null)}
              >
                Close Details
              </button>
            </div>

            <div style={{ background: '#EFF2F7', padding: 14, borderRadius: 12, marginBottom: 16 }}>
              <div style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', marginBottom: 6 }}>INPUT PAYLOAD</div>
              <pre style={{ margin: 0, fontSize: 12, color: '#252B3B', overflowX: 'auto' }}>
                {JSON.stringify(selectedAnalysis.input_data, null, 2)}
              </pre>
            </div>

            <h4 style={{ fontSize: 14, fontWeight: 800, color: '#252B3B', marginBottom: 12 }}>
              Fired Recommendations ({selectedAnalysis.recommendations?.length || 0})
            </h4>

            {selectedAnalysis.recommendations?.map((rec, i) => (
              <RecommendationCard key={i} rec={rec} />
            ))}
          </div>
        )}
      </div>
    </Layout>
  )
}

