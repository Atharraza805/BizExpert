import { useState, useEffect } from 'react'
import Layout from '../components/Layout'
import api from '../api/axios'
import RiskBadge from '../components/RiskBadge'
import { BookOpen, Plus, ToggleLeft, ToggleRight, Trash2, Edit2, Check, X } from 'lucide-react'

export default function KnowledgeBase() {
  const [rules, setRules] = useState([])
  const [loading, setLoading] = useState(false)
  const [moduleFilter, setModuleFilter] = useState('')
  const [showAddModal, setShowAddModal] = useState(false)

  // Form State for new/editing rule
  const [editingRuleId, setEditingRuleId] = useState(null)
  const [ruleForm, setRuleForm] = useState({
    rule_id: '',
    rule_name: '',
    module: 'inventory',
    description: '',
    recommendation: '',
    explanation_template: '',
    priority: 'medium',
    risk_level: 'medium',
    conditions: [
      { field_name: '', operator: 'gt', value: 0, logical_op: 'AND' }
    ]
  })

  const fetchRules = async () => {
    setLoading(true)
    try {
      const res = await api.get(`/knowledge-base/?per_page=100${moduleFilter ? `&module=${moduleFilter}` : ''}`)
      setRules(res.data.items || [])
    } catch (e) {
      console.error(e)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchRules()
  }, [moduleFilter])

  const handleToggle = async (ruleId) => {
    try {
      await api.post(`/knowledge-base/${ruleId}/toggle`)
      fetchRules()
    } catch (e) {
      console.error(e)
    }
  }

  const handleDelete = async (ruleId) => {
    if (!window.confirm('Are you sure you want to delete this rule from the knowledge base?')) return
    try {
      await api.delete(`/knowledge-base/${ruleId}`)
      fetchRules()
    } catch (e) {
      console.error(e)
    }
  }

  const handleAddCondition = () => {
    setRuleForm({
      ...ruleForm,
      conditions: [...ruleForm.conditions, { field_name: '', operator: 'gt', value: 0, logical_op: 'AND' }]
    })
  }

  const handleSaveRule = async (e) => {
    e.preventDefault()
    try {
      if (editingRuleId) {
        await api.put(`/knowledge-base/${editingRuleId}`, ruleForm)
      } else {
        await api.post('/knowledge-base/', ruleForm)
      }
      setShowAddModal(false)
      setEditingRuleId(null)
      fetchRules()
    } catch (err) {
      alert(err.response?.data?.error || 'Failed to save rule')
    }
  }

  return (
    <Layout title="Knowledge Base & Rules Engine Management">
      <div className="neu-raised" style={{ padding: 24, marginBottom: 24 }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 14 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            <BookOpen size={22} color="#526DFF" />
            <h2 style={{ margin: 0, fontSize: 18, fontWeight: 700, color: '#252B3B' }}>
              Database-Driven Business Knowledge Rules
            </h2>
          </div>

          <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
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

            <button
              className="neu-btn neu-btn-primary"
              style={{ padding: '9px 18px', fontSize: 13, fontWeight: 700, display: 'flex', alignItems: 'center', gap: 6 }}
              onClick={() => {
                setEditingRuleId(null)
                setRuleForm({
                  rule_id: '',
                  rule_name: '',
                  module: 'inventory',
                  description: '',
                  recommendation: '',
                  explanation_template: '',
                  priority: 'medium',
                  risk_level: 'medium',
                  conditions: [{ field_name: '', operator: 'gt', value: 0, logical_op: 'AND' }]
                })
                setShowAddModal(true)
              }}
            >
              <Plus size={16} /> Add Business Rule
            </button>
          </div>
        </div>
      </div>

      {/* Rules Table */}
      <div className="neu-raised" style={{ padding: 24 }}>
        <table className="neu-table">
          <thead>
            <tr>
              <th>Rule ID</th>
              <th>Rule Name</th>
              <th>Module</th>
              <th>Priority</th>
              <th>Risk</th>
              <th>Status</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {rules.map(rule => (
              <tr key={rule.id}>
                <td style={{ fontWeight: 800, color: '#526DFF' }}>{rule.rule_id}</td>
                <td style={{ fontWeight: 600, color: '#252B3B' }}>{rule.rule_name}</td>
                <td>
                  <span className="badge badge-info">{rule.module?.toUpperCase()}</span>
                </td>
                <td>
                  <span className={`badge badge-${rule.priority}`}>{rule.priority?.toUpperCase()}</span>
                </td>
                <td>
                  <RiskBadge level={rule.risk_level} />
                </td>
                <td>
                  <button
                    onClick={() => handleToggle(rule.id)}
                    style={{ background: 'none', border: 'none', cursor: 'pointer', display: 'flex', alignItems: 'center', gap: 6 }}
                  >
                    {rule.is_active ? (
                      <span className="badge badge-low" style={{ display: 'flex', alignItems: 'center', gap: 4 }}>
                        <ToggleRight size={16} /> ACTIVE
                      </span>
                    ) : (
                      <span className="badge badge-high" style={{ display: 'flex', alignItems: 'center', gap: 4 }}>
                        <ToggleLeft size={16} /> INACTIVE
                      </span>
                    )}
                  </button>
                </td>
                <td>
                  <div style={{ display: 'flex', gap: 8 }}>
                    <button
                      className="neu-btn"
                      style={{ padding: '6px', color: '#526DFF' }}
                      onClick={() => {
                        setEditingRuleId(rule.id)
                        setRuleForm({
                          rule_id: rule.rule_id,
                          rule_name: rule.rule_name,
                          module: rule.module,
                          description: rule.description || '',
                          recommendation: rule.recommendation || '',
                          explanation_template: rule.explanation_template || '',
                          priority: rule.priority,
                          risk_level: rule.risk_level,
                          conditions: rule.conditions?.length ? rule.conditions : [{ field_name: '', operator: 'gt', value: 0, logical_op: 'AND' }]
                        })
                        setShowAddModal(true)
                      }}
                    >
                      <Edit2 size={14} />
                    </button>
                    <button
                      className="neu-btn"
                      style={{ padding: '6px', color: '#E56B75' }}
                      onClick={() => handleDelete(rule.id)}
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

      {/* Add / Edit Modal */}
      {showAddModal && (
        <div style={{
          position: 'fixed', top: 0, left: 0, right: 0, bottom: 0,
          background: 'rgba(37, 43, 59, 0.5)',
          display: 'flex', alignItems: 'center', justifyContent: 'center',
          zIndex: 999, padding: 20,
        }}>
          <div className="neu-raised" style={{ width: '100%', maxWidth: 640, maxHeight: '90vh', overflowY: 'auto', padding: 30, background: '#E8ECF2' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 20 }}>
              <h3 style={{ margin: 0, fontSize: 18, fontWeight: 800, color: '#252B3B' }}>
                {editingRuleId ? 'Edit Knowledge Rule' : 'Create New Knowledge Rule'}
              </h3>
              <button onClick={() => setShowAddModal(false)} style={{ background: 'none', border: 'none', cursor: 'pointer' }}>
                <X size={20} color="#7B8497" />
              </button>
            </div>

            <form onSubmit={handleSaveRule}>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 14, marginBottom: 14 }}>
                <div>
                  <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>RULE ID</label>
                  <input
                    type="text"
                    className="neu-input"
                    value={ruleForm.rule_id}
                    placeholder="e.g. INV06"
                    disabled={!!editingRuleId}
                    onChange={e => setRuleForm({ ...ruleForm, rule_id: e.target.value })}
                    required
                  />
                </div>
                <div>
                  <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>MODULE</label>
                  <select
                    className="neu-input"
                    value={ruleForm.module}
                    onChange={e => setRuleForm({ ...ruleForm, module: e.target.value })}
                  >
                    <option value="inventory">Inventory</option>
                    <option value="financial">Financial</option>
                    <option value="employee">Employee</option>
                    <option value="sales">Sales</option>
                    <option value="risk">Risk</option>
                  </select>
                </div>
              </div>

              <div style={{ marginBottom: 14 }}>
                <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>RULE NAME</label>
                <input
                  type="text"
                  className="neu-input"
                  value={ruleForm.rule_name}
                  placeholder="e.g. Excessive Warehouse Holding"
                  onChange={e => setRuleForm({ ...ruleForm, rule_name: e.target.value })}
                  required
                />
              </div>

              <div style={{ marginBottom: 14 }}>
                <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>DESCRIPTION / PROBLEM IDENTIFIED</label>
                <textarea
                  className="neu-input"
                  style={{ minHeight: 60 }}
                  value={ruleForm.description}
                  onChange={e => setRuleForm({ ...ruleForm, description: e.target.value })}
                  required
                />
              </div>

              <div style={{ marginBottom: 14 }}>
                <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>RECOMMENDATION ACTION</label>
                <textarea
                  className="neu-input"
                  style={{ minHeight: 60 }}
                  value={ruleForm.recommendation}
                  onChange={e => setRuleForm({ ...ruleForm, recommendation: e.target.value })}
                  required
                />
              </div>

              <div style={{ marginBottom: 14 }}>
                <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>EXPLANATION TEMPLATE (Tokens: {'{field}'})</label>
                <textarea
                  className="neu-input"
                  style={{ minHeight: 60 }}
                  value={ruleForm.explanation_template}
                  placeholder="Current stock {current_stock} exceeds maximum allowable threshold."
                  onChange={e => setRuleForm({ ...ruleForm, explanation_template: e.target.value })}
                  required
                />
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 14, marginBottom: 18 }}>
                <div>
                  <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>PRIORITY</label>
                  <select
                    className="neu-input"
                    value={ruleForm.priority}
                    onChange={e => setRuleForm({ ...ruleForm, priority: e.target.value })}
                  >
                    <option value="low">Low</option>
                    <option value="medium">Medium</option>
                    <option value="high">High</option>
                    <option value="critical">Critical</option>
                  </select>
                </div>
                <div>
                  <label style={{ fontSize: 11, fontWeight: 700, color: '#7B8497', display: 'block', marginBottom: 4 }}>RISK LEVEL</label>
                  <select
                    className="neu-input"
                    value={ruleForm.risk_level}
                    onChange={e => setRuleForm({ ...ruleForm, risk_level: e.target.value })}
                  >
                    <option value="low">Low</option>
                    <option value="medium">Medium</option>
                    <option value="high">High</option>
                    <option value="critical">Critical</option>
                  </select>
                </div>
              </div>

              {/* Conditions */}
              <div style={{ marginBottom: 20 }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 10 }}>
                  <label style={{ fontSize: 12, fontWeight: 800, color: '#526DFF' }}>EVALUATION CONDITIONS</label>
                  <button type="button" className="neu-btn" style={{ padding: '4px 10px', fontSize: 11, color: '#526DFF' }} onClick={handleAddCondition}>
                    + Add Condition
                  </button>
                </div>

                {ruleForm.conditions.map((cond, i) => (
                  <div key={i} style={{ display: 'flex', gap: 8, alignItems: 'center', marginBottom: 8 }}>
                    <input
                      type="text"
                      className="neu-input"
                      placeholder="field_name"
                      value={cond.field_name}
                      onChange={e => {
                        const conds = [...ruleForm.conditions]
                        conds[i].field_name = e.target.value
                        setRuleForm({ ...ruleForm, conditions: conds })
                      }}
                      required
                    />
                    <select
                      className="neu-input"
                      style={{ width: 90 }}
                      value={cond.operator}
                      onChange={e => {
                        const conds = [...ruleForm.conditions]
                        conds[i].operator = e.target.value
                        setRuleForm({ ...ruleForm, conditions: conds })
                      }}
                    >
                      <option value="gt">&gt;</option>
                      <option value="lt">&lt;</option>
                      <option value="gte">&gt;=</option>
                      <option value="lte">&lt;=</option>
                      <option value="eq">==</option>
                      <option value="neq">!=</option>
                    </select>
                    <input
                      type="number"
                      step="any"
                      className="neu-input"
                      style={{ width: 100 }}
                      placeholder="threshold"
                      value={cond.value}
                      onChange={e => {
                        const conds = [...ruleForm.conditions]
                        conds[i].value = parseFloat(e.target.value) || 0
                        setRuleForm({ ...ruleForm, conditions: conds })
                      }}
                      required
                    />
                    {i > 0 && (
                      <select
                        className="neu-input"
                        style={{ width: 85 }}
                        value={cond.logical_op}
                        onChange={e => {
                          const conds = [...ruleForm.conditions]
                          conds[i].logical_op = e.target.value
                          setRuleForm({ ...ruleForm, conditions: conds })
                        }}
                      >
                        <option value="AND">AND</option>
                        <option value="OR">OR</option>
                      </select>
                    )}
                  </div>
                ))}
              </div>

              <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 12 }}>
                <button type="button" className="neu-btn" style={{ padding: '10px 20px' }} onClick={() => setShowAddModal(false)}>
                  Cancel
                </button>
                <button type="submit" className="neu-btn neu-btn-primary" style={{ padding: '10px 24px', fontWeight: 700 }}>
                  Save Knowledge Rule
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </Layout>
  )
}

