import { forwardRef, type ButtonHTMLAttributes } from 'react'
import { cn } from '../../lib/utils'

type ButtonVariant = 'primary' | 'secondary' | 'ghost' | 'danger'

export const Button = forwardRef<
  HTMLButtonElement,
  ButtonHTMLAttributes<HTMLButtonElement> & { variant?: ButtonVariant; isLoading?: boolean }
>(({ className, variant = 'primary', isLoading, children, disabled, ...props }, ref) => (
  <button
    ref={ref}
    className={cn('btn', `btn-${variant}`, className)}
    disabled={disabled || isLoading}
    {...props}
  >
    {isLoading ? 'Working...' : children}
  </button>
))
Button.displayName = 'Button'
