import { mapApiError } from '../../../lib/http/errors'

export function FormError({ error }: { error: unknown }) {
  if (!error) return null
  const mapped = mapApiError(error)
  return <div className="form-error" role="alert">{mapped.message}{mapped.requestId && <small>Request ID: {mapped.requestId}</small>}</div>
}
