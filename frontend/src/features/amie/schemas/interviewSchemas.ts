import { z } from 'zod'

export const interviewSetupSchema = z.object({
  domain: z.string().min(2, 'Select a domain.'),
  difficulty: z.enum(['beginner', 'intermediate', 'advanced']),
  duration: z.coerce.number().min(10).max(90),
  type: z.enum(['technical', 'hr', 'behavioral', 'mixed']),
})

export const profileSchema = z.object({
  name: z.string().min(2, 'Name is required.'),
  title: z.string().min(2, 'Title is required.'),
  location: z.string().min(2, 'Location is required.'),
  skills: z.string().min(2, 'Add at least one skill.'),
  education: z.string().min(2, 'Education is required.'),
  experience: z.string().min(2, 'Experience is required.'),
})
