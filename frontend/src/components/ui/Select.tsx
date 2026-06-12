import { forwardRef, type SelectHTMLAttributes } from 'react'

export type SelectOption = { label: string; value: string | number }

export const Select = forwardRef<HTMLSelectElement, SelectHTMLAttributes<HTMLSelectElement> & { label?: string; error?: string; options: SelectOption[] }>(
  ({ label, error, options, id, ...props }, ref) => {
    const inputId = id ?? props.name
    return (
      <label className="field" htmlFor={inputId}>
        {label && <span>{label}</span>}
        <select ref={ref} id={inputId} className="input" aria-invalid={!!error} {...props}>
          {options.map((option) => <option key={option.value} value={option.value}>{option.label}</option>)}
        </select>
        {error && <small className="field-error">{error}</small>}
      </label>
    )
  },
)
Select.displayName = 'Select'
