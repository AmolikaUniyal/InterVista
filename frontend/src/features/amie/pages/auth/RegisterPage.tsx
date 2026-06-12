import { zodResolver } from '@hookform/resolvers/zod'
import { useState } from 'react'
import { useForm } from 'react-hook-form'
import { Link, useNavigate } from 'react-router-dom'
import { z } from 'zod'
import { Button } from '../../../../components/ui/Button'
import { Input } from '../../../../components/ui/Input'
import { Select } from '../../../../components/ui/Select'
import { useAuth } from '../../../../lib/auth/useAuth'
import { registerSchema } from '../../schemas/authSchemas'
import { FormError } from '../../components/FormError'

type FormValues = z.infer<typeof registerSchema>

export default function RegisterPage() {
  const { register: createAccount } = useAuth()
  const navigate = useNavigate()
  const [error, setError] = useState<unknown>(null)
  const { register, handleSubmit, formState: { errors, isSubmitting } } = useForm<FormValues>({ resolver: zodResolver(registerSchema), defaultValues: { role: 'candidate' } })
  return <form className="auth-card" onSubmit={handleSubmit(async (values) => { try { await createAccount(values); navigate('/dashboard') } catch (err) { setError(err) } })}>
    <h2>Create account</h2><p className="muted">Start structured interview practice.</p>
    <FormError error={error} />
    <Input label="Full name" error={errors.name?.message} {...register('name')} />
    <Input label="Email" type="email" error={errors.email?.message} {...register('email')} />
    <Input label="Password" type="password" error={errors.password?.message} {...register('password')} />
    <Select label="Role" options={[{ label: 'Candidate', value: 'candidate' }, { label: 'Admin', value: 'admin' }]} error={errors.role?.message} {...register('role')} />
    <Button isLoading={isSubmitting} type="submit">Register</Button>
    <p className="muted">Already have an account? <Link to="/login">Sign in</Link></p>
  </form>
}
