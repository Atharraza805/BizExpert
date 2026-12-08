import { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import api from '../api/axios'
import { UserPlus } from 'lucide-react'

export default function Register() {
  const [form, setForm] = useState({ username: '', email: '', full_name: '', password: '', role: 'employee' })
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const navigate = useNavigate()

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!form.username || !form.email || !form.full_name || !form.password) {
      setError('All fields are required'); return
    }
    setLoading(true); setError('')
    try {
      await api.post('/auth/register', form)
      navigate('/login')
    } catch (err) {
      setError(err.response?.data?.error || 'Registration failed')
    } finally { setLoading(false) }
  }

  const fields = [
    { name: 'full_name', label: 'FULL NAME', placeholder: 'Enter your full name', type: 'text' },
    { name: 'username', label: 'USERNAME', placeholder: 'Choose a username', type: 'text' },
    { name: 'email', label: 'EMAIL ADDRESS', placeholder: 'Enter email address', type: 'email' },
    { name: 'password', label: 'PASSWORD', placeholder: 'Create a password (min 6 chars)', type: 'password' },
  ]

  return (
    <div style={{ minHeight: '100vh', background: '#E8ECF2', display: 'flex', alignItems: 'center', justifyContent: 'center', padding: 24 }}>
      <div style={{ width: '100%', maxWidth: 460 }}>
        <div style={{ textAlign: 'center', marginBottom: 28 }}>
          <div style={{ fontSize: 36, fontWeight: 900, color: '#526DFF' }}>BizExpert</div>
          <div style={{ fontSize: 12, color: '#7B8497', letterSpacing: 2, marginTop: 4, fontWeight: 600 }}>CREATE YOUR ACCOUNT</div>
        </div>
        <div className="neu-raised" style={{ padding: 36 }}>
          <h2 style={{ margin: '0 0 20px', fontSize: 20, fontWeight: 700, color: '#252B3B' }}>Register</h2>
          {error && (
            <div style={{ background: 'rgba(229,107,117,0.1)', border: '1px solid rgba(229,107,117,0.3)', borderRadius: 10, padding: '10px 14px', marginBottom: 16, color: '#E56B75', fontSize: 13 }}>{error}</div>
          )}
          <form onSubmit={handleSubmit}>
            {fields.map(f => (
              <div key={f.name} style={{ marginBottom: 16 }}>
                <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>{f.label}</label>
                <input type={f.type} className="neu-input" placeholder={f.placeholder}
                  value={form[f.name]} onChange={e => setForm({ ...form, [f.name]: e.target.value })} />
              </div>
            ))}
            <div style={{ marginBottom: 24 }}>
              <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>ROLE</label>
              <select className="neu-input" value={form.role} onChange={e => setForm({ ...form, role: e.target.value })}>
                <option value="employee">Employee</option>
                <option value="manager">Manager</option>
              </select>
            </div>
            <button type="submit" className="neu-btn neu-btn-primary"
              style={{ width: '100%', padding: '12px', fontSize: 15, fontWeight: 700, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 8 }} disabled={loading}>
              <UserPlus size={18} />
              {loading ? 'Registering...' : 'Create Account'}
            </button>
          </form>
          <div style={{ textAlign: 'center', marginTop: 20 }}>
            <Link to="/login" style={{ color: '#526DFF', fontSize: 13, fontWeight: 600, textDecoration: 'none' }}>
              Already have an account? Sign In
            </Link>
          </div>
        </div>
      </div>
    </div>
  )
}

