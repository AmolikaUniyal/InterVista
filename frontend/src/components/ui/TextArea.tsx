import { forwardRef, type TextareaHTMLAttributes } from 'react'

export const TextArea = forwardRef<HTMLTextAreaElement, TextareaHTMLAttributes<HTMLTextAreaElement> & { label?: string; error?: string }>(
  ({ label, error, id, ...props }, ref) => {
    const inputId = id ?? props.name
    return (
      <label className="field" htmlFor={inputId}>
        {label && <span>{label}</span>}
        <textarea ref={ref} id={inputId} className="input min-h-28 resize-y" aria-invalid={!!error} {...props} />
        {error && <small className="field-error">{error}</small>}
      </label>
    )
  },
)
TextArea.displayName = 'TextArea'
