import { Mic, MicOff, SkipForward, Square, Video, VideoOff } from 'lucide-react'
import { useMemo, useState } from 'react'
import { useNavigate, useParams } from 'react-router-dom'
import { Button } from '../../../components/ui/Button'
import { Card } from '../../../components/ui/Card'
import { Progress } from '../components/Progress'
import { analytics } from '../../../lib/analytics/analytics'

const questions = [
  'Walk through how you would design a scalable interview history page.',
  'How do you handle stale server state in a React application?',
  'Describe a time you improved a user-facing workflow.',
  'What tradeoffs would you consider when adding video recording?',
]

export default function InterviewSessionPage() {
  const { id = 'demo' } = useParams()
  const navigate = useNavigate()
  const [index, setIndex] = useState(0)
  const [mic, setMic] = useState(true)
  const [camera, setCamera] = useState(true)
  const transcript = useMemo(() => 'Live transcript appears here as the candidate answers. The system can stream interim text from the backend speech service.', [])
  const complete = () => { analytics.track('interview_complete', { id }); navigate(`/interviews/${id}/feedback`) }
  return <section className="stack"><div className="page-heading"><div><h1>Interview Session</h1><p className="muted">Question {index + 1} of {questions.length} · Timer 28:42</p></div><Button variant="danger" onClick={complete}><Square size={16} />End interview</Button></div>
    <Progress value={((index + 1) / questions.length) * 100} />
    <div className="grid-2 session-grid"><Card><h2>Question panel</h2><p className="question">{questions[index]}</p><div className="actions"><Button onClick={() => setIndex((value) => Math.min(value + 1, questions.length - 1))}>Next question</Button><Button variant="secondary" onClick={() => setIndex((value) => Math.min(value + 1, questions.length - 1))}><SkipForward size={16} />Skip</Button></div></Card>
    <Card><h2>Recording</h2><div className="recording"><div className={camera ? 'video-on' : 'video-off'}>{camera ? 'Video preview active' : 'Camera off'}</div><div className="actions"><Button variant="secondary" onClick={() => setMic((value) => !value)}>{mic ? <Mic size={16} /> : <MicOff size={16} />}Voice</Button><Button variant="secondary" onClick={() => setCamera((value) => !value)}>{camera ? <Video size={16} /> : <VideoOff size={16} />}Video</Button></div></div></Card></div>
    <Card><h2>Live transcript</h2><p className="muted">{transcript}</p></Card>
  </section>
}
