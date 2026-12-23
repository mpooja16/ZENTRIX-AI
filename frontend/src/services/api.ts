
import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 15000,
  headers: {
    'Content-Type': 'application/json',
  },
})

export const zentrixAPI = {
  telemetryHistory: (limit = 50) =>
  api.get('/telemetry/history', { params: { limit } }),
  health: () => api.get('/health'),
  currentMetrics: () => api.get('/metrics/current'),
  currentTrend: () => api.get('/trends/current'),
  incidents: (limit = 25) => api.get('/incidents', { params: { limit } }),
  incidentDetail: (id: number) => api.get(`/incidents/${id}`),
  analyze: () => api.post('/incidents/analyze'),
 multiAgentAnalyze: () =>
  api.post('/ai-agents/analyze', {}, { timeout: 60000 }),
  calibrationStatus: () => api.get('/calibration/status'),

  // Recovery operations
  executeTestServiceRecovery: () =>
    api.post('/recovery/execute-test-service', {
      operator_confirmed: true,
    }),

  verifyRecovery: (incidentId: number) =>
    api.get(`/recovery/verify/${incidentId}`),
}

export default api
