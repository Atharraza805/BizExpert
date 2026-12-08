import { useState, useEffect } from 'react'
import Layout from '../components/Layout'
import api from '../api/axios'
import { Bell, CheckCheck, Trash2, AlertCircle, Info, Zap } from 'lucide-react'

export default function Notifications() {
  const [notifications, setNotifications] = useState([])
  const [loading, setLoading] = useState(false)

  const fetchNotifications = async () => {
    setLoading(true)
    try {
      const res = await api.get('/notifications/?per_page=50')
      setNotifications(res.data.items || [])
    } catch (e) {
      console.error(e)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchNotifications()
  }, [])

  const handleMarkRead = async (id) => {
    try {
      await api.post(`/notifications/${id}/read`)
      fetchNotifications()
    } catch (e) {
      console.error(e)
    }
  }

  const handleMarkAllRead = async () => {
    try {
      await api.post('/notifications/mark-all-read')
      fetchNotifications()
    } catch (e) {
      console.error(e)
    }
  }

  const handleDelete = async (id) => {
    try {
      await api.delete(`/notifications/${id}`)
      fetchNotifications()
    } catch (e) {
      console.error(e)
    }
  }

  return (
    <Layout title="System Notifications & Managerial Alerts">
      <div className="neu-raised" style={{ padding: 24, marginBottom: 24 }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            <Bell size={22} color="#526DFF" />
            <h2 style={{ margin: 0, fontSize: 18, fontWeight: 700, color: '#252B3B' }}>
              Actionable Business Alert Center
            </h2>
          </div>
          <button
            className="neu-btn"
            style={{ padding: '8px 16px', fontSize: 13, fontWeight: 700, color: '#526DFF', display: 'flex', alignItems: 'center', gap: 6 }}
            onClick={handleMarkAllRead}
          >
            <CheckCheck size={16} /> Mark All as Read
          </button>
        </div>
      </div>

      <div className="neu-raised" style={{ padding: 24 }}>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
          {notifications.map(n => (
            <div
              key={n.id}
              style={{
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'space-between',
                padding: '16px 20px',
                borderRadius: 14,
                background: '#E8ECF2',
                boxShadow: n.is_read
                  ? 'inset 2px 2px 5px rgba(163,177,198,0.3), inset -2px -2px 5px rgba(255,255,255,0.8)'
                  : '-4px -4px 10px rgba(255,255,255,0.85), 4px 4px 10px rgba(163,177,198,0.45)',
                opacity: n.is_read ? 0.75 : 1,
                borderLeft: `4px solid ${n.severity === 'danger' ? '#E56B75' : n.severity === 'warning' ? '#E5A93D' : '#526DFF'}`,
              }}
            >
              <div style={{ display: 'flex', gap: 14, alignItems: 'center' }}>
                <div>
                  <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginBottom: 4 }}>
                    <span style={{ fontSize: 14, fontWeight: 800, color: '#252B3B' }}>{n.title}</span>
                    <span className={`badge badge-${n.severity === 'danger' ? 'high' : n.severity === 'warning' ? 'medium' : 'info'}`}>
                      {n.type?.toUpperCase()}
                    </span>
                    {!n.is_read && (
                      <span style={{ width: 8, height: 8, borderRadius: '50%', background: '#526DFF' }} />
                    )}
                  </div>
                  <div style={{ fontSize: 13, color: '#7B8497' }}>{n.message}</div>
                  <div style={{ fontSize: 11, color: '#A3B1C6', marginTop: 4 }}>
                    {n.created_at ? new Date(n.created_at).toLocaleString() : ''}
                  </div>
                </div>
              </div>

              <div style={{ display: 'flex', gap: 8 }}>
                {!n.is_read && (
                  <button
                    className="neu-btn"
                    style={{ padding: '6px 12px', fontSize: 12, fontWeight: 700, color: '#526DFF' }}
                    onClick={() => handleMarkRead(n.id)}
                  >
                    Mark Read
                  </button>
                )}
                <button
                  className="neu-btn"
                  style={{ padding: '6px 10px', color: '#E56B75' }}
                  onClick={() => handleDelete(n.id)}
                >
                  <Trash2 size={14} />
                </button>
              </div>
            </div>
          ))}

          {notifications.length === 0 && (
            <div style={{ textAlign: 'center', padding: 32, color: '#7B8497' }}>
              No notifications at this time. All modules report normal conditions.
            </div>
          )}
        </div>
      </div>
    </Layout>
  )
}

