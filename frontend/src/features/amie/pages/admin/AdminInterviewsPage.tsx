import { Download } from 'lucide-react'
import { Button } from '../../../../components/ui/Button'
import { Card } from '../../../../components/ui/Card'
import { Select } from '../../../../components/ui/Select'
import { InterviewTable } from '../../components/InterviewTable'
import { useInterviews } from '../../hooks/useAmieQueries'

export default function AdminInterviewsPage() {
  const { data } = useInterviews()
  return <section className="stack"><div className="page-heading"><div><h1>Interview Management</h1><p className="muted">Review interview records, filter sessions, and export data.</p></div><Button variant="secondary"><Download size={16} />Export data</Button></div><Card><div className="toolbar"><Select aria-label="Filter records" options={[{ label: 'All records', value: 'all' }, { label: 'Completed', value: 'completed' }, { label: 'In progress', value: 'in_progress' }]} /></div><InterviewTable interviews={data?.results ?? []} /></Card></section>
}
