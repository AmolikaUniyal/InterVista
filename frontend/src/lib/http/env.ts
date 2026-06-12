export const env = {
  apiBaseUrl: import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000/api/',
  analyticsEnabled: import.meta.env.VITE_ANALYTICS_ENABLED !== 'false',
  mockApiEnabled: import.meta.env.VITE_ENABLE_MOCK_API !== 'false',
}
