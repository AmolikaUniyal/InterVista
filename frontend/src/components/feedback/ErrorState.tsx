import { mapApiError } from '../../lib/http/errors'
import { Card } from '../ui/Card'

export function ErrorState({ error }: { error: unknown }) {
  const mapped = mapApiError(error)
  return <Card className="error-state"><h2>Something needs attention</h2><p>{mapped.message}</p>{mapped.requestId && <small>Request ID: {mapped.requestId}</small>}</Card>
}
