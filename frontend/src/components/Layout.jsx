import { useState } from 'react'
import Sidebar from './Sidebar'
import TopNav from './TopNav'

export default function Layout({ title, children }) {
  const [collapsed, setCollapsed] = useState(false)

  return (
    <div style={{ display: 'flex', width: '100%', minHeight: '100vh', position: 'relative' }}>
      <Sidebar collapsed={collapsed} onToggle={() => setCollapsed(!collapsed)} />
      <div className={`main-content ${collapsed ? 'sidebar-collapsed' : ''}`}>
        <TopNav title={title} />
        <main style={{ padding: '24px 28px', minHeight: 'calc(100vh - 65px)', width: '100%' }}>
          {children}
        </main>
      </div>
    </div>
  )
}
