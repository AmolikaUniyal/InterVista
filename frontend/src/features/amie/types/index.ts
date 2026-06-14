export type UserRole = 'candidate' | 'admin'

export type AuthUser = {
  id: string
  name: string
  email: string
  role: UserRole
  avatarUrl?: string
}

export type LoginPayload = { email: string; password: string }
export type RegisterPayload = LoginPayload & { name: string; role: UserRole }

export type AuthSession = {
  user: AuthUser
  tokens: { access: string; refresh: string }
}

export type InterviewStatus = 'scheduled' | 'in_progress' | 'completed' | 'cancelled'
export type InterviewType = 'technical' | 'hr' | 'behavioral' | 'mixed'
export type Difficulty = 'beginner' | 'intermediate' | 'advanced'

export type Interview = {
  id: string
  date: string
  domain: string
  duration: number
  score: number
  status: InterviewStatus
  type: InterviewType
}

export type Feedback = {
  overallScore: number
  communicationScore: number
  technicalScore: number
  confidenceScore: number
  problemSolvingScore: number
  strengths: string[]
  weaknesses: string[]
  suggestions: string[]
  summary: string
}

export type Question = {
  id: string
  category: string
  difficulty: Difficulty
  prompt: string
}

export type DashboardMetrics = {
  totalInterviews: number
  averageScore: number
  activeSessions?: number
  totalUsers?: number
}

export type CandidateDashboardSession = {
  id: string
  date: string
  domain: string
  duration: number
  score: number
  status: InterviewStatus
  type: InterviewType
}

export type CandidateDashboard = {
  total_interviews: number
  completed_interviews: number
  average_score: number
  improvement_score: number
  recent_sessions: CandidateDashboardSession[]
}
