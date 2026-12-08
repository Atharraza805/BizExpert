import { Routes, Route, Navigate } from 'react-router-dom'
import { useAuth } from './context/AuthContext'
import Login from './pages/Login'
import Register from './pages/Register'
import Dashboard from './pages/Dashboard'
import InventoryAssistant from './pages/InventoryAssistant'
import FinancialAssistant from './pages/FinancialAssistant'
import EmployeeAssistant from './pages/EmployeeAssistant'
import SalesAssistant from './pages/SalesAssistant'
import RiskAnalysis from './pages/RiskAnalysis'
import KnowledgeBase from './pages/KnowledgeBase'
import AnalysisHistory from './pages/AnalysisHistory'
import Reports from './pages/Reports'
import Consultation from './pages/Consultation'
import Notifications from './pages/Notifications'
import UserManagement from './pages/UserManagement'
import Settings from './pages/Settings'
import Profile from './pages/Profile'

function PrivateRoute({ children, roles }) {
  const { user, loading } = useAuth()
  if (loading) {
    return (
      <div style={{
        display: 'flex', alignItems: 'center', justifyContent: 'center',
        height: '100vh', background: '#E8ECF2', fontSize: 16, color: '#526DFF', fontWeight: 700
      }}>
        Initializing BizExpert Expert System...
      </div>
    )
  }
  if (!user) return <Navigate to="/login" replace />
  if (roles && !roles.includes(user.role)) return <Navigate to="/dashboard" replace />
  return children
}

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />
      <Route path="/dashboard" element={<PrivateRoute><Dashboard /></PrivateRoute>} />
      <Route path="/inventory" element={<PrivateRoute><InventoryAssistant /></PrivateRoute>} />
      <Route path="/financial" element={<PrivateRoute roles={['admin', 'manager']}><FinancialAssistant /></PrivateRoute>} />
      <Route path="/employees" element={<PrivateRoute roles={['admin', 'manager']}><EmployeeAssistant /></PrivateRoute>} />
      <Route path="/sales" element={<PrivateRoute roles={['admin', 'manager']}><SalesAssistant /></PrivateRoute>} />
      <Route path="/risks" element={<PrivateRoute roles={['admin', 'manager']}><RiskAnalysis /></PrivateRoute>} />
      <Route path="/knowledge-base" element={<PrivateRoute roles={['admin']}><KnowledgeBase /></PrivateRoute>} />
      <Route path="/analysis-history" element={<PrivateRoute roles={['admin', 'manager']}><AnalysisHistory /></PrivateRoute>} />
      <Route path="/reports" element={<PrivateRoute roles={['admin', 'manager']}><Reports /></PrivateRoute>} />
      <Route path="/consultation" element={<PrivateRoute roles={['admin', 'manager']}><Consultation /></PrivateRoute>} />
      <Route path="/notifications" element={<PrivateRoute><Notifications /></PrivateRoute>} />
      <Route path="/users" element={<PrivateRoute roles={['admin']}><UserManagement /></PrivateRoute>} />
      <Route path="/settings" element={<PrivateRoute roles={['admin', 'manager']}><Settings /></PrivateRoute>} />
      <Route path="/profile" element={<PrivateRoute><Profile /></PrivateRoute>} />
      <Route path="/" element={<Navigate to="/dashboard" replace />} />
      <Route path="*" element={<Navigate to="/dashboard" replace />} />
    </Routes>
  )
}
