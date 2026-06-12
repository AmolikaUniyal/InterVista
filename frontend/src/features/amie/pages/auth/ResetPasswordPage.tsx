import { zodResolver } from '@hookform/resolvers/zod'
import { useForm } from 'react-hook-form'
import { z } from 'zod'
import { Button } from '../../../../components/ui/Button'
import { Input } from '../../../../components/ui/Input'
import { showToast } from '../../../../components/feedback/Toaster'
import { authApi } from '../../api/authApi'
import { resetPasswordSchema } from '../../schemas/authSchemas'

type FormValues = z.infer<typeof resetPasswordSchema>

export default function ResetPasswordPage() {
  const { register, handleSubmit, formState: { errors, isSubmitting } } = useForm<FormValues>({ resolver: zodResolver(resetPasswordSchema) })
  return <form className="auth-card" onSubmit={handleSubmit(async ({ token, password }) => { await authApi.resetPassword({ token, password }); showToast('Password updated.') })}>
    <h2>Choose a new password</h2>
    <Input label="Reset token" error={errors.token?.message} {...register('token')} />
    <Input label="New password" type="password" error={errors.password?.message} {...register('password')} />
    <Input label="Confirm password" type="password" error={errors.confirmPassword?.message} {...register('confirmPassword')} />
    <Button isLoading={isSubmitting}>Update password</Button>
  </form>
}
