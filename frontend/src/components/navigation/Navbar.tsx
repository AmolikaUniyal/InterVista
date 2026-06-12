import { Menu, Search } from 'lucide-react'
import { UserMenu } from './UserMenu'

export function Navbar() {
  return (
    <header className="navbar">
      <button className="icon-btn" aria-label="Open navigation"><Menu size={20} /></button>
      <label className="search"><Search size={18} aria-hidden="true" /><input aria-label="Search AMIE" placeholder="Search interviews, users, questions" /></label>
      <UserMenu />
    </header>
  )
}
