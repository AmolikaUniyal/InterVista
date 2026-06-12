import { zodResolver } from '@hookform/resolvers/zod'
import { Upload } from 'lucide-react'
import { useForm } from 'react-hook-form'
import { z } from 'zod'
import { Button } from '../../../components/ui/Button'
import { Card } from '../../../components/ui/Card'
import { Input } from '../../../components/ui/Input'
import { TextArea } from '../../../components/ui/TextArea'
import { showToast } from '../../../components/feedback/Toaster'
import { profileSchema } from '../schemas/interviewSchemas'
import { useResumeUpload } from '../hooks/useAmieQueries'

type FormValues = z.infer<typeof profileSchema>

export default function ProfilePage() {
  const upload = useResumeUpload()
  const { register, handleSubmit, formState: { errors, isSubmitting } } = useForm<FormValues>({ resolver: zodResolver(profileSchema), defaultValues: { name: 'Candidate User', title: 'Frontend Engineer', location: 'Remote', skills: 'React, TypeScript, Django REST', education: 'B.Tech Computer Science', experience: '3 years building SaaS products' } })
  return <section className="stack"><h1>Profile</h1><div className="grid-2"><Card><h2>Edit profile</h2><form className="form-grid" onSubmit={handleSubmit(async () => showToast('Profile saved.'))}><Input label="Name" error={errors.name?.message} {...register('name')} /><Input label="Title" error={errors.title?.message} {...register('title')} /><Input label="Location" error={errors.location?.message} {...register('location')} /><TextArea label="Skills" error={errors.skills?.message} {...register('skills')} /><TextArea label="Education" error={errors.education?.message} {...register('education')} /><TextArea label="Experience" error={errors.experience?.message} {...register('experience')} /><Button isLoading={isSubmitting}>Save profile</Button></form></Card><Card><h2>Uploads</h2><label className="upload"><Upload /><span>Upload avatar</span><input type="file" accept="image/*" /></label><label className="upload"><Upload /><span>Upload resume PDF</span><input type="file" accept="application/pdf" onChange={(event) => { const file = event.target.files?.[0]; if (file) upload.mutate(file) }} /></label></Card></div></section>
}
