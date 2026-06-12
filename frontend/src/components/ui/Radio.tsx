import type { InputHTMLAttributes } from 'react'

export function Radio({ label, ...props }: InputHTMLAttributes<HTMLInputElement> & { label: string }) {
  return <label className="check"><input type="radio" {...props} /> <span>{label}</span></label>
}
