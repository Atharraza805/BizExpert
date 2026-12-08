import { useState, useEffect } from 'react'
import Layout from '../components/Layout'
import api from '../api/axios'
import { Settings as SettingsIcon, Save, CheckCircle, ShieldAlert } from 'lucide-react'

export default function Settings() {
  const [settings, setSettings] = useState([])
  const [auditLogs, setAuditLogs] = useState([])
  const [loading, setLoading] = useState(false)
  const [saved, setSaved] = useState(false)

  const fetchSettings = async () => {
    try {
      const res = await api.get('/settings/')
      setSettings(res.data.settings || [])
    } catch (e) {
      console.error(e)
    }
  }

  const fetchLogs = async () => {
    try {
      const res = await api.get('/settings/audit-logs?per_page=15')
      setAuditLogs(res.data.items || [])
    } catch (e) {
      console.error(e)
    }
  }

  useEffect(() => {
    fetchSettings()
    fetchLogs()
  }, [])

  const handleSettingChange = (key, val) => {
    setSettings(prev =>
      prev.map(s => (s.key === key ? { ...s, value: val } : s))
    )
  }

  const handleSave = async (e) => {
    e.preventDefault()
    setLoading(true)
    try {
      await api.post('/settings/', { settings })
      setSaved(true)
      setTimeout(() => setSaved(false), 3000)
    } catch (err) {
      alert('Failed to update system parameters')
    } finally {
      setLoading(false)
    }
  }

  return (
    <Layout title="System Settings & Evaluation Thresholds">
      <div className="neu-raised" style={{ padding: 28, marginBottom: 24 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 10, marginBottom: 16 }}>
          <SettingsIcon size={24} color="#526DFF" />
          <div>
            <h2 style={{ margin: 0, fontSize: 18, fontWeight: 800, color: '#252B3B' }}>
              Configurable Managerial Thresholds & Parameters
            </h2>
            <p style={{ margin: '4px 0 0', fontSize: 13, color: '#7B8497' }}>
              Tune the criteria used by the forward-chaining inference engine to classify risks and flag problems.
            </p>
          </div>
        </div>

        {saved && (
          <div style={{ background: 'rgba(56,169,130,0.1)', border: '1px solid rgba(56,169,130,0.3)', borderRadius: 10, padding: 12, marginBottom: 18, color: '#38A982', fontSize: 13, display: 'flex', alignItems: 'center', gap: 8 }}>
            <CheckCircle size={16} /> Parameters successfully saved into database!
          </div>
        )}

        <form onSubmit={handleSave}>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: 18, marginBottom: 24 }}>
            {settings.map(s => (
              <div key={s.key} style={{ background: '#EFF2F7', padding: 16, borderRadius: 12 }}>
                <label style={{ fontSize: 12, fontWeight: 700, color: '#252B3B', display: 'block', marginBottom: 4 }}>
                  {s.key.replace(/_/g, ' ').toUpperCase()}
                </label>
                <div style={{ fontSize: 11, color: '#7B8497', marginBottom: 8 }}>{s.description}</div>
                <input
                  type="text"
                  className="neu-input"
                  value={s.value}
                  onChange={e => handleSettingChange(s.key, e.target.value)}
                />
              </div>
            ))}
          </div>

          <button
            type="submit"
            className="neu-btn neu-btn-primary"
            style={{ padding: '12px 28px', fontSize: 14, fontWeight: 700, display: 'flex', alignItems: 'center', gap: 8 }}
            disabled={loading}
          >
            <Save size={16} />
            {loading ? 'Saving Parameters...' : 'Save Configuration'}
          </button>
        </form>
      </div>

      {/* Audit Log */}
      <div className="neu-raised" style={{ padding: 24 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginBottom: 16 }}>
          <ShieldAlert size={20} color="#526DFF" />
          <h3 style={{ margin: 0, fontSize: 16, fontWeight: 800, color: '#252B3B' }}>
            System Security & Action Audit Trail
          </h3>
        </div>

        <table className="neu-table">
          <thead>
            <tr>
              <th>Timestamp</th>
              <th>Action</th>
              <th>Actor</th>
              <th>IP Address</th>
              <th>Details</th>
            </tr>
          </thead>
          <tbody>
            {auditLogs.map(log => (
              <tr key={log.id}>
                <td style={{ fontSize: 12, color: '#7B8497' }}>
                  {log.created_at ? new Date(log.created_at).toLocaleString() : '—'}
                </td>
                <td style={{ fontWeight: 700, color: '#526DFF' }}>{log.action}</td>
                <td>{log.user_name || 'System'}</td>
                <td style={{ fontFamily: 'monospace', fontSize: 12 }}>{log.ip_address || '127.0.0.1'}</td>
                <td style={{ fontSize: 12, color: '#7B8497' }}>
                  {log.details ? JSON.stringify(log.details) : '—'}
                </td>
              </tr>
            ))}
            {auditLogs.length === 0 && (
              <tr>
                <td colSpan={5} style={{ textAlign: 'center', padding: 20, color: '#7B8497' }}>
                  No security audits logged.
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </Layout>
  )
}

