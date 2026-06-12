/* eslint-disable react-refresh/only-export-components */
import { lazy, Suspense, type ReactElement } from 'react'
import { createBrowserRouter, Navigate } from 'react-router-dom'
import { AppLayout } from '../layouts/AppLayout'
import { AuthLayout } from '../layouts/AuthLayout'
import { ProtectedRoute } from './ProtectedRoute'
import { Spinner } from '../../components/ui/Spinner'

const LoginPage = lazy(() => import('../../features/amie/pages/auth/LoginPage'))
const RegisterPage = lazy(() => import('../../features/amie/pages/auth/RegisterPage'))
const ForgotPasswordPage = lazy(() => import('../../features/amie/pages/auth/ForgotPasswordPage'))
const ResetPasswordPage = lazy(() => import('../../features/amie/pages/auth/ResetPasswordPage'))
const VerifyEmailPage = lazy(() => import('../../features/amie/pages/auth/VerifyEmailPage'))
const CandidateDashboardPage = lazy(() => import('../../features/amie/pages/CandidateDashboardPage'))
const AdminDashboardPage = lazy(() => import('../../features/amie/pages/AdminDashboardPage'))
const ProfilePage = lazy(() => import('../../features/amie/pages/ProfilePage'))
const InterviewSetupPage = lazy(() => import('../../features/amie/pages/InterviewSetupPage'))
const InterviewSessionPage = lazy(() => import('../../features/amie/pages/InterviewSessionPage'))
const FeedbackPage = lazy(() => import('../../features/amie/pages/FeedbackPage'))
const HistoryPage = lazy(() => import('../../features/amie/pages/HistoryPage'))
const AnalyticsPage = lazy(() => import('../../features/amie/pages/AnalyticsPage'))
const AdminUsersPage = lazy(() => import('../../features/amie/pages/admin/AdminUsersPage'))
const AdminInterviewsPage = lazy(() => import('../../features/amie/pages/admin/AdminInterviewsPage'))
const QuestionBankPage = lazy(() => import('../../features/amie/pages/admin/QuestionBankPage'))

function PageLoader() {
  return (
    <div className="grid min-h-[50vh] place-items-center">
      <Spinner label="Loading page" />
    </div>
  )
}

const withSuspense = (node: ReactElement) => <Suspense fallback={<PageLoader />}>{node}</Suspense>

export const router = createBrowserRouter([
  {
    path: '/',
    element: <Navigate to="/dashboard" replace />,
  },
  {
    element: <AuthLayout />,
    children: [
      { path: '/login', element: withSuspense(<LoginPage />) },
      { path: '/register', element: withSuspense(<RegisterPage />) },
      { path: '/forgot-password', element: withSuspense(<ForgotPasswordPage />) },
      { path: '/reset-password', element: withSuspense(<ResetPasswordPage />) },
      { path: '/verify-email', element: withSuspense(<VerifyEmailPage />) },
    ],
  },
  {
    element: (
      <ProtectedRoute>
        <AppLayout />
      </ProtectedRoute>
    ),
    children: [
      { path: '/dashboard', element: withSuspense(<CandidateDashboardPage />) },
      { path: '/profile', element: withSuspense(<ProfilePage />) },
      { path: '/interviews/setup', element: withSuspense(<InterviewSetupPage />) },
      { path: '/interviews/session/:id', element: withSuspense(<InterviewSessionPage />) },
      { path: '/interviews/:id/feedback', element: withSuspense(<FeedbackPage />) },
      { path: '/history', element: withSuspense(<HistoryPage />) },
      { path: '/analytics', element: withSuspense(<AnalyticsPage />) },
    ],
  },
  {
    element: (
      <ProtectedRoute allowedRoles={['admin']}>
        <AppLayout />
      </ProtectedRoute>
    ),
    children: [
      { path: '/admin', element: withSuspense(<AdminDashboardPage />) },
      { path: '/admin/users', element: withSuspense(<AdminUsersPage />) },
      { path: '/admin/interviews', element: withSuspense(<AdminInterviewsPage />) },
      { path: '/admin/questions', element: withSuspense(<QuestionBankPage />) },
    ],
  },
])
