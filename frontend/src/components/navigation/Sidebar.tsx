import { NavLink } from 'react-router-dom'
import { BarChart3, Brain, History, LayoutDashboard, Settings, Shield, User } from 'lucide-react'
import { useAuth } from '../../lib/auth/useAuth'

const candidate = [
  { to: '/dashboard', label: 'Dashboard', icon: LayoutDashboard },
  { to: '/interviews/setup', label: 'Mock Interview', icon: Brain },
  { to: '/history', label: 'History', icon: History },
  { to: '/analytics', label: 'Analytics', icon: BarChart3 },
  { to: '/profile', label: 'Profile', icon: User },
]
const admin = [
  { to: '/admin', label: 'Admin', icon: Shield },
  { to: '/admin/users', label: 'Users', icon: User },
  { to: '/admin/interviews', label: 'Records', icon: History },
  { to: '/admin/questions', label: 'Questions', icon: Settings },
]

export function Sidebar() {
  const { user } = useAuth()
  const items = user?.role === 'admin' ? [...candidate, ...admin] : candidate
  return (
    <aside className="sidebar" aria-label="Primary navigation">
      <div className="brand">AMIE</div>
      <nav>{items.map(({ to, label, icon: Icon }) => <NavLink key={to} to={to} className={({ isActive }) => isActive ? 'active' : ''}><Icon size={18} aria-hidden="true" />{label}</NavLink>)}</nav>
    </aside>
  )
}
