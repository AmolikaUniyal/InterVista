import { forwardRef, type InputHTMLAttributes } from 'react'
import { cn } from '../../lib/utils'

export const Input = forwardRef<HTMLInputElement, InputHTMLAttributes<HTMLInputElement> & { label?: string; error?: string }>(
  ({ label, error, className, id, ...props }, ref) => {
    const inputId = id ?? props.name
    return (
      <label className="field" htmlFor={inputId}>
        {label && <span>{label}</span>}
        <input ref={ref} id={inputId} className={cn('input', className)} aria-invalid={!!error} aria-describedby={error ? `${inputId}-error` : undefined} {...props} />
        {error && <small id={`${inputId}-error`} className="field-error">{error}</small>}
      </label>
    )
  },
)
Input.displayName = 'Input'
