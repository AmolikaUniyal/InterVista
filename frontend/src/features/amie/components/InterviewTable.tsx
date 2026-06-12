import { Badge } from '../../../components/ui/Badge'
import { DataTable } from '../../../components/ui/Table'
import { formatDate, formatMinutes } from '../../../lib/utils'
import type { Interview } from '../types'

export function InterviewTable({ interviews }: { interviews: Interview[] }) {
  return <DataTable rows={interviews} getKey={(row) => row.id} columns={[
    { header: 'Date', cell: (row) => formatDate(row.date) },
    { header: 'Domain', cell: (row) => row.domain },
    { header: 'Score', cell: (row) => `${row.score}%` },
    { header: 'Duration', cell: (row) => formatMinutes(row.duration) },
    { header: 'Status', cell: (row) => <Badge>{row.status.replace('_', ' ')}</Badge> },
  ]} />
}
