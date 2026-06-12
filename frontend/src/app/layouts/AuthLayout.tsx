import { Outlet } from 'react-router-dom'

export function AuthLayout() {
  return (
    <main className="auth-shell">
      <section className="auth-panel" aria-label="AMIE authentication">
        <div>
          <p className="eyebrow">AMIE</p>
          <h1>Practice interviews with measured, useful AI feedback.</h1>
          <p className="muted">
            Prepare for technical, HR, behavioral, and mixed interviews with score trends,
            transcripts, and coachable recommendations.
          </p>
        </div>
      </section>
      <section className="auth-form">
        <Outlet />
      </section>
    </main>
  )
}
