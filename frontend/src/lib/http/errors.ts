import axios from 'axios'

export type AppError = {
  status: number
  message: string
  requestId?: string
  fieldErrors?: Record<string, string>
}

export function mapApiError(error: unknown): AppError {
  if (!axios.isAxiosError(error)) {
    return { status: 0, message: error instanceof Error ? error.message : 'Something went wrong.' }
  }

  const status = error.response?.status ?? 0
  const data = error.response?.data as
    | { detail?: string; message?: string; errors?: Record<string, string[]> }
    | undefined
  const requestId =
    error.response?.headers?.['x-request-id'] ?? error.response?.headers?.['x-correlation-id']

  if (!error.response) {
    return {
      status,
      message:
        'AMIE API is not reachable. Start the Django server on http://localhost:8000 or update VITE_API_BASE_URL.',
    }
  }

  const fieldErrors = data?.errors
    ? Object.fromEntries(Object.entries(data.errors).map(([key, value]) => [key, value.join(' ')]))
    : undefined

  return {
    status,
    requestId,
    fieldErrors,
    message:
      data?.detail ??
      data?.message ??
      (status === 401
        ? 'Your session expired. Please sign in again.'
        : 'We could not complete that request.'),
  }
}
