import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { useMemo, type ReactNode } from 'react'
import { AuthProvider } from '../../lib/auth/AuthProvider'
import { Toaster } from '../../components/feedback/Toaster'
import { mapApiError } from '../../lib/http/errors'

export function AppProviders({ children }: { children: ReactNode }) {
  const queryClient = useMemo(
    () =>
      new QueryClient({
        defaultOptions: {
          queries: {
            staleTime: 60_000,
            retry: (failureCount, error) => {
              const mapped = mapApiError(error)
              return mapped.status >= 500 && failureCount < 2
            },
          },
        },
      }),
    [],
  )

  return (
    <QueryClientProvider client={queryClient}>
      <AuthProvider>
        {children}
        <Toaster />
      </AuthProvider>
    </QueryClientProvider>
  )
}
