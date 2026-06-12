import { zodResolver } from '@hookform/resolvers/zod'
import { useForm } from 'react-hook-form'
import { useNavigate } from 'react-router-dom'
import { z } from 'zod'
import { Button } from '../../../components/ui/Button'
import { Card } from '../../../components/ui/Card'
import { Input } from '../../../components/ui/Input'
import { Select } from '../../../components/ui/Select'
import { interviewSetupSchema } from '../schemas/interviewSchemas'
import { useStartInterview } from '../hooks/useAmieQueries'

type FormValues = z.input<typeof interviewSetupSchema>

export default function InterviewSetupPage() {
  const navigate = useNavigate()
  const mutation = useStartInterview()
  const { register, handleSubmit, formState: { errors } } = useForm<FormValues>({ resolver: zodResolver(interviewSetupSchema), defaultValues: { domain: 'Frontend Engineering', difficulty: 'intermediate', duration: 45, type: 'technical' } })
  return <section className="stack narrow"><h1>Interview Setup</h1><Card><form className="form-grid" onSubmit={handleSubmit(async (values) => { const interview = await mutation.mutateAsync(values); navigate(`/interviews/session/${interview.id}`) })}><Input label="Domain" error={errors.domain?.message} {...register('domain')} /><Select label="Difficulty" options={[{ label: 'Beginner', value: 'beginner' }, { label: 'Intermediate', value: 'intermediate' }, { label: 'Advanced', value: 'advanced' }]} {...register('difficulty')} /><Input label="Duration" type="number" error={errors.duration?.message} {...register('duration')} /><Select label="Interview type" options={[{ label: 'Technical', value: 'technical' }, { label: 'HR', value: 'hr' }, { label: 'Behavioral', value: 'behavioral' }, { label: 'Mixed', value: 'mixed' }]} {...register('type')} /><Button isLoading={mutation.isPending}>Start mock interview</Button></form></Card></section>
}
