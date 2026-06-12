import { Navigate, useLocation } from 'react-router-dom'
import type { ReactNode } from 'react'
import { useAuth } from '../../lib/auth/useAuth'
import type { UserRole } from '../../features/amie/types'
import { Spinner } from '../../components/ui/Spinner'

export function ProtectedRoute({
  allowedRoles,
  children,
}: {
  allowedRoles?: UserRole[]
  children: ReactNode
}) {
  const location = useLocation()
  const { user, isBootstrapping } = useAuth()

  if (isBootstrapping) {
    return (
      <div className="grid min-h-screen place-items-center">
        <Spinner label="Restoring session" />
      </div>
    )
  }

  if (!user) return <Navigate to="/login" replace state={{ from: location }} />
  if (allowedRoles && !allowedRoles.includes(user.role)) return <Navigate to="/dashboard" replace />

  return <>{children}</>
}
