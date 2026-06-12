import type { ReactNode } from 'react'
import { Card } from '../../../components/ui/Card'

export function MetricCard({ label, value, icon }: { label: string; value: ReactNode; icon?: ReactNode }) {
  return <Card className="metric"><div className="metric-icon">{icon}</div><span>{label}</span><strong>{value}</strong></Card>
}
