import { zodResolver } from '@hookform/resolvers/zod'
import { useForm } from 'react-hook-form'
import { z } from 'zod'
import { Button } from '../../../../components/ui/Button'
import { Input } from '../../../../components/ui/Input'
import { showToast } from '../../../../components/feedback/Toaster'
import { authApi } from '../../api/authApi'
import { forgotPasswordSchema } from '../../schemas/authSchemas'

type FormValues = z.infer<typeof forgotPasswordSchema>

export default function ForgotPasswordPage() {
  const { register, handleSubmit, formState: { errors, isSubmitting } } = useForm<FormValues>({ resolver: zodResolver(forgotPasswordSchema) })
  return <form className="auth-card" onSubmit={handleSubmit(async ({ email }) => { await authApi.forgotPassword(email); showToast('Password reset email sent.') })}>
    <h2>Reset access</h2><p className="muted">We will send a secure reset link.</p>
    <Input label="Email" type="email" error={errors.email?.message} {...register('email')} />
    <Button isLoading={isSubmitting}>Send reset link</Button>
  </form>
}
