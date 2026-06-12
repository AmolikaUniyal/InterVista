import { Bar, BarChart, CartesianGrid, Line, LineChart, PolarAngleAxis, PolarGrid, Radar, RadarChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { useParams } from 'react-router-dom'
import { Card } from '../../../components/ui/Card'
import { MetricCard } from '../components/MetricCard'
import { useFeedback } from '../hooks/useAmieQueries'
import { analytics } from '../../../lib/analytics/analytics'
import { useEffect } from 'react'

export default function FeedbackPage() {
  const { id = 'demo' } = useParams()
  const { data } = useFeedback(id)
  useEffect(() => analytics.track('feedback_viewed', { id }), [id])
  const radar = [
    { subject: 'Communication', score: data?.communicationScore },
    { subject: 'Technical', score: data?.technicalScore },
    { subject: 'Confidence', score: data?.confidenceScore },
    { subject: 'Problem solving', score: data?.problemSolvingScore },
  ]
  const bars = radar.map((item) => ({ name: item.subject, score: item.score }))
  return <section className="stack"><h1>AI Feedback</h1><div className="metrics"><MetricCard label="Overall" value={`${data?.overallScore}%`} /><MetricCard label="Communication" value={`${data?.communicationScore}%`} /><MetricCard label="Technical" value={`${data?.technicalScore}%`} /><MetricCard label="Confidence" value={`${data?.confidenceScore}%`} /><MetricCard label="Problem solving" value={`${data?.problemSolvingScore}%`} /></div>
    <div className="grid-3"><Card><h2>Radar</h2><ResponsiveContainer height={260}><RadarChart data={radar}><PolarGrid /><PolarAngleAxis dataKey="subject" /><Radar dataKey="score" fill="#2563eb" fillOpacity={0.35} stroke="#2563eb" /></RadarChart></ResponsiveContainer></Card><Card><h2>Scores</h2><ResponsiveContainer height={260}><BarChart data={bars}><CartesianGrid strokeDasharray="3 3" /><XAxis dataKey="name" hide /><YAxis /><Tooltip /><Bar dataKey="score" fill="#0f766e" radius={[4, 4, 0, 0]} /></BarChart></ResponsiveContainer></Card><Card><h2>Trend</h2><ResponsiveContainer height={260}><LineChart data={[{ label: '1', score: 72 }, { label: '2', score: 79 }, { label: '3', score: data?.overallScore }]}><XAxis dataKey="label" /><YAxis /><Tooltip /><Line dataKey="score" stroke="#7c3aed" strokeWidth={2} /></LineChart></ResponsiveContainer></Card></div>
    <div className="grid-2"><Card><h2>Strengths</h2><ul className="clean-list">{data?.strengths.map((item) => <li key={item}>{item}</li>)}</ul></Card><Card><h2>Weaknesses</h2><ul className="clean-list">{data?.weaknesses.map((item) => <li key={item}>{item}</li>)}</ul></Card><Card><h2>Suggestions</h2><ul className="clean-list">{data?.suggestions.map((item) => <li key={item}>{item}</li>)}</ul></Card><Card><h2>AI summary</h2><p className="muted">{data?.summary}</p></Card></div>
  </section>
}
