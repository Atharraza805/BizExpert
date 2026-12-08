import { useState, useEffect } from 'react'
import Layout from '../components/Layout'
import api from '../api/axios'
import { UserCog, Plus, Shield, Check, X, Trash2, Edit2 } from 'lucide-react'

export default function UserManagement() {
  const [users, setUsers] = useState([])
  const [loading, setLoading] = useState(false)
  const [showModal, setShowModal] = useState(false)
  const [editingUser, setEditingUser] = useState(null)

  const [form, setForm] = useState({
    username: '',
    email: '',
    full_name: '',
    password: '',
    role: 'employee',
  })

  const fetchUsers = async () => {
    setLoading(true)
    try {
      const res = await api.get('/users/?per_page=50')
      setUsers(res.data.items || [])
    } catch (e) {
      console.error(e)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchUsers()
  }, [])

  const handleSave = async (e) => {
    e.preventDefault()
    try {
      if (editingUser) {
        await api.put(`/users/${editingUser.id}`, {
          full_name: form.full_name,
          role: form.role,
        })
      } else {
        await api.post('/auth/register', form)
      }
      setShowModal(false)
      setEditingUser(null)
      fetchUsers()
    } catch (err) {
      alert(err.response?.data?.error || 'Operation failed')
    }
  }

  const handleDelete = async (id) => {
    if (!window.confirm('Delete this user account?')) return
    try {
      await api.delete(`/users/${id}`)
      fetchUsers()
    } catch (e) {
      console.error(e)
    }
  }

  return (
    <Layout title="User Management & Access Control">
      <div className="neu-raised" style={{ padding: 24, marginBottom: 24 }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            <UserCog size={22} color="#526DFF" />
            <h2 style={{ margin: 0, fontSize: 18, fontWeight: 700, color: '#252B3B' }}>
              Role-Based Access Control (Admin, Manager, Employee)
            </h2>
          </div>
          <button
            className="neu-btn neu-btn-primary"
            style={{ padding: '8px 16px', fontSize: 13, fontWeight: 700, display: 'flex', alignItems: 'center', gap: 6 }}
            onClick={() => {
              setEditingUser(null)
              setForm({ username: '', email: '', full_name: '', password: '', role: 'employee' })
              setShowModal(true)
            }}
          >
            <Plus size={16} /> New User Account
          </button>
        </div>
      </div>

      <div className="neu-raised" style={{ padding: 24 }}>
        <table className="neu-table">
          <thead>
            <tr>
              <th>User</th>
              <th>Email</th>
              <th>Assigned Role</th>
              <th>Status</th>
              <th>Created</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {users.map(u => (
              <tr key={u.id}>
                <td>
                  <div style={{ fontWeight: 700, color: '#252B3B' }}>{u.full_name}</div>
                  <div style={{ fontSize: 12, color: '#7B8497' }}>@{u.username}</div>
                </td>
                <td style={{ color: '#252B3B' }}>{u.email}</td>
                <td>
                  <span className={`badge ${u.role === 'admin' ? 'badge-high' : u.role === 'manager' ? 'badge-low' : 'badge-info'}`}>
                    {u.role?.toUpperCase()}
                  </span>
                </td>
                <td>
                  {u.is_active ? (
                    <span className="badge badge-low">ACTIVE</span>
                  ) : (
                    <span className="badge badge-high">DISABLED</span>
                  )}
                </td>
                <td style={{ fontSize: 12, color: '#7B8497' }}>
                  {u.created_at ? new Date(u.created_at).toLocaleDateString() : '—'}
                </td>
                <td>
                  <div style={{ display: 'flex', gap: 6 }}>
                    <button
                      className="neu-btn"
                      style={{ padding: '6px', color: '#526DFF' }}
                      onClick={() => {
                        setEditingUser(u)
                        setForm({ full_name: u.full_name, role: u.role, username: u.username, email: u.email, password: '' })
                        setShowModal(true)
                      }}
                    >
                      <Edit2 size={14} />
                    </button>
                    <button
                      className="neu-btn"
                      style={{ padding: '6px', color: '#E56B75' }}
                      onClick={() => handleDelete(u.id)}
                    >
                      <Trash2 size={14} />
                    </button>
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {showModal && (
        <div style={{
          position: 'fixed', top: 0, left: 0, right: 0, bottom: 0,
          background: 'rgba(37, 43, 59, 0.5)',
          display: 'flex', alignItems: 'center', justifyContent: 'center',
          zIndex: 999, padding: 20,
        }}>
          <div className="neu-raised" style={{ width: '100%', maxWidth: 440, padding: 30, background: '#E8ECF2' }}>
            <h3 style={{ margin: '0 0 20px', fontSize: 18, fontWeight: 800, color: '#252B3B' }}>
              {editingUser ? 'Modify User Role' : 'Create User'}
            </h3>
            <form onSubmit={handleSave}>
              <div style={{ marginBottom: 14 }}>
                <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>FULL NAME</label>
                <input type="text" className="neu-input" value={form.full_name} onChange={e => setForm({ ...form, full_name: e.target.value })} required />
              </div>
              {!editingUser && (
                <>
                  <div style={{ marginBottom: 14 }}>
                    <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>USERNAME</label>
                    <input type="text" className="neu-input" value={form.username} onChange={e => setForm({ ...form, username: e.target.value })} required />
                  </div>
                  <div style={{ marginBottom: 14 }}>
                    <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>EMAIL</label>
                    <input type="email" className="neu-input" value={form.email} onChange={e => setForm({ ...form, email: e.target.value })} required />
                  </div>
                  <div style={{ marginBottom: 14 }}>
                    <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>PASSWORD</label>
                    <input type="password" className="neu-input" value={form.password} onChange={e => setForm({ ...form, password: e.target.value })} required />
                  </div>
                </>
              )}
              <div style={{ marginBottom: 20 }}>
                <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>SYSTEM ROLE</label>
                <select className="neu-input" value={form.role} onChange={e => setForm({ ...form, role: e.target.value })}>
                  <option value="employee">Employee (Operational input)</option>
                  <option value="manager">Manager (Evaluations & What-If)</option>
                  <option value="admin">Admin (Knowledge Base & User Management)</option>
                </select>
              </div>

              <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 10 }}>
                <button type="button" className="neu-btn" style={{ padding: '8px 16px' }} onClick={() => setShowModal(false)}>
                  Cancel
                </button>
                <button type="submit" className="neu-btn neu-btn-primary" style={{ padding: '8px 20px', fontWeight: 700 }}>
                  Save User
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </Layout>
  )
}

