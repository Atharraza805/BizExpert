import { useState } from 'react'
import Layout from '../components/Layout'
import { useAuth } from '../context/AuthContext'
import api from '../api/axios'
import { User, Key, CheckCircle } from 'lucide-react'

export default function Profile() {
  const { user } = useAuth()
  const [oldPw, setOldPw] = useState('')
  const [newPw, setNewPw] = useState('')
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const handleChangePassword = async (e) => {
    e.preventDefault()
    setMessage('')
    setError('')
    setLoading(true)
    try {
      await api.post('/auth/change-password', {
        old_password: oldPw,
        new_password: newPw,
      })
      setMessage('Password changed successfully.')
      setOldPw('')
      setNewPw('')
    } catch (err) {
      setError(err.response?.data?.error || 'Password update failed.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <Layout title="User Profile & Security">
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 24 }}>
        {/* Profile Info */}
        <div className="neu-raised" style={{ padding: 28 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 12, marginBottom: 20 }}>
            <div style={{
              width: 50, height: 50, borderRadius: '50%',
              background: '#526DFF', display: 'flex', alignItems: 'center', justifyContent: 'center',
              color: 'white', fontWeight: 800, fontSize: 20
            }}>
              {user?.full_name?.[0] || 'U'}
            </div>
            <div>
              <h2 style={{ margin: 0, fontSize: 18, fontWeight: 800, color: '#252B3B' }}>{user?.full_name}</h2>
              <div style={{ fontSize: 12, color: '#526DFF', fontWeight: 700, textTransform: 'uppercase' }}>{user?.role}</div>
            </div>
          </div>

          <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
            <div>
              <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497' }}>USERNAME</div>
              <div style={{ fontSize: 14, fontWeight: 600, color: '#252B3B' }}>{user?.username}</div>
            </div>
            <div>
              <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497' }}>EMAIL</div>
              <div style={{ fontSize: 14, fontWeight: 600, color: '#252B3B' }}>{user?.email}</div>
            </div>
            <div>
              <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497' }}>ORGANIZATION</div>
              <div style={{ fontSize: 14, fontWeight: 600, color: '#252B3B' }}>Acme Business Solutions</div>
            </div>
          </div>
        </div>

        {/* Change Password */}
        <div className="neu-raised" style={{ padding: 28 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10, marginBottom: 20 }}>
            <Key size={20} color="#526DFF" />
            <h3 style={{ margin: 0, fontSize: 16, fontWeight: 800, color: '#252B3B' }}>
              Change Password
            </h3>
          </div>

          {message && (
            <div style={{ background: 'rgba(56,169,130,0.1)', border: '1px solid rgba(56,169,130,0.3)', borderRadius: 10, padding: 12, marginBottom: 16, color: '#38A982', fontSize: 13, display: 'flex', alignItems: 'center', gap: 8 }}>
              <CheckCircle size={16} /> {message}
            </div>
          )}

          {error && (
            <div style={{ background: 'rgba(229,107,117,0.1)', border: '1px solid rgba(229,107,117,0.3)', borderRadius: 10, padding: 12, marginBottom: 16, color: '#E56B75', fontSize: 13 }}>
              {error}
            </div>
          )}

          <form onSubmit={handleChangePassword}>
            <div style={{ marginBottom: 16 }}>
              <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>CURRENT PASSWORD</label>
              <input
                type="password"
                className="neu-input"
                value={oldPw}
                onChange={e => setOldPw(e.target.value)}
                required
              />
            </div>
            <div style={{ marginBottom: 20 }}>
              <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>NEW PASSWORD</label>
              <input
                type="password"
                className="neu-input"
                value={newPw}
                onChange={e => setNewPw(e.target.value)}
                required
              />
            </div>
            <button
              type="submit"
              className="neu-btn neu-btn-primary"
              style={{ width: '100%', padding: '10px', fontSize: 14, fontWeight: 700 }}
              disabled={loading}
            >
              {loading ? 'Updating...' : 'Update Password'}
            </button>
          </form>
        </div>
      </div>
    </Layout>
  )
}

