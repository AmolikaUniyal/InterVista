import { CalendarCheck, CheckCircle2, TrendingUp, Trophy } from 'lucide-react'
import { Button } from '../../../components/ui/Button'
import { Card } from '../../../components/ui/Card'
import { ErrorState } from '../../../components/feedback/ErrorState'
import { InterviewTable } from '../components/InterviewTable'
import { MetricCard } from '../components/MetricCard'
import { useCandidateDashboard } from '../hooks/useAmieQueries'

export default function CandidateDashboardPage() {
  const { data, error, isError } = useCandidateDashboard()
  if (isError) return <ErrorState error={error} />
  return (
    <section className="stack">
      <div className="page-heading">
        <div>
          <h1>Candidate Dashboard</h1>
          <p className="muted">Track interview volume, score progress, and recent completed sessions.</p>
        </div>
        <Button onClick={() => location.assign('/interviews/setup')}>Start interview</Button>
      </div>

      <div className="metrics">
        <MetricCard label="Total interviews" value={data?.total_interviews} icon={<CalendarCheck />} />
        <MetricCard label="Completed" value={data?.completed_interviews} icon={<CheckCircle2 />} />
        <MetricCard label="Average score" value={data ? `${data.average_score.toFixed(1)}%` : undefined} icon={<Trophy />} />
        <MetricCard label="Improvement" value={data ? `${data.improvement_score.toFixed(1)}%` : undefined} icon={<TrendingUp />} />
      </div>

      <div className="grid-2">
        <Card>
          <h2>Performance note</h2>
          <p className="muted">
            Improvement is calculated from the earliest and latest completed interview scores currently available.
          </p>
        </Card>
        <Card>
          <h2>Recent completed sessions</h2>
          <InterviewTable interviews={data?.recent_sessions ?? []} />
        </Card>
      </div>
    </section>
  )
}
