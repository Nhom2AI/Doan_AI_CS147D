// ============================================================
// Main App Component - Routing
// ============================================================

import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider } from './context/AuthContext';
import ProtectedRoute from './components/ProtectedRoute';
import Login from './pages/Login';
import StudentPortal from './pages/StudentPortal';
import ManagerDashboard from './pages/ManagerDashboard';
import useAuth from './hooks/useAuth';

function App() {
  return (
    <Router>
      <AuthProvider>
        <Routes>
          {/* Public Routes */}
          <Route path="/login" element={<Login />} />

          {/* Protected Routes */}
          <Route
            path="/"
            element={
              <ProtectedRoute>
                <Dashboard />
              </ProtectedRoute>
            }
          />

          {/* 404 */}
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </AuthProvider>
    </Router>
  );
}

/**
 * Redirect to appropriate dashboard based on user role
 */
const Dashboard = () => {
  const { user, loading } = useAuth();

  // Wait for user to load
  if (loading) {
    return <div className="flex items-center justify-center h-screen">Loading...</div>;
  }

  if (!user) {
    return <Navigate to="/login" replace />;
  }

  if (user.role === 'student') {
    return <StudentPortal />;
  }

  if (user.role === 'manager') {
    return <ManagerDashboard />;
  }

  return <Navigate to="/login" replace />;
};

export default App;
