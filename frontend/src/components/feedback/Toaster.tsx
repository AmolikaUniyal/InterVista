/* eslint-disable react-refresh/only-export-components */
import { useEffect, useState } from 'react'

type Toast = { id: number; message: string; type: 'success' | 'error' }

export function showToast(message: string, type: Toast['type'] = 'success') {
  window.dispatchEvent(new CustomEvent('amie:toast', { detail: { message, type } }))
}

export function Toaster() {
  const [toasts, setToasts] = useState<Toast[]>([])
  useEffect(() => {
    const onToast = (event: Event) => {
      const detail = (event as CustomEvent<Omit<Toast, 'id'>>).detail
      const id = Date.now()
      setToasts((items) => [...items, { id, ...detail }])
      window.setTimeout(() => setToasts((items) => items.filter((item) => item.id !== id)), 3500)
    }
    window.addEventListener('amie:toast', onToast)
    return () => window.removeEventListener('amie:toast', onToast)
  }, [])
  return <div className="toast-region" aria-live="polite">{toasts.map((toast) => <div key={toast.id} className={`toast toast-${toast.type}`}>{toast.message}</div>)}</div>
}
