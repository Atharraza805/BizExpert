import { useState, useEffect } from 'react'
import Layout from '../components/Layout'
import api from '../api/axios'
import { useAuth } from '../context/AuthContext'
import {
  LineChart, Line, BarChart, Bar, PieChart, Pie, Cell,
  XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer
} from 'recharts'
import { TrendingUp, TrendingDown, AlertTriangle, CheckCircle, Package, DollarSign, Activity } from 'lucide-react'

const SAMPLE_SALES = [
  { month: '2026-01', sales: 420000, marketing: 45000 },
  { month: '2026-02', sales: 450000, marketing: 48000 },
  { month: '2026-03', sales: 480000, marketing: 52000 },
  { month: '2026-04', sales: 520000, marketing: 55000 },
  { month: '2026-05', sales: 560000, marketing: 58000 },
  { month: '2026-06', sales: 510000, marketing: 65000 },
]

const SAMPLE_FIN = [
  { month: '2026-01', revenue: 850000, expenses: 920000, profit: -70000 },
  { month: '2026-02', revenue: 920000, expenses: 870000, profit: 50000 },
  { month: '2026-03', revenue: 980000, expenses: 890000, profit: 90000 },
  { month: '2026-04', revenue: 1050000, expenses: 910000, profit: 140000 },
  { month: '2026-05', revenue: 1120000, expenses: 950000, profit: 170000 },
  { month: '2026-06', revenue: 1050000, expenses: 960000, profit: 90000 },
]

const COLORS = { low: '#38A982', medium: '#E5A93D', high: '#E56B75', critical: '#C0392B', normal: '#526DFF' }

function KPICard({ title, value, icon: Icon, color, subtitle }) {
  return (
    <div className="kpi-card">
      <div style={{ display: 'flex', alignItems: 'flex-start', justifyContent: 'space-between' }}>
        <div>
          <div style={{ fontSize: 12, fontWeight: 700, color: '#7B8497', letterSpacing: 0.5, marginBottom: 8 }}>
            {title}
          </div>
          <div style={{ fontSize: 32, fontWeight: 800, color: '#252B3B', lineHeight: 1 }}>{value}</div>
          {subtitle && <div style={{ fontSize: 12, color: '#7B8497', marginTop: 6 }}>{subtitle}</div>}
        </div>
        <div style={{
          width: 48, height: 48, borderRadius: 14,
          background: `${color}20`,
          display: 'flex', alignItems: 'center', justifyContent: 'center',
          boxShadow: `inset 3px 3px 6px rgba(0,0,0,0.05), inset -3px -3px 6px rgba(255,255,255,0.8)`,
        }}>
          <Icon size={22} color={color} />
        </div>
      </div>
    </div>
  )
}

