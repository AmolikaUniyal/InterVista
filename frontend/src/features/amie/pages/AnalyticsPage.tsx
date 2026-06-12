import { Bar, BarChart, CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { Card } from '../../../components/ui/Card'
import { useAnalytics } from '../hooks/useAmieQueries'

export default function AnalyticsPage() {
  const { data } = useAnalytics()
  return <section className="stack"><h1>Analytics</h1><div className="grid-3"><Card><h2>Performance trends</h2><ResponsiveContainer height={280}><LineChart data={data?.trends}><CartesianGrid strokeDasharray="3 3" /><XAxis dataKey="label" /><YAxis /><Tooltip /><Line dataKey="score" stroke="#2563eb" strokeWidth={2} /></LineChart></ResponsiveContainer></Card><Card><h2>Domain performance</h2><ResponsiveContainer height={280}><BarChart data={data?.domains}><XAxis dataKey="domain" /><YAxis /><Tooltip /><Bar dataKey="score" fill="#0f766e" /></BarChart></ResponsiveContainer></Card><Card><h2>Skill analysis</h2><ResponsiveContainer height={280}><BarChart data={data?.skills} layout="vertical"><XAxis type="number" /><YAxis type="category" dataKey="skill" width={110} /><Tooltip /><Bar dataKey="value" fill="#7c3aed" /></BarChart></ResponsiveContainer></Card></div></section>
}
