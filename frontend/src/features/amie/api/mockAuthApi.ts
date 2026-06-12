import type { AuthSession, AuthUser, LoginPayload, RegisterPayload } from '../types'

const MOCK_USER_KEY = 'amie.mockUser'

function buildTokens(user: AuthUser) {
  const encoded = btoa(JSON.stringify({ sub: user.id, role: user.role, iat: Date.now() }))
  return {
    access: `mock-access.${encoded}`,
    refresh: `mock-refresh.${encoded}`,
  }
}

function readUser() {
  const raw = localStorage.getItem(MOCK_USER_KEY)
  return raw ? (JSON.parse(raw) as AuthUser) : null
}

function writeUser(user: AuthUser) {
  localStorage.setItem(MOCK_USER_KEY, JSON.stringify(user))
}

export const mockAuthApi = {
  login(payload: LoginPayload): AuthSession {
    const user =
      readUser() ??
      ({
        id: crypto.randomUUID(),
        name: payload.email.split('@')[0] || 'Candidate User',
        email: payload.email,
        role: 'candidate',
      } satisfies AuthUser)

    writeUser(user)
    return { user, tokens: buildTokens(user) }
  },
  register(payload: RegisterPayload): AuthSession {
    const user: AuthUser = {
      id: crypto.randomUUID(),
      name: payload.name,
      email: payload.email,
      role: payload.role,
    }
    writeUser(user)
    return { user, tokens: buildTokens(user) }
  },
  me(): AuthUser {
    const user = readUser()
    if (!user) throw new Error('No mock user session')
    return user
  },
}
