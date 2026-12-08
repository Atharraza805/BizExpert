import { Link, useLocation } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import {
  LayoutDashboard, Package, DollarSign, Users, TrendingUp,
  AlertTriangle, BookOpen, History, FileText, MessageSquare,
  UserCog, Settings, LogOut, ChevronLeft, ChevronRight, Bell
} from 'lucide-react'

const navItems = [
  { path: '/dashboard', icon: LayoutDashboard, label: 'Dashboard', roles: ['admin', 'manager', 'employee'] },
  { path: '/inventory', icon: Package, label: 'Inventory Assistant', roles: ['admin', 'manager', 'employee'] },
  { path: '/financial', icon: DollarSign, label: 'Financial Assistant', roles: ['admin', 'manager'] },
  { path: '/employees', icon: Users, label: 'Employee Assistant', roles: ['admin', 'manager'] },
  { path: '/sales', icon: TrendingUp, label: 'Sales & Marketing', roles: ['admin', 'manager'] },
  { path: '/risks', icon: AlertTriangle, label: 'Risk Analysis', roles: ['admin', 'manager'] },
  { path: '/knowledge-base', icon: BookOpen, label: 'Knowledge Base', roles: ['admin'] },
  { path: '/analysis-history', icon: History, label: 'Analysis History', roles: ['admin', 'manager'] },
  { path: '/reports', icon: FileText, label: 'Reports', roles: ['admin', 'manager'] },
  { path: '/consultation', icon: MessageSquare, label: 'Consultation', roles: ['admin', 'manager'] },
  { path: '/notifications', icon: Bell, label: 'Notifications', roles: ['admin', 'manager', 'employee'] },
  { path: '/users', icon: UserCog, label: 'User Management', roles: ['admin'] },
  { path: '/settings', icon: Settings, label: 'Settings', roles: ['admin', 'manager'] },
]

export default function Sidebar({ collapsed, onToggle }) {
  const location = useLocation()
  const { user, logout } = useAuth()

  const allowed = navItems.filter(item => !user || item.roles.includes(user.role))

  return (
    <aside className={`sidebar ${collapsed ? 'collapsed' : ''}`}>
      <div style={{ padding: '20px 16px 16px', display: 'flex', alignItems: 'center', gap: 12, borderBottom: '1px solid rgba(163,177,198,0.2)' }}>
        {!collapsed && (
          <div style={{ flex: 1 }}>
            <div style={{ fontSize: 20, fontWeight: 800, color: '#526DFF', letterSpacing: -0.5 }}>BizExpert</div>
            <div style={{ fontSize: 10, color: '#7B8497', fontWeight: 500, letterSpacing: 1 }}>EXPERT SYSTEM</div>
          </div>
        )}
        {collapsed && <div style={{ fontSize: 20, fontWeight: 800, color: '#526DFF' }}>B</div>}
        <button
          onClick={onToggle}
          className="neu-btn"
          style={{ padding: '6px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}
        >
          {collapsed ? <ChevronRight size={16} /> : <ChevronLeft size={16} />}
        </button>
      </div>

      <nav style={{ padding: '12px 0', flex: 1, overflowY: 'auto', maxHeight: 'calc(100vh - 160px)' }}>
        {allowed.map(item => {
          const active = location.pathname === item.path
          return (
            <Link
              key={item.path}
              to={item.path}
              className={`nav-item ${active ? 'active' : ''}`}
              title={collapsed ? item.label : ''}
            >
              <item.icon size={18} style={{ flexShrink: 0 }} color={active ? '#526DFF' : '#7B8497'} />
              {!collapsed && <span>{item.label}</span>}
            </Link>
          )
        })}
      </nav>

      {user && (
        <div style={{ padding: '16px', borderTop: '1px solid rgba(163,177,198,0.2)' }}>
          {!collapsed && (
            <div style={{ marginBottom: 10 }}>
              <div style={{ fontSize: 13, fontWeight: 600, color: '#252B3B' }}>{user.full_name}</div>
              <div style={{ fontSize: 11, color: '#526DFF', textTransform: 'uppercase', fontWeight: 600 }}>{user.role}</div>
            </div>
          )}
          <button
            onClick={logout}
            className="neu-btn"
            style={{ width: '100%', padding: '8px 12px', display: 'flex', alignItems: 'center', gap: 8, color: '#E56B75' }}
          >
            <LogOut size={16} />
            {!collapsed && <span style={{ fontSize: 13, fontWeight: 500 }}>Logout</span>}
          </button>
        </div>
      )}
    </aside>
  )
}
