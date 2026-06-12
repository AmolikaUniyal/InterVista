import { Modal } from '../ui/Modal'

export function AlertDialog({ open, title, message, onClose }: { open: boolean; title: string; message: string; onClose: () => void }) {
  return <Modal open={open} title={title} onClose={onClose}><p>{message}</p></Modal>
}
