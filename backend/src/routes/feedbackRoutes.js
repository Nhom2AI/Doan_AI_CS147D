// ============================================================
// Feedback Routes
// ============================================================

const express = require('express');
const FeedbackController = require('../controllers/feedbackController');
const { authMiddleware, studentOnly, managerOnly } = require('../middlewares/authMiddleware');

const router = express.Router();

// Tất cả routes cần authentication
router.use(authMiddleware);

/**
 * POST /api/feedbacks
 * Student: Tạo phản ánh mới
 */
router.post('/', studentOnly, FeedbackController.createFeedback);

/**
 * GET /api/feedbacks
 * Cả Student và Manager:
 * - Student: xem phản ánh của mình
 * - Manager: xem tất cả phản ánh
 */
router.get('/', FeedbackController.getAllFeedbacks);

/**
 * GET /api/feedbacks/:id
 * Xem chi tiết phản ánh
 */
router.get('/:id', FeedbackController.getFeedback);

/**
 * PATCH /api/feedbacks/:id
 * Manager: Cập nhật trạng thái xử lý
 */
router.patch('/:id', managerOnly, FeedbackController.updateFeedback);

/**
 * GET /api/feedbacks/search?q=keyword
 * Tìm kiếm phản ánh
 */
router.get('/search/query', FeedbackController.searchFeedbacks);

/**
 * GET /api/feedbacks/stats/overview
 * Manager: Lấy thống kê
 */
router.get('/stats/overview', managerOnly, FeedbackController.getStatistics);

module.exports = router;
