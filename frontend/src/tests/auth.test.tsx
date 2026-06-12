import { describe, expect, it } from 'vitest'
import { loginSchema } from '../features/amie/schemas/authSchemas'

describe('auth validation', () => {
  it('rejects invalid login payloads', () => {
    expect(loginSchema.safeParse({ email: 'bad', password: 'short' }).success).toBe(false)
  })
})
