# AMIE Frontend

Production-ready React frontend for the AI Mock Interview Ecosystem.

## Stack

- React, TypeScript, Vite
- React Router DOM with protected candidate/admin routes
- TanStack React Query for server state
- React Hook Form and Zod for validation
- Axios with JWT access/refresh token handling
- Recharts, Framer Motion-ready architecture, Lucide icons
- Vitest and React Testing Library test scaffolding

## Setup

```bash
cp .env.example .env
npm install
npm run dev
```

The app expects the Django REST API at:

```bash
VITE_API_BASE_URL=http://localhost:8000/api/
```

## Scripts

```bash
npm run dev
npm run build
npm run lint
npm run test
```

## Django API Contract Examples

Authentication:

- `POST /api/auth/login/` -> `{ user, tokens: { access, refresh } }`
- `POST /api/auth/register/` -> `{ user, tokens: { access, refresh } }`
- `POST /api/auth/token/refresh/` -> `{ access }`
- `GET /api/auth/me/` -> authenticated user
- `POST /api/auth/password/forgot/`
- `POST /api/auth/password/reset/`
- `POST /api/auth/email/verify/`

Candidate:

- `GET /api/dashboard/candidate/`
- `GET /api/interviews/`
- `POST /api/interviews/`
- `GET /api/interviews/:id/feedback/`
- `POST /api/profile/resume/`
- `GET /api/analytics/performance/`

Admin:

- `GET /api/dashboard/admin/`
- `GET /api/admin/users/`
- `GET /api/admin/questions/`
- `POST /api/admin/questions/`
- `DELETE /api/admin/questions/:id/`

## Architecture

Source is organized by application shell, shared components, AMIE feature modules, and reusable libraries:

- `src/app`: providers, routes, layouts
- `src/components`: reusable UI, feedback, navigation
- `src/features/amie`: API modules, hooks, schemas, types, pages
- `src/lib`: auth, HTTP, analytics, validation utilities
- `src/styles`: design tokens/base styles
- `src/tests`: unit and component tests

The frontend includes fallback mock data for local UI development, but the backend remains the source of truth once endpoints are available.
