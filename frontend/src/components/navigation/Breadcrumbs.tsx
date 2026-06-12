import { Link, useLocation } from 'react-router-dom'

export function Breadcrumbs() {
  const parts = useLocation().pathname.split('/').filter(Boolean)
  return (
    <nav className="breadcrumbs" aria-label="Breadcrumb">
      <Link to="/dashboard">Home</Link>
      {parts.map((part, index) => {
        const to = `/${parts.slice(0, index + 1).join('/')}`
        return <Link key={to} to={to}>{part.replaceAll('-', ' ')}</Link>
      })}
    </nav>
  )
}
