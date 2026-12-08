import { useState, useEffect } from 'react'
import Layout from '../components/Layout'
import api from '../api/axios'
import { useAuth } from '../context/AuthContext'
import ExpertProcess from '../components/ExpertProcess'
import RecommendationCard from '../components/RecommendationCard'
import RiskBadge from '../components/RiskBadge'
import { Users, Play, Upload, CheckCircle2, UserCheck, AlertCircle } from 'lucide-react'

export default function EmployeeAssistant() {
  const { user } = useAuth()
  const [tab, setTab] = useState('analysis')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')

  const [employees, setEmployees] = useState([])
  const [selectedEmpId, setSelectedEmpId] = useState('')

  const [formData, setFormData] = useState({
    employee_id: 'EMP002',
    full_name: 'Michael Brown',
    department: 'Operations',
    attendance_pct: 68,
    performance_score: 55,
    task_completion_rate: 60,
    training_status: 'in_progress',
  })

  const fetchEmployees = async () => {
    try {
      const orgId = user?.organization_id
      const res = await api.get(`/employees/?page=1&per_page=50${orgId ? `&org_id=${orgId}` : ''}`)
      setEmployees(res.data.items || [])
    } catch (e) {
      console.error(e)
    }
  }

  useEffect(() => {
    fetchEmployees()
  }, [])

  const handleSelectEmployee = (e) => {
    const id = e.target.value
    setSelectedEmpId(id)
    if (!id) return
    const emp = employees.find(em => em.id.toString() === id)
    if (emp) {
      setFormData({
        employee_id: emp.employee_id,
        full_name: emp.full_name,
        department: emp.department_name || '',
        attendance_pct: emp.attendance_pct,
        performance_score: emp.performance_score,
        task_completion_rate: emp.task_completion_rate,
        training_status: emp.training_status,
      })
    }
  }

  const handleRunAnalysis = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    try {
      const payload = {
        module: 'employee',
        input_data: {
          ...formData,
          organization_id: user?.organization_id || 1,
        },
      }
      const res = await api.post('/analysis/run', payload)
      setResult(res.data)
    } catch (err) {
      setError(err.response?.data?.error || 'Analysis failed. Please check inputs.')
    } finally {
      setLoading(false)
    }
  }

  const handleCsvImport = async (e) => {
    const file = e.target.files[0]
    if (!file) return
    const fd = new FormData()
    fd.append('file', file)
    fd.append('organization_id', user?.organization_id || 1)
    try {
      await api.post('/employees/import-csv', fd, {
        headers: { 'Content-Type': 'multipart/form-data' }
      })
      alert('Employees Imported successfully!')
      fetchEmployees()
    } catch (err) {
      alert(err.response?.data?.error || 'CSV import failed.')
    }
  }

  return (
    <Layout title="Employee Management Assistant">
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
          Performance & Attendance Evaluation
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
          Employee Directory
        </button>
      </div>

      {tab === 'analysis' ? (
        <div>
          <div className="neu-raised" style={{ padding: 28, marginBottom: 24 }}>
            <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: 20 }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
                <Users size={22} color="#526DFF" />
                <h2 style={{ margin: 0, fontSize: 18, fontWeight: 700, color: '#252B3B' }}>
                  Employee Performance Rule Assessment
                </h2>
              </div>

              {employees.length > 0 && (
                <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                  <span style={{ fontSize: 12, fontWeight: 700, color: '#7B8497' }}>Load Existing:</span>
                  <select className="neu-input" style={{ width: 220 }} value={selectedEmpId} onChange={handleSelectEmployee}>
                    <option value="">-- Choose Employee --</option>
                    {employees.map(em => (
                      <option key={em.id} value={em.id}>{em.full_name} ({em.employee_id})</option>
                    ))}
                  </select>
                </div>
              )}
            </div>

            {error && (
              <div style={{ background: 'rgba(229,107,117,0.1)', border: '1px solid rgba(229,107,117,0.3)', borderRadius: 10, padding: 12, marginBottom: 18, color: '#E56B75', fontSize: 13 }}>
                {error}
              </div>
            )}

            <form onSubmit={handleRunAnalysis}>
              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: 18, marginBottom: 24 }}>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>EMPLOYEE ID</label>
                  <input type="text" className="neu-input" value={formData.employee_id} onChange={e => setFormData({ ...formData, employee_id: e.target.value })} required />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>FULL NAME</label>
                  <input type="text" className="neu-input" value={formData.full_name} onChange={e => setFormData({ ...formData, full_name: e.target.value })} required />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>ATTENDANCE RATE (%)</label>
                  <input type="number" step="any" max="100" min="0" className="neu-input" value={formData.attendance_pct} onChange={e => setFormData({ ...formData, attendance_pct: parseFloat(e.target.value) || 0 })} required />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>PERFORMANCE SCORE (0-100)</label>
                  <input type="number" step="any" max="100" min="0" className="neu-input" value={formData.performance_score} onChange={e => setFormData({ ...formData, performance_score: parseFloat(e.target.value) || 0 })} required />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>TASK COMPLETION (%)</label>
                  <input type="number" step="any" max="100" min="0" className="neu-input" value={formData.task_completion_rate} onChange={e => setFormData({ ...formData, task_completion_rate: parseFloat(e.target.value) || 0 })} required />
                </div>
                <div>
                  <label style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 6 }}>TRAINING STATUS</label>
                  <select className="neu-input" value={formData.training_status} onChange={e => setFormData({ ...formData, training_status: e.target.value })}>
                    <option value="not_started">Not Started</option>
                    <option value="in_progress">In Progress</option>
                    <option value="completed">Completed</option>
                  </select>
                </div>
              </div>

              <div style={{ display: 'flex', gap: 14 }}>
                <button type="submit" className="neu-btn neu-btn-primary" style={{ padding: '12px 28px', fontSize: 14, fontWeight: 700, display: 'flex', alignItems: 'center', gap: 8 }} disabled={loading}>
                  <Play size={16} fill="white" />
                  {loading ? 'Evaluating Knowledge Rules...' : 'Run Employee Evaluation'}
                </button>
              </div>
            </form>
          </div>

          {result && (
            <div>
              <ExpertProcess active="rec" />

              <div className="neu-raised" style={{ padding: 22, marginBottom: 24, display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: 16 }}>
                <div>
                  <div style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', marginBottom: 4 }}>
                    ASSESSMENT FOR: {formData.full_name} ({formData.employee_id})
                  </div>
                  <div style={{ fontSize: 20, fontWeight: 800, color: '#252B3B', display: 'flex', alignItems: 'center', gap: 10 }}>
                    Status: {result.overall_status}
                    <RiskBadge level={result.risk_level} />
                  </div>
                </div>

                <div style={{ display: 'flex', gap: 20 }}>
                  <div style={{ textAlign: 'center' }}>
                    <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497' }}>ATTENDANCE</div>
                    <div style={{ fontSize: 18, fontWeight: 800, color: formData.attendance_pct >= 75 ? '#38A982' : '#E56B75' }}>
                      {formData.attendance_pct}%
                    </div>
                  </div>
                  <div style={{ textAlign: 'center' }}>
                    <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497' }}>PERFORMANCE</div>
                    <div style={{ fontSize: 18, fontWeight: 800, color: formData.performance_score >= 60 ? '#38A982' : '#E56B75' }}>
                      {formData.performance_score}/100
                    </div>
                  </div>
                  <div style={{ textAlign: 'center' }}>
                    <div style={{ fontSize: 11, fontWeight: 700, color: '#7B8497' }}>COMPLETION</div>
                    <div style={{ fontSize: 18, fontWeight: 800, color: formData.task_completion_rate >= 70 ? '#38A982' : '#E5A93D' }}>
                      {formData.task_completion_rate}%
                    </div>
                  </div>
                </div>
              </div>

              <h3 style={{ fontSize: 16, fontWeight: 800, color: '#252B3B', marginBottom: 16 }}>
                Evaluated Actionable Recommendations ({result.recommendations?.length || 0})
              </h3>
              {result.recommendations?.length === 0 ? (
                <div className="neu-raised" style={{ padding: 24, textAlign: 'center', color: '#38A982' }}>
                  <CheckCircle2 size={36} style={{ margin: '0 auto 10px' }} />
                  <div style={{ fontSize: 16, fontWeight: 700 }}>Employee Performance In Optimal Range</div>
                  <div style={{ fontSize: 13, color: '#7B8497', marginTop: 4 }}>
                    Attendance, task completion, and performance scores meet all organizational targets.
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
        <div className="neu-raised" style={{ padding: 24 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 20 }}>
            <h3 style={{ margin: 0, fontSize: 16, fontWeight: 700, color: '#252B3B' }}>Registered Employees</h3>
            <label className="neu-btn" style={{ padding: '8px 16px', fontSize: 13, fontWeight: 700, color: '#526DFF', display: 'flex', alignItems: 'center', gap: 6, cursor: 'pointer' }}>
              <Upload size={16} /> Import Employees CSV
              <input type="file" accept=".csv" style={{ display: 'none' }} onChange={handleCsvImport} />
            </label>
          </div>

          <table className="neu-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Full Name</th>
                <th>Department</th>
                <th>Attendance</th>
                <th>Performance</th>
                <th>Completion</th>
                <th>Training</th>
              </tr>
            </thead>
            <tbody>
              {employees.map(emp => (
                <tr key={emp.id}>
                  <td style={{ fontWeight: 700, color: '#526DFF' }}>{emp.employee_id}</td>
                  <td style={{ fontWeight: 600 }}>{emp.full_name}</td>
                  <td>{emp.department_name || '—'}</td>
                  <td>{emp.attendance_pct}%</td>
                  <td>{emp.performance_score}/100</td>
                  <td>{emp.task_completion_rate}%</td>
                  <td>
                    <span className={`badge ${emp.training_status === 'completed' ? 'badge-low' : emp.training_status === 'in_progress' ? 'badge-medium' : 'badge-high'}`}>
                      {emp.training_status?.replace('_', ' ').toUpperCase()}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </Layout>
  )
}

