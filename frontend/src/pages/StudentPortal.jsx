// ============================================================
// Student Portal - Trang chính cho học sinh
// ============================================================

import React, { useState, useEffect } from 'react';
import { Send, History, AlertCircle } from 'lucide-react';
import { feedbackAPI } from '../utils/api';
import useAuth from '../hooks/useAuth';

const StudentPortal = () => {
  const { user, logout } = useAuth();
  const [activeTab, setActiveTab] = useState('create');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  // Form state
  const [formData, setFormData] = useState({
    title: '',
    content: '',
    initial_category: '',
  });

  // Feedbacks state
  const [feedbacks, setFeedbacks] = useState([]);
  const [feedbacksLoading, setFeedbacksLoading] = useState(false);

  // Load feedbacks khi tab chuyển
  useEffect(() => {
    if (activeTab === 'history') {
      loadFeedbacks();
    }
  }, [activeTab]);

  const loadFeedbacks = async () => {
    try {
      setFeedbacksLoading(true);
      const { data } = await feedbackAPI.getAll(1, 10);
      setFeedbacks(data.data);
    } catch (err) {
      console.error('Error loading feedbacks:', err);
    } finally {
      setFeedbacksLoading(false);
    }
  };

  const handleFormChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setSuccess('');
    setLoading(true);

    try {
      if (!formData.title.trim() || !formData.content.trim()) {
        setError('Vui lòng điền đầy đủ tiêu đề và nội dung');
        return;
      }

      const { data } = await feedbackAPI.create(formData);
      setSuccess('Gửi phản ánh thành công!');
      setFormData({ title: '', content: '', initial_category: '' });

      // Reload feedbacks
      setTimeout(() => loadFeedbacks(), 500);
    } catch (err) {
      setError(err.response?.data?.message || 'Lỗi gửi phản ánh');
    } finally {
      setLoading(false);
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

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
          <div>
            <h1 className="text-2xl font-bold text-gray-800">Cổng Học Sinh</h1>
            <p className="text-gray-600">Xin chào, {user?.full_name}</p>
          </div>
          <button
            onClick={logout}
            className="px-4 py-2 bg-red-600 hover:bg-red-700 text-white rounded-lg"
          >
            Đăng Xuất
          </button>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-4xl mx-auto px-4 py-8">
        {/* Tabs */}
        <div className="flex gap-2 mb-6">
          <button
            onClick={() => setActiveTab('create')}
            className={`px-6 py-2 rounded-lg font-semibold transition ${
              activeTab === 'create'
                ? 'bg-blue-600 text-white'
                : 'bg-white text-gray-700 border border-gray-300'
            }`}
          >
            <Send className="w-4 h-4 inline mr-2" />
            Gửi Phản Ánh
          </button>
          <button
            onClick={() => setActiveTab('history')}
            className={`px-6 py-2 rounded-lg font-semibold transition ${
              activeTab === 'history'
                ? 'bg-blue-600 text-white'
                : 'bg-white text-gray-700 border border-gray-300'
            }`}
          >
            <History className="w-4 h-4 inline mr-2" />
            Lịch Sử
          </button>
        </div>

        {/* CREATE FEEDBACK TAB */}
        {activeTab === 'create' && (
          <div className="bg-white rounded-lg shadow p-6">
            <h2 className="text-xl font-bold mb-4">Gửi Phản Ánh Của Bạn</h2>

            {error && (
              <div className="mb-4 p-4 bg-red-50 border border-red-200 rounded-lg flex gap-2">
                <AlertCircle className="w-5 h-5 text-red-600" />
                <p className="text-red-700">{error}</p>
              </div>
            )}

            {success && (
              <div className="mb-4 p-4 bg-green-50 border border-green-200 rounded-lg">
                <p className="text-green-700">{success}</p>
              </div>
            )}

            <form onSubmit={handleSubmit} className="space-y-4">
              {/* Title */}
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Tiêu Đề
                </label>
                <input
                  type="text"
                  name="title"
                  value={formData.title}
                  onChange={handleFormChange}
                  disabled={loading}
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
                  placeholder="Nhập tiêu đề phản ánh..."
                />
              </div>

              {/* Content */}
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Nội Dung Chi Tiết
                </label>
                <textarea
                  name="content"
                  value={formData.content}
                  onChange={handleFormChange}
                  disabled={loading}
                  rows="6"
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
                  placeholder="Mô tả chi tiết vấn đề của bạn..."
                />
              </div>

              {/* Category */}
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Loại Phản Ánh (Tùy Chọn)
                </label>
                <select
                  name="initial_category"
                  value={formData.initial_category}
                  onChange={handleFormChange}
                  disabled={loading}
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
                >
                  <option value="">-- Chọn loại --</option>
                  <option value="Cơ sở vật chất">Cơ sở vật chất</option>
                  <option value="Giáo dục">Giáo dục</option>
                  <option value="Nhân viên">Nhân viên</option>
                  <option value="An toàn">An toàn</option>
                  <option value="Hành chính">Hành chính</option>
                  <option value="Bạo lực học đường">Bạo lực học đường</option>
                </select>
              </div>

              {/* Submit */}
              <button
                type="submit"
                disabled={loading}
                className="w-full bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 text-white font-bold py-2 rounded-lg transition"
              >
                {loading ? 'Đang gửi...' : 'Gửi Phản Ánh'}
              </button>
            </form>
          </div>
        )}

        {/* HISTORY TAB */}
        {activeTab === 'history' && (
          <div className="space-y-4">
            <h2 className="text-xl font-bold">Lịch Sử Phản Ánh</h2>

            {feedbacksLoading ? (
              <div className="text-center py-8">Đang tải...</div>
            ) : feedbacks.length === 0 ? (
              <div className="text-center py-8 text-gray-500">
                Bạn chưa gửi phản ánh nào
              </div>
            ) : (
              feedbacks.map(feedback => (
                <div key={feedback.id} className="bg-white rounded-lg shadow p-6">
                  <div className="flex justify-between items-start mb-2">
                    <h3 className="text-lg font-semibold text-gray-800">
                      {feedback.title}
                    </h3>
                    <div className="flex gap-2">
                      <span className={`px-3 py-1 rounded-full text-xs font-semibold ${getPriorityColor(feedback.predicted_priority)}`}>
                        {feedback.predicted_priority}
                      </span>
                      <span className="px-3 py-1 bg-blue-100 text-blue-800 rounded-full text-xs font-semibold">
                        {feedback.status}
                      </span>
                    </div>
                  </div>

                  <p className="text-gray-600 mb-3">{feedback.content}</p>

                  <div className="grid grid-cols-2 gap-4 text-sm">
                    <div>
                      <p className="text-gray-500">Loại Phản Ánh</p>
                      <p className="font-semibold">{feedback.predicted_category}</p>
                    </div>
                    <div>
                      <p className="text-gray-500">Độ Tin Cậy</p>
                      <p className="font-semibold">{(feedback.confidence_score * 100).toFixed(0)}%</p>
                    </div>
                    <div>
                      <p className="text-gray-500">Ngày Gửi</p>
                      <p className="font-semibold">{new Date(feedback.created_at).toLocaleDateString('vi-VN')}</p>
                    </div>
                    {feedback.resolved_at && (
                      <div>
                        <p className="text-gray-500">Xử Lý Lúc</p>
                        <p className="font-semibold">{new Date(feedback.resolved_at).toLocaleDateString('vi-VN')}</p>
                      </div>
                    )}
                  </div>

                  {feedback.resolution_notes && (
                    <div className="mt-3 p-3 bg-gray-50 rounded">
                      <p className="text-sm text-gray-600">
                        <span className="font-semibold">Ghi Chú:</span> {feedback.resolution_notes}
                      </p>
                    </div>
                  )}
                </div>
              ))
            )}
          </div>
        )}
      </main>
    </div>
  );
};

export default StudentPortal;
