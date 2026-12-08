import { useState, useEffect } from 'react'
import { Bell, ChevronDown } from 'lucide-react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import api from '../api/axios'

export default function TopNav({ title }) {
  const { user, logout } = useAuth()
  const [unread, setUnread] = useState(0)
  const [showProfile, setShowProfile] = useState(false)
  const navigate = useNavigate()

  useEffect(() => {
    if (user) {
      api.get('/notifications/unread-count')
        .then(res => setUnread(res.data.count))
        .catch(() => {})
    }
  }, [user])

  return (
    <header style={{
      display: 'flex', alignItems: 'center', justifyContent: 'space-between',
      padding: '14px 28px',
      background: '#E8ECF2',
      boxShadow: '0 2px 12px rgba(163,177,198,0.3)',
      position: 'sticky', top: 0, zIndex: 50,
      width: '100%',
    }}>
      <h1 style={{ margin: 0, fontSize: 20, fontWeight: 700, color: '#252B3B' }}>{title}</h1>

      <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
        <Link to="/notifications" style={{ position: 'relative', display: 'flex' }}>
          <button className="neu-btn" style={{ padding: '8px', display: 'flex' }}>
            <Bell size={18} color="#7B8497" />
          </button>
          {unread > 0 && (
            <span style={{
              position: 'absolute', top: -4, right: -4,
              background: '#E56B75', color: 'white',
              borderRadius: '50%', width: 18, height: 18,
              fontSize: 10, fontWeight: 700,
              display: 'flex', alignItems: 'center', justifyContent: 'center',
            }}>{unread > 9 ? '9+' : unread}</span>
          )}
        </Link>

        <div style={{ position: 'relative' }}>
          <button
            className="neu-btn"
            style={{ display: 'flex', alignItems: 'center', gap: 8, padding: '8px 14px' }}
            onClick={() => setShowProfile(!showProfile)}
          >
            <div style={{
              width: 32, height: 32, borderRadius: '50%',
              background: '#526DFF', display: 'flex', alignItems: 'center', justifyContent: 'center',
              color: 'white', fontWeight: 700, fontSize: 14,
            }}>
              {user?.full_name?.[0] || 'U'}
            </div>
            <div style={{ textAlign: 'left' }}>
              <div style={{ fontSize: 13, fontWeight: 600, color: '#252B3B' }}>{user?.full_name || 'User'}</div>
              <div style={{ fontSize: 10, color: '#526DFF', fontWeight: 600, textTransform: 'uppercase' }}>{user?.role}</div>
            </div>
            <ChevronDown size={14} color="#7B8497" />
          </button>

          {showProfile && (
            <div style={{
              position: 'absolute', right: 0, top: '110%',
              background: '#E8ECF2',
              boxShadow: '-6px -6px 14px rgba(255,255,255,0.85), 6px 6px 14px rgba(163,177,198,0.45)',
              borderRadius: 12, width: 180, zIndex: 200, overflow: 'hidden',
            }}>
              <Link to="/profile" style={{ display: 'block', padding: '10px 16px', fontSize: 13, color: '#252B3B', textDecoration: 'none' }}
                onClick={() => setShowProfile(false)}>My Profile</Link>
              <Link to="/settings" style={{ display: 'block', padding: '10px 16px', fontSize: 13, color: '#252B3B', textDecoration: 'none' }}
                onClick={() => setShowProfile(false)}>Settings</Link>
              <hr style={{ margin: 0, borderColor: 'rgba(163,177,198,0.2)' }} />
              <button onClick={() => { logout(); navigate('/login') }}
                style={{ width: '100%', padding: '10px 16px', fontSize: 13, color: '#E56B75', background: 'none', border: 'none', textAlign: 'left', cursor: 'pointer' }}>
                Logout
              </button>
            </div>
          )}
        </div>
      </div>
    </header>
  )
}
