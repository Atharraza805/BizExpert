import { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import { Eye, EyeOff, LogIn } from 'lucide-react'

export default function Login() {
  const [identifier, setIdentifier] = useState('')
  const [password, setPassword] = useState('')
  const [showPw, setShowPw] = useState(false)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const { login } = useAuth()
  const navigate = useNavigate()

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!identifier || !password) { setError('Please enter username and password'); return }
    setLoading(true); setError('')
    try {
      await login(identifier, password)
      navigate('/dashboard')
    } catch (err) {
      setError(err.response?.data?.error || 'Login failed. Please check credentials.')
    } finally {
      setLoading(false)
    }
  }

  const demoLogin = (uname, pw) => { setIdentifier(uname); setPassword(pw) }

  return (
    <div style={{
      minHeight: '100vh', background: '#E8ECF2',
      display: 'flex', alignItems: 'center', justifyContent: 'center',
      padding: 24,
    }}>
      <div style={{ width: '100%', maxWidth: 460 }}>
        {/* Brand */}
        <div style={{ textAlign: 'center', marginBottom: 32 }}>
          <div style={{ fontSize: 36, fontWeight: 900, color: '#526DFF', letterSpacing: -1 }}>BizExpert</div>
          <div style={{ fontSize: 13, color: '#7B8497', fontWeight: 600, letterSpacing: 2, marginTop: 4 }}>
            INTELLIGENT EXPERT SYSTEM
          </div>
        </div>

        {/* Card */}
        <div className="neu-raised" style={{ padding: 36 }}>
          <h2 style={{ margin: '0 0 24px', fontSize: 20, fontWeight: 700, color: '#252B3B' }}>
            Sign In to Your Account
          </h2>

          {error && (
            <div style={{
              background: 'rgba(229,107,117,0.1)', border: '1px solid rgba(229,107,117,0.3)',
              borderRadius: 10, padding: '10px 14px', marginBottom: 16,
              color: '#E56B75', fontSize: 13,
            }}>{error}</div>
          )}

          <form onSubmit={handleSubmit}>
            <div style={{ marginBottom: 18 }}>
              <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>
                USERNAME OR EMAIL
              </label>
              <input
                type="text" className="neu-input"
                placeholder="Enter username or email"
                value={identifier} onChange={e => setIdentifier(e.target.value)}
              />
            </div>

            <div style={{ marginBottom: 24 }}>
              <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>
                PASSWORD
              </label>
              <div style={{ position: 'relative' }}>
                <input
                  type={showPw ? 'text' : 'password'} className="neu-input"
                  placeholder="Enter password"
                  value={password} onChange={e => setPassword(e.target.value)}
                  style={{ paddingRight: 42 }}
                />
                <button type="button"
                  onClick={() => setShowPw(!showPw)}
                  style={{ position: 'absolute', right: 12, top: '50%', transform: 'translateY(-50%)',
                    background: 'none', border: 'none', cursor: 'pointer' }}>
                  {showPw ? <EyeOff size={16} color="#7B8497" /> : <Eye size={16} color="#7B8497" />}
                </button>
              </div>
            </div>

            <button type="submit" className="neu-btn neu-btn-primary"
              style={{ width: '100%', padding: '12px', fontSize: 15, fontWeight: 700,
                display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 8 }}
              disabled={loading}>
              {loading ? 'Signing In...' : <><LogIn size={18} /> Sign In</>}
            </button>
          </form>

          <div style={{ textAlign: 'center', marginTop: 20 }}>
            <Link to="/register" style={{ color: '#526DFF', fontSize: 13, fontWeight: 600, textDecoration: 'none' }}>
              Don't have an account? Register
            </Link>
          </div>
        </div>
      </div>
    </div>
  )
}

