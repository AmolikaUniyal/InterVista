import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { amieApi } from '../api/amieApi'
import * as mock from '../api/mockData'
import { analytics } from '../../../lib/analytics/analytics'

const fallback = <T,>(data: T) => ({
  retry: false,
  placeholderData: data,
})

export function useCandidateDashboard() {
  const recentSessions = mock.recentInterviews
  const averageScore = recentSessions.length
    ? recentSessions.reduce((total, interview) => total + interview.score, 0) / recentSessions.length
    : 0
  return useQuery({
    queryKey: ['candidate-dashboard'],
    queryFn: amieApi.candidateDashboard,
    ...fallback({
      total_interviews: recentSessions.length,
      completed_interviews: recentSessions.filter((interview) => interview.status === 'completed').length,
      average_score: averageScore,
      improvement_score: 0,
      recent_sessions: recentSessions,
    }),
  })
}

export function useAdminDashboard() {
  return useQuery({
    queryKey: ['admin-dashboard'],
    queryFn: amieApi.adminDashboard,
    ...fallback({
      metrics: { totalUsers: 1284, totalInterviews: 4822, activeSessions: 18, averageScore: 79 },
      analytics: [
        { label: 'Mon', users: 42, interviews: 88 },
        { label: 'Tue', users: 54, interviews: 103 },
        { label: 'Wed', users: 49, interviews: 96 },
      ],
    }),
  })
}

export function useInterviews(params?: Record<string, string | number>) {
  return useQuery({
    queryKey: ['interviews', params],
    queryFn: () => amieApi.interviews(params),
    ...fallback({ results: mock.recentInterviews, count: mock.recentInterviews.length }),
  })
}

export function useFeedback(id: string) {
  return useQuery({
    queryKey: ['feedback', id],
    queryFn: () => amieApi.feedback(id),
    ...fallback(mock.feedback),
  })
}

export function useAnalytics() {
  return useQuery({
    queryKey: ['analytics'],
    queryFn: amieApi.analytics,
    ...fallback({
      trends: mock.progress,
      domains: [
        { domain: 'Frontend', score: 86 },
        { domain: 'System Design', score: 78 },
        { domain: 'Behavioral', score: 82 },
      ],
      skills: [
        { skill: 'Communication', value: 88 },
        { skill: 'Problem Solving', value: 90 },
        { skill: 'Depth', value: 83 },
      ],
    }),
  })
}

export function useStartInterview() {
  return useMutation({
    mutationFn: amieApi.startInterview,
    onSuccess: (interview) => analytics.track('interview_start', { id: interview.id }),
  })
}

export function useResumeUpload() {
  return useMutation({
    mutationFn: amieApi.uploadResume,
    onSuccess: () => analytics.track('resume_upload'),
  })
}

export function useQuestions() {
  const queryClient = useQueryClient()
  const questions = useQuery({
    queryKey: ['questions'],
    queryFn: amieApi.questions,
    ...fallback({ results: mock.questions }),
  })
  const createQuestion = useMutation({
    mutationFn: amieApi.createQuestion,
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ['questions'] }),
  })
  const deleteQuestion = useMutation({
    mutationFn: amieApi.deleteQuestion,
    onSuccess: () => queryClient.invalidateQueries({ queryKey: ['questions'] }),
  })
  return { ...questions, createQuestion, deleteQuestion }
}
