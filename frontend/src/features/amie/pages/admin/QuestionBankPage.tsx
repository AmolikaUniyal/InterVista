import { useState } from 'react'
import { Button } from '../../../../components/ui/Button'
import { Card } from '../../../../components/ui/Card'
import { DataTable } from '../../../../components/ui/Table'
import { Input } from '../../../../components/ui/Input'
import { Select } from '../../../../components/ui/Select'
import { TextArea } from '../../../../components/ui/TextArea'
import { Badge } from '../../../../components/ui/Badge'
import { useQuestions } from '../../hooks/useAmieQueries'
import type { Difficulty } from '../../types'

export default function QuestionBankPage() {
  const { data, createQuestion, deleteQuestion } = useQuestions()
  const [prompt, setPrompt] = useState('')
  const [category, setCategory] = useState('React')
  const [difficulty, setDifficulty] = useState<Difficulty>('intermediate')
  return <section className="stack"><h1>Question Bank</h1><div className="grid-2"><Card><h2>Create question</h2><form className="form-grid" onSubmit={(event) => { event.preventDefault(); createQuestion.mutate({ prompt, category, difficulty }); setPrompt('') }}><Input label="Category" value={category} onChange={(event) => setCategory(event.target.value)} /><Select label="Difficulty" value={difficulty} onChange={(event) => setDifficulty(event.target.value as Difficulty)} options={[{ label: 'Beginner', value: 'beginner' }, { label: 'Intermediate', value: 'intermediate' }, { label: 'Advanced', value: 'advanced' }]} /><TextArea label="Question prompt" value={prompt} onChange={(event) => setPrompt(event.target.value)} required /><Button>Create question</Button></form></Card><Card><h2>Categories</h2><div className="badge-row"><Badge>React</Badge><Badge>Django</Badge><Badge>System Design</Badge><Badge>Behavioral</Badge></div></Card></div><Card><h2>Questions</h2><DataTable rows={data?.results ?? []} getKey={(row) => row.id} columns={[{ header: 'Prompt', cell: (row) => row.prompt }, { header: 'Category', cell: (row) => row.category }, { header: 'Difficulty', cell: (row) => <Badge>{row.difficulty}</Badge> }, { header: 'Actions', cell: (row) => <div className="actions"><Button variant="secondary">Edit</Button><Button variant="danger" onClick={() => deleteQuestion.mutate(row.id)}>Delete</Button></div> }]} /></Card></section>
}
