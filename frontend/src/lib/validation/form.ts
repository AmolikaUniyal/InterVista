import type { FieldValues, Path, UseFormSetError } from 'react-hook-form'
import type { AppError } from '../http/errors'

export function applyFieldErrors<T extends FieldValues>(error: AppError, setError: UseFormSetError<T>) {
  Object.entries(error.fieldErrors ?? {}).forEach(([field, message]) => {
    setError(field as Path<T>, { message })
  })
}
