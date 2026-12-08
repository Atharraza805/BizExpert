import { useState, useEffect } from 'react'
import Layout from '../components/Layout'
import api from '../api/axios'
import { FileText, Download, Calendar, Filter, CheckCircle } from 'lucide-react'

export default function Reports() {
  const [analyses, setAnalyses] = useState([])
  const [loading, setLoading] = useState(false)
  const [downloadingId, setDownloadingId] = useState(null)

  useEffect(() => {
    fetchAnalyses()
  }, [])

  const fetchAnalyses = async () => {
    setLoading(true)
    try {
      const res = await api.get('/analysis/history?per_page=30')
      setAnalyses(res.data.items || [])
    } catch (e) {
      console.error(e)
    } finally {
      setLoading(false)
    }
  }

  const handleDownload = async (id, module) => {
    setDownloadingId(id)
    try {
      const res = await api.get(`/reports/generate/${id}`, { responseType: 'blob' })
      const url = window.URL.createObjectURL(new Blob([res.data]))
      const link = document.createElement('a')
      link.href = url
      link.setAttribute('download', `BizExpert_${module}_Report_${id}.pdf`)
      document.body.appendChild(link)
      link.click()
    } catch (e) {
      alert('Error generating PDF report. Ensure ReportLab is installed on the backend server.')
    } finally {
      setDownloadingId(null)
    }
  }

  return (
    <Layout title="Executive Reports & Decision Audits">
      <div className="neu-raised" style={{ padding: 28, marginBottom: 24 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, marginBottom: 16 }}>
          <FileText size={24} color="#526DFF" />
          <div>
            <h2 style={{ margin: 0, fontSize: 18, fontWeight: 800, color: '#252B3B' }}>
              Management Decision PDF Report Generator
            </h2>
            <p style={{ margin: '4px 0 0', fontSize: 13, color: '#7B8497' }}>
              Download official decision audits containing evaluated input facts, triggered knowledge rules, and mitigation actions.
            </p>
          </div>
        </div>
      </div>

      <div className="neu-raised" style={{ padding: 24 }}>
        <table className="neu-table">
          <thead>
            <tr>
              <th>Report ID</th>
              <th>Date Evaluated</th>
              <th>Module Category</th>
              <th>Overall Status</th>
              <th>Triggered Rules</th>
              <th>Export PDF</th>
            </tr>
          </thead>
          <tbody>
            {analyses.map(item => (
              <tr key={item.id}>
                <td style={{ fontWeight: 800, color: '#526DFF' }}>REP-{item.id.toString().padStart(4, '0')}</td>
                <td style={{ fontSize: 13, color: '#7B8497' }}>
                  {item.created_at ? new Date(item.created_at).toLocaleDateString() : '—'}
                </td>
                <td style={{ fontWeight: 600 }}>{item.module?.toUpperCase()}</td>
                <td style={{ fontWeight: 700 }}>{item.overall_status || 'Analyzed'}</td>
                <td>{item.rules_triggered_count} rules</td>
                <td>
                  <button
                    className="neu-btn neu-btn-primary"
                    style={{ padding: '6px 14px', fontSize: 12, fontWeight: 700, display: 'inline-flex', alignItems: 'center', gap: 6 }}
                    disabled={downloadingId === item.id}
                    onClick={() => handleDownload(item.id, item.module)}
                  >
                    <Download size={14} />
                    {downloadingId === item.id ? 'Generating...' : 'Download PDF'}
                  </button>
                </td>
              </tr>
            ))}
            {analyses.length === 0 && (
              <tr>
                <td colSpan={6} style={{ textAlign: 'center', padding: 24, color: '#7B8497' }}>
                  No historical analyses ready for report compilation.
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </Layout>
  )
}

