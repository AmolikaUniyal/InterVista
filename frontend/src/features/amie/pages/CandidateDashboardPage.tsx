import { BarChart, Bar, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { Brain, CalendarCheck, Trophy } from 'lucide-react'
import { Button } from '../../../components/ui/Button'
import { Card } from '../../../components/ui/Card'
import { ErrorState } from '../../../components/feedback/ErrorState'
import { InterviewTable } from '../components/InterviewTable'
import { MetricCard } from '../components/MetricCard'
import { useCandidateDashboard } from '../hooks/useAmieQueries'

export default function CandidateDashboardPage() {
  const { data, error, isError } = useCandidateDashboard()
  if (isError) return <ErrorState error={error} />
  return <section className="stack"><div className="page-heading"><div><h1>Candidate Dashboard</h1><p className="muted">Track readiness, recent practice, and next best sessions.</p></div><Button onClick={() => location.assign('/interviews/setup')}>Start interview</Button></div>
    <div className="metrics"><MetricCard label="Total interviews" value={data?.metrics.totalInterviews} icon={<CalendarCheck />} /><MetricCard label="Average score" value={`${data?.metrics.averageScore}%`} icon={<Trophy />} /><MetricCard label="Recommendations" value={data?.recommendations.length} icon={<Brain />} /></div>
    <div className="grid-2"><Card><h2>Progress chart</h2><ResponsiveContainer height={260}><BarChart data={data?.progress}><CartesianGrid strokeDasharray="3 3" /><XAxis dataKey="label" /><YAxis /><Tooltip /><Bar dataKey="score" fill="#2563eb" radius={[4, 4, 0, 0]} /></BarChart></ResponsiveContainer></Card><Card><h2>Upcoming practice recommendations</h2><ul className="clean-list">{data?.recommendations.map((item) => <li key={item}>{item}</li>)}</ul></Card></div>
    <Card><h2>Recent interviews</h2><InterviewTable interviews={data?.recentInterviews ?? []} /></Card>
  </section>
}
