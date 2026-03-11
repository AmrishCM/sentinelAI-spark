// API service for backend communication
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
});

// Add token to requests if available
apiClient.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Auth services
export const authService = {
  register: (username, email, password) =>
    apiClient.post('/register', { username, email, password }),
  
  login: (username, password) =>
    apiClient.post('/login', { username, password }),
  
  getCurrentUser: () =>
    apiClient.get('/me', {
      headers: { 'Authorization': `Bearer ${localStorage.getItem('token')}` }
    })
};

// Log services
export const logService = {
  uploadLogs: (logs) =>
    apiClient.post('/upload-logs', { logs }),
  
  uploadSingleLog: (logData) =>
    apiClient.post('/upload-log', logData),
  
  getLogs: (skip = 0, limit = 100) =>
    apiClient.get(`/logs?skip=${skip}&limit=${limit}`),
  
  getLogById: (logId) =>
    apiClient.get(`/logs/${logId}`)
};

// Threat services
export const threatService = {
  getThreats: (skip = 0, limit = 100) =>
    apiClient.get(`/threats?skip=${skip}&limit=${limit}`),
  
  getThreatById: (threatId) =>
    apiClient.get(`/threats/${threatId}`),
  
  resolveThreat: (threatId) =>
    apiClient.post(`/threats/${threatId}/resolve`),
  
  getAlerts: (skip = 0, limit = 100) =>
    apiClient.get(`/alerts?skip=${skip}&limit=${limit}`),
  
  acknowledgeAlert: (alertId) =>
    apiClient.post(`/alerts/${alertId}/acknowledge`),
  
  getDashboardStats: () =>
    apiClient.get('/dashboard'),
  
  getThreatTrends: (hours = 24) =>
    apiClient.get(`/analytics/trends?hours=${hours}`),
  
  getAttackDistribution: () =>
    apiClient.get('/analytics/distribution')
};

export default apiClient;
