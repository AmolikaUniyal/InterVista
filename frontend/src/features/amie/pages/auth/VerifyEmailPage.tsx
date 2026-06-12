import { useSearchParams } from 'react-router-dom'
import { useMutation } from '@tanstack/react-query'
import { Button } from '../../../../components/ui/Button'
import { authApi } from '../../api/authApi'

export default function VerifyEmailPage() {
  const [params] = useSearchParams()
  const token = params.get('token') ?? ''
  const mutation = useMutation({ mutationFn: () => authApi.verifyEmail(token) })
  return <section className="auth-card"><h2>Verify email</h2><p className="muted">Confirm this email address to unlock your account.</p><Button disabled={!token} isLoading={mutation.isPending} onClick={() => mutation.mutate()}>Verify email</Button>{mutation.isSuccess && <p className="success">Email verified.</p>}</section>
}
