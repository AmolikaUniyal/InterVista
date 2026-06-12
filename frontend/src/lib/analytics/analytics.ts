import { env } from '../http/env'

export type AnalyticsEvent =
  | 'login'
  | 'interview_start'
  | 'interview_complete'
  | 'resume_upload'
  | 'feedback_viewed'

export const analytics = {
  track(event: AnalyticsEvent, properties: Record<string, unknown> = {}) {
    if (!env.analyticsEnabled) return
    const payload = {
      event,
      properties,
      timestamp: new Date().toISOString(),
    }
    window.dispatchEvent(new CustomEvent('amie:analytics', { detail: payload }))
  },
}
