/* eslint-disable react-refresh/only-export-components */
import { createContext, useEffect, useMemo, useState, type ReactNode } from 'react'
import { useQueryClient } from '@tanstack/react-query'
import { authApi } from '../../features/amie/api/authApi'
import type { AuthUser, LoginPayload, RegisterPayload } from '../../features/amie/types'
import { tokenStorage } from '../http/tokenStorage'
import { analytics } from '../analytics/analytics'

type AuthContextValue = {
  user: AuthUser | null
  isBootstrapping: boolean
  login: (payload: LoginPayload) => Promise<void>
  register: (payload: RegisterPayload) => Promise<void>
  logout: () => void
  setUser: (user: AuthUser | null) => void
}

export const AuthContext = createContext<AuthContextValue | null>(null)

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<AuthUser | null>(null)
  const [isBootstrapping, setIsBootstrapping] = useState(true)
  const queryClient = useQueryClient()

  useEffect(() => {
    const restore = async () => {
      if (!tokenStorage.getAccessToken()) {
        setIsBootstrapping(false)
        return
      }
      try {
        setUser(await authApi.me())
      } catch {
        tokenStorage.clear()
      } finally {
        setIsBootstrapping(false)
      }
    }
    restore()

    const onUnauthorized = () => {
      setUser(null)
      queryClient.clear()
    }
    window.addEventListener('amie:unauthorized', onUnauthorized)
    return () => window.removeEventListener('amie:unauthorized', onUnauthorized)
  }, [queryClient])

  const value = useMemo<AuthContextValue>(
    () => ({
      user,
      isBootstrapping,
      setUser,
      login: async (payload) => {
        const session = await authApi.login(payload)
        tokenStorage.setTokens(session.tokens)
        setUser(session.user)
        analytics.track('login', { role: session.user.role })
      },
      register: async (payload) => {
        const session = await authApi.register(payload)
        tokenStorage.setTokens(session.tokens)
        setUser(session.user)
      },
      logout: () => {
        tokenStorage.clear()
        setUser(null)
        queryClient.clear()
      },
    }),
    [isBootstrapping, queryClient, user],
  )

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}
