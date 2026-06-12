import { Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis, CartesianGrid } from 'recharts'
import { Activity, Users, Video, Gauge } from 'lucide-react'
import { Card } from '../../../components/ui/Card'
import { MetricCard } from '../components/MetricCard'
import { useAdminDashboard } from '../hooks/useAmieQueries'

export default function AdminDashboardPage() {
  const { data } = useAdminDashboard()
  return <section className="stack"><div className="page-heading"><div><h1>Admin Dashboard</h1><p className="muted">Operational view of users, interviews, active sessions, and usage trends.</p></div></div>
    <div className="metrics"><MetricCard label="Total users" value={data?.metrics.totalUsers} icon={<Users />} /><MetricCard label="Total interviews" value={data?.metrics.totalInterviews} icon={<Video />} /><MetricCard label="Active sessions" value={data?.metrics.activeSessions} icon={<Activity />} /><MetricCard label="Average score" value={`${data?.metrics.averageScore}%`} icon={<Gauge />} /></div>
    <Card><h2>System analytics</h2><ResponsiveContainer height={320}><LineChart data={data?.analytics}><CartesianGrid strokeDasharray="3 3" /><XAxis dataKey="label" /><YAxis /><Tooltip /><Line dataKey="users" stroke="#0f766e" strokeWidth={2} /><Line dataKey="interviews" stroke="#2563eb" strokeWidth={2} /></LineChart></ResponsiveContainer></Card>
  </section>
}
