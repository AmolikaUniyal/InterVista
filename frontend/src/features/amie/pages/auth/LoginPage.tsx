import { zodResolver } from '@hookform/resolvers/zod'
import { useState } from 'react'
import { useForm } from 'react-hook-form'
import { Link, useLocation, useNavigate } from 'react-router-dom'
import { z } from 'zod'
import { Button } from '../../../../components/ui/Button'
import { Input } from '../../../../components/ui/Input'
import { useAuth } from '../../../../lib/auth/useAuth'
import { loginSchema } from '../../schemas/authSchemas'
import { FormError } from '../../components/FormError'

type FormValues = z.infer<typeof loginSchema>

export default function LoginPage() {
  const { login } = useAuth()
  const navigate = useNavigate()
  const location = useLocation()
  const [error, setError] = useState<unknown>(null)
  const { register, handleSubmit, formState: { errors, isSubmitting } } = useForm<FormValues>({ resolver: zodResolver(loginSchema) })
  const from = (location.state as { from?: Location })?.from?.pathname ?? '/dashboard'

  return <form className="auth-card" onSubmit={handleSubmit(async (values) => { try { await login(values); navigate(from, { replace: true }) } catch (err) { setError(err) } })}>
    <h2>Sign in</h2><p className="muted">Continue to your AMIE workspace.</p>
    <FormError error={error} />
    <Input label="Email" type="email" autoComplete="email" error={errors.email?.message} {...register('email')} />
    <Input label="Password" type="password" autoComplete="current-password" error={errors.password?.message} {...register('password')} />
    <Button isLoading={isSubmitting} type="submit">Login</Button>
    <p className="muted"><Link to="/forgot-password">Forgot password?</Link> New here? <Link to="/register">Create account</Link></p>
  </form>
}