export default function Dashboard() {
  const { user } = useAuth()
  const [kpis, setKpis] = useState(null)
  const [charts, setCharts] = useState(null)
  const [isDemo, setIsDemo] = useState(false)

  useEffect(() => {
    const orgId = user?.organization_id
    Promise.all([
      api.get(`/dashboard/kpis${orgId ? `?org_id=${orgId}` : ''}`),
      api.get(`/dashboard/charts${orgId ? `?org_id=${orgId}` : ''}`)
    ]).then(([kpiRes, chartRes]) => {
      setKpis(kpiRes.data)
      const data = chartRes.data
      if (!data.sales_trend?.length && !data.revenue_vs_expenses?.length) {
        setIsDemo(true)
        setCharts({
          sales_trend: SAMPLE_SALES,
          revenue_vs_expenses: SAMPLE_FIN,
          inventory_status: [{ name: 'Normal', value: 4 }, { name: 'Low Stock', value: 1 }, { name: 'Overstocked', value: 1 }],
          risk_distribution: [{ name: 'Low', value: 3 }, { name: 'Medium', value: 2 }, { name: 'High', value: 1 }, { name: 'Critical', value: 0 }],
          analysis_by_module: []
        })
      } else {
        setCharts(data)
      }
    }).catch(() => {
      setIsDemo(true)
      setKpis({ total_analyses: 0, active_problems: 0, high_risk_situations: 0, recommendations_generated: 0, inventory_alerts: 0, financial_alerts: 0 })
      setCharts({
        sales_trend: SAMPLE_SALES,
        revenue_vs_expenses: SAMPLE_FIN,
        inventory_status: [{ name: 'Normal', value: 4 }, { name: 'Low Stock', value: 1 }, { name: 'Overstocked', value: 1 }],
        risk_distribution: [{ name: 'Low', value: 3 }, { name: 'Medium', value: 2 }, { name: 'High', value: 1 }, { name: 'Critical', value: 0 }],
        analysis_by_module: []
      })
    })
  }, [user])

  return (
    <Layout title="Management Dashboard">
      {isDemo && (
        <div style={{ background: 'rgba(229,169,61,0.1)', border: '1px solid rgba(229,169,61,0.3)', borderRadius: 12, padding: '12px 18px', marginBottom: 20, display: 'flex', alignItems: 'center', gap: 10 }}>
          <Activity size={18} color="#E5A93D" />
          <span style={{ fontSize: 13, color: '#E5A93D', fontWeight: 600 }}>Showing sample demonstration data. Run expert modules to populate live records.</span>
        </div>
      )}

      {/* KPI Cards */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: 20, marginBottom: 28 }}>
        <KPICard title="Total Analyses" value={kpis?.total_analyses ?? '—'} icon={Activity} color="#526DFF" />
        <KPICard title="Active Problems" value={kpis?.active_problems ?? '—'} icon={AlertTriangle} color="#E56B75" />
        <KPICard title="High-Risk Situations" value={kpis?.high_risk_situations ?? '—'} icon={TrendingDown} color="#C0392B" />
        <KPICard title="Recommendations" value={kpis?.recommendations_generated ?? '—'} icon={CheckCircle} color="#38A982" />
        <KPICard title="Inventory Alerts" value={kpis?.inventory_alerts ?? '—'} icon={Package} color="#E5A93D" />
        <KPICard title="Financial Alerts" value={kpis?.financial_alerts ?? '—'} icon={DollarSign} color="#5799D8" />
      </div>

      {/* Charts Row 1 */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(400px, 1fr))', gap: 24, marginBottom: 24 }}>
        {/* Sales Trend */}
        <div className="neu-raised" style={{ padding: 24 }}>
          <h3 style={{ margin: '0 0 16px', fontSize: 16, fontWeight: 700, color: '#252B3B' }}>Monthly Sales & Marketing Trend</h3>
          <ResponsiveContainer width="100%" height={260}>
            <LineChart data={charts?.sales_trend || []}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(163,177,198,0.3)" />
              <XAxis dataKey="month" tick={{ fontSize: 11, fill: '#7B8497' }} />
              <YAxis tick={{ fontSize: 11, fill: '#7B8497' }} tickFormatter={v => `₹${(v / 1000).toFixed(0)}K`} />
              <Tooltip formatter={v => [`₹${v.toLocaleString()}`, '']} />
              <Legend />
              <Line type="monotone" dataKey="sales" name="Sales" stroke="#526DFF" strokeWidth={3} dot={{ r: 4 }} />
              <Line type="monotone" dataKey="marketing" name="Marketing" stroke="#E5A93D" strokeWidth={2} dot={{ r: 3 }} strokeDasharray="5 5" />
            </LineChart>
          </ResponsiveContainer>
        </div>

        {/* Revenue vs Expenses */}
        <div className="neu-raised" style={{ padding: 24 }}>
          <h3 style={{ margin: '0 0 16px', fontSize: 16, fontWeight: 700, color: '#252B3B' }}>Revenue vs Operating Expenses</h3>
          <ResponsiveContainer width="100%" height={260}>
            <BarChart data={charts?.revenue_vs_expenses || []}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(163,177,198,0.3)" />
              <XAxis dataKey="month" tick={{ fontSize: 11, fill: '#7B8497' }} />
              <YAxis tick={{ fontSize: 11, fill: '#7B8497' }} tickFormatter={v => `₹${(v / 1000).toFixed(0)}K`} />
              <Tooltip formatter={v => [`₹${v.toLocaleString()}`, '']} />
              <Legend />
              <Bar dataKey="revenue" name="Revenue" fill="#526DFF" radius={[4, 4, 0, 0]} />
              <Bar dataKey="expenses" name="Expenses" fill="#E56B75" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Charts Row 2 */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(400px, 1fr))', gap: 24 }}>
        {/* Inventory Status */}
        <div className="neu-raised" style={{ padding: 24 }}>
          <h3 style={{ margin: '0 0 16px', fontSize: 16, fontWeight: 700, color: '#252B3B' }}>Inventory Stock Distribution</h3>
          <ResponsiveContainer width="100%" height={260}>
            <PieChart>
              <Pie data={charts?.inventory_status || []} cx="50%" cy="50%" outerRadius={85} dataKey="value" nameKey="name" label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`} labelLine={false}>
                {(charts?.inventory_status || []).map((e, i) => (
                  <Cell key={i} fill={i === 0 ? '#38A982' : i === 1 ? '#E5A93D' : '#E56B75'} />
                ))}
              </Pie>
              <Tooltip />
              <Legend />
            </PieChart>
          </ResponsiveContainer>
        </div>

        {/* Risk Distribution */}
        <div className="neu-raised" style={{ padding: 24 }}>
          <h3 style={{ margin: '0 0 16px', fontSize: 16, fontWeight: 700, color: '#252B3B' }}>Organizational Risk Classification</h3>
          <ResponsiveContainer width="100%" height={260}>
            <PieChart>
              <Pie data={charts?.risk_distribution || []} cx="50%" cy="50%" outerRadius={85} dataKey="value" nameKey="name" label={({ name, value }) => value > 0 ? `${name}: ${value}` : ''} labelLine={false}>
                {(charts?.risk_distribution || []).map((e, i) => (
                  <Cell key={i} fill={[COLORS.low, COLORS.medium, COLORS.high, COLORS.critical][i]} />
                ))}
              </Pie>
              <Tooltip />
              <Legend />
            </PieChart>
          </ResponsiveContainer>
        </div>
      </div>
    </Layout>
  )
}

