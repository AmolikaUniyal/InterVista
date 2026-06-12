import { useMemo, useState } from 'react'
import { Card } from '../../../components/ui/Card'
import { Input } from '../../../components/ui/Input'
import { Pagination } from '../../../components/ui/Pagination'
import { Select } from '../../../components/ui/Select'
import { InterviewTable } from '../components/InterviewTable'
import { useInterviews } from '../hooks/useAmieQueries'

export default function HistoryPage() {
  const [query, setQuery] = useState('')
  const [status, setStatus] = useState('all')
  const [sort, setSort] = useState('date')
  const [page, setPage] = useState(1)
  const { data } = useInterviews({ page, search: query, status })
  const rows = useMemo(() => [...(data?.results ?? [])].filter((row) => status === 'all' || row.status === status).filter((row) => row.domain.toLowerCase().includes(query.toLowerCase())).sort((a, b) => sort === 'score' ? b.score - a.score : b.date.localeCompare(a.date)), [data, query, sort, status])
  return <section className="stack"><h1>Interview History</h1><Card><div className="toolbar"><Input aria-label="Search history" placeholder="Search by domain" value={query} onChange={(event) => setQuery(event.target.value)} /><Select aria-label="Filter status" options={[{ label: 'All statuses', value: 'all' }, { label: 'Completed', value: 'completed' }, { label: 'Scheduled', value: 'scheduled' }]} value={status} onChange={(event) => setStatus(event.target.value)} /><Select aria-label="Sort history" options={[{ label: 'Newest', value: 'date' }, { label: 'Highest score', value: 'score' }]} value={sort} onChange={(event) => setSort(event.target.value)} /></div><InterviewTable interviews={rows} /><Pagination page={page} totalPages={Math.max(1, Math.ceil((data?.count ?? 0) / 10))} onPageChange={setPage} /></Card></section>
}
