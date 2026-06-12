import { Outlet } from 'react-router-dom'
import { Navbar } from '../../components/navigation/Navbar'
import { Sidebar } from '../../components/navigation/Sidebar'
import { Breadcrumbs } from '../../components/navigation/Breadcrumbs'

export function AppLayout() {
  return (
    <div className="app-shell">
      <Sidebar />
      <div className="app-main">
        <Navbar />
        <main className="page-shell">
          <Breadcrumbs />
          <Outlet />
        </main>
      </div>
    </div>
  )
}
