// ============================================================
// Auth Context - Quản lý authentication state
// ============================================================

import React, { createContext, useState, useCallback, useEffect } from 'react';
import { authAPI } from '../utils/api';

export const AuthContext = createContext(null);

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Load user từ token khi app start
  useEffect(() => {
    const loadUser = async () => {
      const token = localStorage.getItem('token');
      if (token) {
        try {
          const { data } = await authAPI.getMe();
          setUser(data.data);
        } catch (err) {
          localStorage.removeItem('token');
        }
      }
      setLoading(false);
    };
    loadUser();
  }, []);

  // Login
  const login = useCallback(async (email, password) => {
    try {
      setError(null);
      setLoading(true);
      const { data } = await authAPI.login({ email, password });
      localStorage.setItem('token', data.data.token);
      setUser(data.data.user);
      return true;
    } catch (err) {
      setError(err.response?.data?.message || 'Lỗi đăng nhập');
      return false;
    } finally {
      setLoading(false);
    }
  }, []);

  // Logout
  const logout = useCallback(async () => {
    try {
      await authAPI.logout();
    } catch (err) {
      console.error('Logout error:', err);
    } finally {
      localStorage.removeItem('token');
      setUser(null);
    }
  }, []);

  const value = {
    user,
    loading,
    error,
    login,
    logout,
    isAuthenticated: !!user,
    isStudent: user?.role === 'student',
    isManager: user?.role === 'manager',
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export default AuthContext;
