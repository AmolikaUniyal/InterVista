import { LogOut } from 'lucide-react'
import { useAuth } from '../../lib/auth/useAuth'
import { Button } from '../ui/Button'

export function UserMenu() {
  const { user, logout } = useAuth()
  return (
    <div className="user-menu">
      <div className="avatar" aria-hidden="true">{user?.name?.slice(0, 1) ?? 'U'}</div>
      <span>{user?.name ?? 'User'}</span>
      <Button variant="ghost" onClick={logout} aria-label="Log out"><LogOut size={18} /></Button>
    </div>
  )
}
