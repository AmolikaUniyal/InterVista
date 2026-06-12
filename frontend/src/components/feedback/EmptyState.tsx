import type { ReactNode } from 'react'
import { Card } from '../ui/Card'

export function EmptyState({ title, description, action }: { title: string; description: string; action?: ReactNode }) {
  return <Card className="empty"><h2>{title}</h2><p className="muted">{description}</p>{action}</Card>
}
