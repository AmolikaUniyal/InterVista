import { apiClient } from '../../../lib/http/client'
import type { DashboardMetrics, Feedback, Interview, Question } from '../types'

export const amieApi = {
  async candidateDashboard() {
    const { data } = await apiClient.get<{
      metrics: DashboardMetrics
      recentInterviews: Interview[]
      progress: { label: string; score: number }[]
      recommendations: string[]
    }>('dashboard/candidate/')
    return data
  },
  async adminDashboard() {
    const { data } = await apiClient.get<{
      metrics: DashboardMetrics
      analytics: { label: string; users: number; interviews: number }[]
    }>('dashboard/admin/')
    return data
  },
  async interviews(params?: Record<string, string | number>) {
    const { data } = await apiClient.get<{ results: Interview[]; count: number }>('interviews/', {
      params,
    })
    return data
  },
  async startInterview(payload: unknown) {
    const { data } = await apiClient.post<Interview>('interviews/', payload)
    return data
  },
  async feedback(id: string) {
    const { data } = await apiClient.get<Feedback>(`interviews/${id}/feedback/`)
    return data
  },
  async analytics() {
    const { data } = await apiClient.get<{
      trends: { label: string; score: number }[]
      domains: { domain: string; score: number }[]
      skills: { skill: string; value: number }[]
    }>('analytics/performance/')
    return data
  },
  async uploadResume(file: File) {
    const form = new FormData()
    form.append('resume', file)
    const { data } = await apiClient.post('profile/resume/', form, {
      headers: { 'Content-Type': 'multipart/form-data' },
    })
    return data
  },
  async users() {
    const { data } = await apiClient.get<{ results: import('../types').AuthUser[] }>('admin/users/')
    return data
  },
  async questions() {
    const { data } = await apiClient.get<{ results: Question[] }>('admin/questions/')
    return data
  },
  async createQuestion(payload: Omit<Question, 'id'>) {
    const { data } = await apiClient.post<Question>('admin/questions/', payload)
    return data
  },
  async deleteQuestion(id: string) {
    await apiClient.delete(`admin/questions/${id}/`)
  },
}
