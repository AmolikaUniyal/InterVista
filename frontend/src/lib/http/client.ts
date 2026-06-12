import axios, { AxiosError, type InternalAxiosRequestConfig } from 'axios'
import { env } from './env'
import { tokenStorage } from './tokenStorage'

type RetryConfig = InternalAxiosRequestConfig & { _retry?: boolean }

export const apiClient = axios.create({
  baseURL: env.apiBaseUrl,
  timeout: 20_000,
  headers: { 'Content-Type': 'application/json' },
})

apiClient.interceptors.request.use((config) => {
  const token = tokenStorage.getAccessToken()
  if (token) config.headers.Authorization = `Bearer ${token}`
  return config
})

let refreshPromise: Promise<string> | null = null

async function refreshAccessToken() {
  const refresh = tokenStorage.getRefreshToken()
  if (!refresh) throw new Error('Missing refresh token')

  refreshPromise ??= axios
    .post<{ access: string }>(`${env.apiBaseUrl}auth/token/refresh/`, { refresh })
    .then((response) => {
      const access = response.data.access
      tokenStorage.setTokens({ access, refresh })
      return access
    })
    .finally(() => {
      refreshPromise = null
    })

  return refreshPromise
}

apiClient.interceptors.response.use(
  (response) => response,
  async (error: AxiosError) => {
    const original = error.config as RetryConfig | undefined

    if (error.response?.status === 401 && original && !original._retry) {
      original._retry = true
      try {
        const access = await refreshAccessToken()
        original.headers.Authorization = `Bearer ${access}`
        return apiClient(original)
      } catch (refreshError) {
        tokenStorage.clear()
        window.dispatchEvent(new CustomEvent('amie:unauthorized'))
        return Promise.reject(refreshError)
      }
    }

    return Promise.reject(error)
  },
)
