// ============================================================
// API Service - Giao tiếp với backend
// ============================================================

import axios from 'axios';

// Auto-detect API URL based on browser location
// - Opens tunnel link → Requests go to same tunnel
// - Opens localhost → Requests go to localhost
// - Can override with VITE_API_URL env var

const getAPIBaseURL = () => {
  // If explicitly set in .env, use that (for production)
  if (import.meta.env.VITE_API_URL) {
    return import.meta.env.VITE_API_URL;
  }
  
  // Auto-detect from browser's current URL
  const protocol = window.location.protocol; // 'http:' or 'https:'
  const hostname = window.location.hostname; // 'localhost', 'rzr3xpmc.devtunnels.ms', etc
  const backend_port = 5000; // Backend port (same for all)
  
  return `${protocol}//${hostname}:${backend_port}/api`;
};

const API_BASE_URL = getAPIBaseURL();

// Debug logging for API configuration
if (import.meta.env.DEV) {
  console.log('[API] Auto-detected URL from browser');
  console.log('[API] Browser location:', window.location.href);
  console.log('[API] Base URL:', API_BASE_URL);
  console.log('[API] VITE_API_URL override:', import.meta.env.VITE_API_URL || 'not set');
}

// Create axios instance
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000, // 30s timeout (tunnel network can be slower)
});

// Add token to request headers
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Handle response errors
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    // Log detailed error info for debugging tunnel issues
    if (import.meta.env.DEV) {
      console.error('[API Error]', {
        status: error.response?.status,
        statusText: error.response?.statusText,
        message: error.response?.data?.message || error.message,
        url: error.config?.url,
        baseURL: error.config?.baseURL,
      });
    }

    if (error.response?.status === 401) {
      // Token expired - redirect to login
      localStorage.removeItem('token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// ============================================================
// Authentication API
// ============================================================

export const authAPI = {
  login: (credentials) => apiClient.post('/auth/login', credentials),

  getMe: () =>
    apiClient.get('/auth/me'),

  logout: () =>
    apiClient.post('/auth/logout'),
};

// ============================================================
// Feedback API
// ============================================================

export const feedbackAPI = {
  // Create feedback
  create: (data) =>
    apiClient.post('/feedbacks', data),

  // Get all feedbacks
  getAll: (page = 1, limit = 10, filters = {}) => {
    const params = new URLSearchParams({
      page,
      limit,
      ...filters,
    });
    return apiClient.get(`/feedbacks?${params}`);
  },

  // Get single feedback
  getById: (id) =>
    apiClient.get(`/feedbacks/${id}`),

  // Update feedback status
  updateStatus: (id, status, resolution_notes = '') =>
    apiClient.patch(`/feedbacks/${id}`, { status, resolution_notes }),

  // Search feedbacks
  search: (keyword, page = 1, limit = 10) =>
    apiClient.get(`/feedbacks/search/query?q=${keyword}&page=${page}&limit=${limit}`),

  // Get statistics
  getStatistics: () =>
    apiClient.get('/feedbacks/stats/overview'),
};

export default apiClient;
