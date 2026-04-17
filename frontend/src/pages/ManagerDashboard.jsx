// ============================================================
// Manager Dashboard - Trang quản lý
// ============================================================

import React, { useState, useEffect } from 'react';
import { LogOut, Search, Filter, TrendingUp } from 'lucide-react';
import { Chart as ChartJS, ArcElement, Tooltip, Legend, CategoryScale, LinearScale, BarElement } from 'chart.js';
import { Pie, Bar } from 'react-chartjs-2';
import { feedbackAPI } from '../utils/api';
import useAuth from '../hooks/useAuth';

ChartJS.register(ArcElement, Tooltip, Legend, CategoryScale, LinearScale, BarElement);

const ManagerDashboard = () => {
  const { user, logout } = useAuth();
  const [feedbacks, setFeedbacks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [stats, setStats] = useState(null);
  const [filters, setFilters] = useState({ status: '', priority: '', category: '' });
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedFeedback, setSelectedFeedback] = useState(null);
  const [updating, setUpdating] = useState(false);
  const [updateStatus, setUpdateStatus] = useState('');
  const [updateNotes, setUpdateNotes] = useState('');

  // Load data
  useEffect(() => {
    loadDashboard();
  }, [filters]);

  const loadDashboard = async () => {
    try {
      setLoading(true);
      const [feedbackRes, statsRes] = await Promise.all([
        feedbackAPI.getAll(1, 20, filters),
        feedbackAPI.getStatistics(),
      ]);
      setFeedbacks(feedbackRes.data.data);
      setStats(statsRes.data.data);
    } catch (err) {
      console.error('Error loading dashboard:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleSearch = async (e) => {
    e.preventDefault();
    if (!searchTerm) {
      loadDashboard();
      return;
    }

    try {
      setLoading(true);
      const { data } = await feedbackAPI.search(searchTerm, 1, 20);
      setFeedbacks(data.data);
    } catch (err) {
      console.error('Search error:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleUpdateStatus = async () => {
    if (!selectedFeedback) return;

    try {
      setUpdating(true);
      await feedbackAPI.updateStatus(selectedFeedback.id, updateStatus, updateNotes);
      setSelectedFeedback(null);
      loadDashboard();
    } catch (err) {
      alert('Lỗi cập nhật');
    } finally {
      setUpdating(false);
    }
  };

  const getPriorityColor = (priority) => {
    const colors = {
      low: 'bg-green-100 text-green-800',
      medium: 'bg-yellow-100 text-yellow-800',
      high: 'bg-orange-100 text-orange-800',
      critical: 'bg-red-100 text-red-800',
    };
    return colors[priority] || 'bg-gray-100 text-gray-800';
  };

  const getStatusColor = (status) => {
    const colors = {
      pending: 'bg-blue-100 text-blue-800',
      in_progress: 'bg-purple-100 text-purple-800',
      resolved: 'bg-green-100 text-green-800',
      closed: 'bg-gray-100 text-gray-800',
    };
    return colors[status] || 'bg-gray-100 text-gray-800';
  };

  // Chart data
  const priorityColors = { low: '#10B981', medium: '#F59E0B', high: '#F97316', critical: '#EF4444' };
  const categoryChartData = stats ? {
    labels: Object.keys(stats.byCategory),
    datasets: [{
      data: Object.values(stats.byCategory),
      backgroundColor: Object.keys(stats.byCategory).map((_, i) => {
        const colors = ['#3B82F6', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6', '#EC4899', '#14B8A6'];
        return colors[i % colors.length];
      }),
    }],
  } : null;

  const priorityChartData = stats ? {
    labels: Object.keys(stats.byPriority),
    datasets: [{
      label: 'Số phản ánh',
      data: Object.values(stats.byPriority),
      backgroundColor: [priorityColors.low, priorityColors.medium, priorityColors.high, priorityColors.critical],
    }],
  } : null;

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
          <div>
            <h1 className="text-2xl font-bold text-gray-800">Bảng Quản Lý</h1>
            <p className="text-gray-600">Quản trị viên: {user?.full_name}</p>
          </div>
          <button
            onClick={logout}
            className="px-4 py-2 bg-red-600 hover:bg-red-700 text-white rounded-lg flex items-center gap-2"
          >
            <LogOut className="w-5 h-5" />
            Đăng Xuất
          </button>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 py-8">
        {/* Statistics Cards */}
        {stats && (
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
            {[
              { label: 'Chưa Xử Lý', value: stats.byStatus?.pending || 0, color: 'bg-blue-500' },
              { label: 'Đang Xử Lý', value: stats.byStatus?.in_progress || 0, color: 'bg-purple-500' },
              { label: 'Đã Giải Quyết', value: stats.byStatus?.resolved || 0, color: 'bg-green-500' },
              { label: 'Đóng', value: stats.byStatus?.closed || 0, color: 'bg-gray-500' },
            ].map((card, i) => (
              <div key={i} className="bg-white rounded-lg shadow p-6">
                <p className="text-gray-600 text-sm">{card.label}</p>
                <div className={`${card.color} text-white rounded-lg p-2 text-center mt-2`}>
                  <p className="text-3xl font-bold">{card.value}</p>
                </div>
              </div>
            ))}
          </div>
        )}

        {/* Charts */}
        {stats && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
            {categoryChartData && (
              <div className="bg-white rounded-lg shadow p-6">
                <h3 className="text-lg font-bold mb-4">Phản Ánh Theo Loại</h3>
                <Pie data={categoryChartData} />
              </div>
            )}
            {priorityChartData && (
              <div className="bg-white rounded-lg shadow p-6">
                <h3 className="text-lg font-bold mb-4">Phản Ánh Theo Mức Độ Ưu Tiên</h3>
                <Bar data={priorityChartData} />
              </div>
            )}
          </div>
        )}

        {/* Search & Filter */}
        <div className="bg-white rounded-lg shadow p-6 mb-6">
          <div className="space-y-4">
            {/* Search */}
            <form onSubmit={handleSearch} className="flex gap-2">
              <input
                type="text"
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                placeholder="Tìm kiếm phản ánh..."
                className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
              />
              <button
                type="submit"
                className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg flex items-center gap-2"
              >
                <Search className="w-5 h-5" />
                Tìm
              </button>
            </form>

            {/* Filters */}
            <div className="grid grid-cols-3 gap-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  <Filter className="w-4 h-4 inline mr-1" />
                  Trạng Thái
                </label>
                <select
                  value={filters.status}
                  onChange={(e) => setFilters({ ...filters, status: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg"
                >
                  <option value="">Tất cả</option>
                  <option value="pending">Chưa xử lý</option>
                  <option value="in_progress">Đang xử lý</option>
                  <option value="resolved">Đã giải quyết</option>
                  <option value="closed">Đóng</option>
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  <TrendingUp className="w-4 h-4 inline mr-1" />
                  Ưu Tiên
                </label>
                <select
                  value={filters.priority}
                  onChange={(e) => setFilters({ ...filters, priority: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg"
                >
                  <option value="">Tất cả</option>
                  <option value="low">Thấp</option>
                  <option value="medium">Trung bình</option>
                  <option value="high">Cao</option>
                  <option value="critical">Khẩn cấp</option>
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  <Filter className="w-4 h-4 inline mr-1" />
                  Loại
                </label>
                <select
                  value={filters.category}
                  onChange={(e) => setFilters({ ...filters, category: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg"
                >
                  <option value="">Tất cả</option>
                  <option value="Cơ sở vật chất">Cơ sở vật chất</option>
                  <option value="Giáo dục">Giáo dục</option>
                  <option value="Nhân viên">Nhân viên</option>
                  <option value="An toàn">An toàn</option>
                  <option value="Hành chính">Hành chính</option>
                  <option value="Bạo lực học đường">Bạo lực học đường</option>
                  <option value="Khác">Khác</option>
                </select>
              </div>
            </div>
          </div>
        </div>

        {/* Feedbacks Table */}
        <div className="bg-white rounded-lg shadow overflow-hidden">
          <table className="w-full">
            <thead className="bg-gray-100">
              <tr>
                <th className="px-6 py-3 text-left text-sm font-semibold text-gray-700">Tiêu Đề</th>
                <th className="px-6 py-3 text-left text-sm font-semibold text-gray-700">Học Sinh</th>
                <th className="px-6 py-3 text-left text-sm font-semibold text-gray-700">Loại</th>
                <th className="px-6 py-3 text-left text-sm font-semibold text-gray-700">Ưu Tiên</th>
                <th className="px-6 py-3 text-left text-sm font-semibold text-gray-700">Trạng Thái</th>
                <th className="px-6 py-3 text-left text-sm font-semibold text-gray-700">Hành Động</th>
              </tr>
            </thead>
            <tbody className="divide-y">
              {loading ? (
                <tr>
                  <td colSpan="6" className="px-6 py-4 text-center">Đang tải...</td>
                </tr>
              ) : feedbacks.length === 0 ? (
                <tr>
                  <td colSpan="6" className="px-6 py-4 text-center text-gray-500">Không có phản ánh nào</td>
                </tr>
              ) : (
                feedbacks.map(feedback => (
                  <tr key={feedback.id} className="hover:bg-gray-50">
                    <td className="px-6 py-4 font-medium text-gray-900">{feedback.title}</td>
                    <td className="px-6 py-4 text-sm text-gray-600">{feedback.student_name}</td>
                    <td className="px-6 py-4 text-sm">{feedback.predicted_category}</td>
                    <td className="px-6 py-4">
                      <span className={`px-2 py-1 rounded text-xs font-semibold ${getPriorityColor(feedback.predicted_priority)}`}>
                        {feedback.predicted_priority}
                      </span>
                    </td>
                    <td className="px-6 py-4">
                      <span className={`px-2 py-1 rounded text-xs font-semibold ${getStatusColor(feedback.status)}`}>
                        {feedback.status}
                      </span>
                    </td>
                    <td className="px-6 py-4">
                      <button
                        onClick={() => {
                          setSelectedFeedback(feedback);
                          setUpdateStatus(feedback.status);
                          setUpdateNotes(feedback.resolution_notes || '');
                        }}
                        className="text-blue-600 hover:text-blue-800 font-semibold"
                      >
                        Xem/Cập nhật
                      </button>
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </main>

      {/* Update Modal */}
      {selectedFeedback && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
          <div className="bg-white rounded-lg shadow-xl max-w-2xl w-full max-h-96 overflow-y-auto">
            <div className="p-6">
              <h2 className="text-xl font-bold mb-4">{selectedFeedback.title}</h2>

              <div className="space-y-4 mb-6">
                <p className="text-gray-600">{selectedFeedback.content}</p>

                <div className="grid grid-cols-2 gap-4 text-sm">
                  <div>
                    <p className="text-gray-500">Học Sinh</p>
                    <p className="font-semibold">{selectedFeedback.student_name}</p>
                  </div>
                  <div>
                    <p className="text-gray-500">Loại</p>
                    <p className="font-semibold">{selectedFeedback.predicted_category}</p>
                  </div>
                  <div>
                    <p className="text-gray-500">Ưu Tiên</p>
                    <p className="font-semibold">{selectedFeedback.predicted_priority}</p>
                  </div>
                  <div>
                    <p className="text-gray-500">Độ Tin Cậy</p>
                    <p className="font-semibold">{(selectedFeedback.confidence_score * 100).toFixed(0)}%</p>
                  </div>
                </div>
              </div>

              {/* Update Form */}
              <div className="space-y-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Trạng Thái</label>
                  <select
                    value={updateStatus}
                    onChange={(e) => setUpdateStatus(e.target.value)}
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg"
                  >
                    <option value="pending">Chưa xử lý</option>
                    <option value="in_progress">Đang xử lý</option>
                    <option value="resolved">Đã giải quyết</option>
                    <option value="closed">Đóng</option>
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">Ghi Chú</label>
                  <textarea
                    value={updateNotes}
                    onChange={(e) => setUpdateNotes(e.target.value)}
                    rows="3"
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg"
                    placeholder="Nhập ghi chú xử lý..."
                  />
                </div>

                <div className="flex gap-3 pt-4">
                  <button
                    onClick={handleUpdateStatus}
                    disabled={updating}
                    className="flex-1 px-4 py-2 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 text-white rounded-lg"
                  >
                    {updating ? 'Đang cập nhật...' : 'Cập nhật'}
                  </button>
                  <button
                    onClick={() => setSelectedFeedback(null)}
                    className="flex-1 px-4 py-2 bg-gray-300 hover:bg-gray-400 text-gray-800 rounded-lg"
                  >
                    Đóng
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default ManagerDashboard;
