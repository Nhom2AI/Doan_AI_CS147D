// ============================================================
// API Service - Giao tiếp với backend
// ============================================================

import axios from 'axios';

// Note: Vite uses VITE_ prefix for environment variables
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api';

// Create axios instance
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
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
