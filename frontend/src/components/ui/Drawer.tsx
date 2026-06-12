import type { ReactNode } from 'react'
import { Modal } from './Modal'

export function Drawer(props: { open: boolean; title: string; children: ReactNode; onClose: () => void }) {
  return <Modal {...props} />
}
