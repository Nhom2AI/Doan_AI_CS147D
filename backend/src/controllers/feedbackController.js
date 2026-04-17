// ============================================================
// Feedback Controller
// ============================================================

const ResponseHandler = require('../utils/responseHandler');
const { validateFeedback, validateUpdateFeedback } = require('../utils/validation');
const Feedback = require('../models/Feedback');
const NLPService = require('../services/nlpService');

class FeedbackController {
  /**
   * Tạo feedback mới
   * POST /api/feedbacks
   */
  static async createFeedback(req, res) {
    try {
      // Validate input
      const { error, value } = validateFeedback(req.body);
      if (error) {
        return ResponseHandler.error(res, error.details[0].message, 400);
      }

      // Combine title + content để gửi tới AI
      const textToPredict = `${value.title}. ${value.content}`;

      // Gọi NLP service để dự đoán
      const prediction = await NLPService.predictFeedback(textToPredict);

      // Tạo feedback trong DB
      const feedbackData = {
        student_id: req.user.id,
        title: value.title,
        content: value.content,
        initial_category: value.initial_category,
        predicted_category: prediction.category,
        predicted_priority: prediction.priority,
        confidence_score: prediction.confidence,
      };

      const feedbackId = await Feedback.create(feedbackData);

      // Fetch created feedback
      const createdFeedback = await Feedback.findById(feedbackId);

      return ResponseHandler.success(res, createdFeedback, 'Gửi phản ánh thành công', 201);
    } catch (error) {
      console.error('[Create Feedback Error]', error);
      return ResponseHandler.error(res, 'Lỗi máy chủ', 500);
    }
  }

  /**
   * Get feedback details
   * GET /api/feedbacks/:id
   */
  static async getFeedback(req, res) {
    try {
      const feedback = await Feedback.findById(req.params.id);
      if (!feedback) {
        return ResponseHandler.error(res, 'Không tìm thấy phản ánh', 404);
      }

      // Check permission: Student chỉ xem phản ánh của mình
      if (req.user.role === 'student' && feedback.student_id !== req.user.id) {
        return ResponseHandler.error(res, 'Không có quyền', 403);
      }

      return ResponseHandler.success(res, feedback);
    } catch (error) {
      console.error('[Get Feedback Error]', error);
      return ResponseHandler.error(res, 'Lỗi máy chủ', 500);
    }
  }

  /**
   * Get all feedbacks (với filter)
   * GET /api/feedbacks?page=1&limit=10&status=pending&priority=high
   */
  static async getAllFeedbacks(req, res) {
    try {
      const page = parseInt(req.query.page) || 1;
      const limit = parseInt(req.query.limit) || 10;

      const filters = {};
      if (req.query.status) filters.status = req.query.status;
      if (req.query.priority) filters.priority = req.query.priority;
      if (req.query.category) filters.category = req.query.category;

      // Student chỉ xem phản ánh của mình
      if (req.user.role === 'student') {
        filters.student_id = req.user.id;
      }

      const { feedbacks, total } = await Feedback.getAll(page, limit, filters);

      return ResponseHandler.paginated(res, feedbacks, total, page, limit);
    } catch (error) {
      console.error('[Get All Feedbacks Error]', error);
      return ResponseHandler.error(res, 'Lỗi máy chủ', 500);
    }
  }

  /**
   * Update feedback status (chỉ Manager)
   * PATCH /api/feedbacks/:id
   */
  static async updateFeedback(req, res) {
    try {
      // Validate input
      const { error, value } = validateUpdateFeedback(req.body);
      if (error) {
        return ResponseHandler.error(res, error.details[0].message, 400);
      }

      const feedback = await Feedback.findById(req.params.id);
      if (!feedback) {
        return ResponseHandler.error(res, 'Không tìm thấy phản ánh', 404);
      }

      // Update status
      await Feedback.updateStatus(
        req.params.id,
        value.status,
        req.user.id,
        value.resolution_notes
      );

      // Fetch updated feedback
      const updatedFeedback = await Feedback.findById(req.params.id);

      return ResponseHandler.success(res, updatedFeedback, 'Cập nhật thành công');
    } catch (error) {
      console.error('[Update Feedback Error]', error);
      return ResponseHandler.error(res, 'Lỗi máy chủ', 500);
    }
  }

  /**
   * Search feedbacks
   * GET /api/feedbacks/search?q=keyword
   */
  static async searchFeedbacks(req, res) {
    try {
      const keyword = req.query.q || '';
      const page = parseInt(req.query.page) || 1;
      const limit = parseInt(req.query.limit) || 10;

      if (!keyword) {
        return ResponseHandler.error(res, 'Keyword là bắt buộc', 400);
      }

      const { feedbacks, total } = await Feedback.search(keyword, page, limit);

      return ResponseHandler.paginated(res, feedbacks, total, page, limit);
    } catch (error) {
      console.error('[Search Feedbacks Error]', error);
      return ResponseHandler.error(res, 'Lỗi máy chủ', 500);
    }
  }

  /**
   * Get statistics (chỉ Manager)
   * GET /api/feedbacks/stats/overview
   */
  static async getStatistics(req, res) {
    try {
      const stats = await Feedback.getStatistics();
      return ResponseHandler.success(res, stats, 'Thành công');
    } catch (error) {
      console.error('[Get Statistics Error]', error);
      return ResponseHandler.error(res, 'Lỗi máy chủ', 500);
    }
  }
}

module.exports = FeedbackController;
