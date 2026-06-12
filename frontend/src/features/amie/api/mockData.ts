import type { AuthUser, Feedback, Interview, Question } from '../types'

export const recentInterviews: Interview[] = [
  { id: 'int-101', date: '2026-06-08', domain: 'Frontend Engineering', duration: 45, score: 86, status: 'completed', type: 'technical' },
  { id: 'int-102', date: '2026-06-05', domain: 'System Design', duration: 60, score: 78, status: 'completed', type: 'mixed' },
  { id: 'int-103', date: '2026-06-01', domain: 'Product Sense', duration: 30, score: 82, status: 'completed', type: 'behavioral' },
]

export const progress = [
  { label: 'Apr', score: 68 },
  { label: 'May', score: 75 },
  { label: 'Jun', score: 84 },
]

export const feedback: Feedback = {
  overallScore: 86,
  communicationScore: 88,
  technicalScore: 83,
  confidenceScore: 81,
  problemSolvingScore: 90,
  strengths: ['Structured answers', 'Clear tradeoff analysis', 'Strong debugging narrative'],
  weaknesses: ['Occasional filler words', 'Needs tighter timeboxing'],
  suggestions: ['Use STAR framing for behavioral answers.', 'Summarize assumptions before coding.'],
  summary: 'The candidate showed strong front-end fundamentals and improved clarity under follow-up questions.',
}

export const users: AuthUser[] = [
  { id: 'u-1', name: 'Aarav Sharma', email: 'aarav@example.com', role: 'candidate' },
  { id: 'u-2', name: 'Priya Nair', email: 'priya@example.com', role: 'admin' },
]

export const questions: Question[] = [
  { id: 'q-1', category: 'React', difficulty: 'intermediate', prompt: 'Explain how React Query changes server-state management.' },
  { id: 'q-2', category: 'Behavioral', difficulty: 'beginner', prompt: 'Tell me about a time you handled ambiguous requirements.' },
]
