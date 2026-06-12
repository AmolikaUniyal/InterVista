import { apiClient } from '../../../lib/http/client'
import { env } from '../../../lib/http/env'
import type { AuthSession, AuthUser, LoginPayload, RegisterPayload } from '../types'
import { mockAuthApi } from './mockAuthApi'

function shouldUseMockFallback(error: unknown) {
  return env.mockApiEnabled && typeof error === 'object' && error !== null && 'request' in error
}

export const authApi = {
  async login(payload: LoginPayload) {
    try {
      const { data } = await apiClient.post<AuthSession>('auth/login/', payload)
      return data
    } catch (error) {
      if (shouldUseMockFallback(error)) return mockAuthApi.login(payload)
      throw error
    }
  },
  async register(payload: RegisterPayload) {
    try {
      const { data } = await apiClient.post<AuthSession>('auth/register/', payload)
      return data
    } catch (error) {
      if (shouldUseMockFallback(error)) return mockAuthApi.register(payload)
      throw error
    }
  },
  async me() {
    try {
      const { data } = await apiClient.get<AuthUser>('auth/me/')
      return data
    } catch (error) {
      if (shouldUseMockFallback(error)) return mockAuthApi.me()
      throw error
    }
  },
  async forgotPassword(email: string) {
    await apiClient.post('auth/password/forgot/', { email })
  },
  async resetPassword(payload: { token: string; password: string }) {
    await apiClient.post('auth/password/reset/', payload)
  },
  async verifyEmail(token: string) {
    await apiClient.post('auth/email/verify/', { token })
  },
}
