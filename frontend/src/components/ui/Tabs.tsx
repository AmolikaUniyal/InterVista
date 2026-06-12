import { useState, type ReactNode } from 'react'
import { Button } from './Button'

export function Tabs({ tabs }: { tabs: { id: string; label: string; content: ReactNode }[] }) {
  const [active, setActive] = useState(tabs[0]?.id)
  return (
    <div>
      <div className="tabs" role="tablist">{tabs.map((tab) => <Button key={tab.id} variant={active === tab.id ? 'primary' : 'secondary'} role="tab" aria-selected={active === tab.id} onClick={() => setActive(tab.id)}>{tab.label}</Button>)}</div>
      <div role="tabpanel" className="mt-4">{tabs.find((tab) => tab.id === active)?.content}</div>
    </div>
  )
}
