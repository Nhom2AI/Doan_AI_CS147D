// ============================================================
// Feedback Model
// ============================================================

const { query, queryOne } = require('../config/database');

class Feedback {
  /**
   * Tạo feedback mới
   */
  static async create(feedbackData) {
    const {
      student_id,
      title,
      content,
      initial_category,
      predicted_category,
      predicted_priority,
      confidence_score,
    } = feedbackData;

    const result = await query(
      `INSERT INTO feedbacks (
        student_id, title, content, initial_category,
        predicted_category, predicted_priority, confidence_score
      ) VALUES (?, ?, ?, ?, ?, ?, ?)`,
      [
        student_id,
        title,
        content,
        initial_category || null,
        predicted_category || null,
        predicted_priority || 'low',
        confidence_score || 0,
      ]
    );

    return result.insertId;
  }

  /**
   * Get feedback by ID
   */
  static async findById(id) {
    const feedback = await queryOne(
      `SELECT f.*, u.full_name as student_name, u.student_id, u.email as student_email
       FROM feedbacks f
       JOIN users u ON f.student_id = u.id
       WHERE f.id = ?`,
      [id]
    );
    return feedback;
  }

  /**
   * Get all feedbacks (with pagination)
   */
  static async getAll(page = 1, limit = 10, filters = {}) {
    let sql = `SELECT f.*, u.full_name as student_name, u.student_id
              FROM feedbacks f
              JOIN users u ON f.student_id = u.id`;
    const values = [];

    // Apply filters
    const whereClauses = [];
    if (filters.status) {
      whereClauses.push('f.status = ?');
      values.push(filters.status);
    }
    if (filters.priority) {
      whereClauses.push('f.predicted_priority = ?');
      values.push(filters.priority);
    }
    if (filters.category) {
      whereClauses.push('f.predicted_category = ?');
      values.push(filters.category);
    }
    if (filters.student_id) {
      whereClauses.push('f.student_id = ?');
      values.push(filters.student_id);
    }

    if (whereClauses.length > 0) {
      sql += ' WHERE ' + whereClauses.join(' AND ');
    }

    sql += ' ORDER BY f.created_at DESC';

    // Pagination
    const offset = (page - 1) * limit;
    sql += ` LIMIT ? OFFSET ?`;
    values.push(limit, offset);

    const feedbacks = await query(sql, values);

    // Get total count
    let countSql = 'SELECT COUNT(*) as total FROM feedbacks f';
    if (whereClauses.length > 0) {
      countSql += ' WHERE ' + whereClauses.join(' AND ');
    }
    const countResult = await queryOne(countSql, values.slice(0, values.length - 2));
    const total = countResult.total;

    return { feedbacks, total };
  }

  /**
   * Get feedbacks by student
   */
  static async getByStudent(student_id, page = 1, limit = 10) {
    return this.getAll(page, limit, { student_id });
  }

  /**
   * Update feedback (AI prediction)
   */
  static async updatePrediction(id, predictionData) {
    const { category, priority, confidence } = predictionData;

    await query(
      `UPDATE feedbacks 
       SET predicted_category = ?, predicted_priority = ?, confidence_score = ?
       WHERE id = ?`,
      [category, priority, confidence, id]
    );
  }

  /**
   * Update feedback status
   */
  static async updateStatus(id, status, resolved_by, resolution_notes = null) {
    const now = new Date();

    await query(
      `UPDATE feedbacks 
       SET status = ?, resolved_by = ?, resolution_notes = ?, resolved_at = ?
       WHERE id = ?`,
      [status, resolved_by, resolution_notes, status === 'resolved' ? now : null, id]
    );
  }

  /**
   * Get statistics
   */
  static async getStatistics() {
    // Count by status
    const byStatus = await query(
      `SELECT status, COUNT(*) as count 
       FROM feedbacks 
       GROUP BY status`
    );

    // Count by priority
    const byPriority = await query(
      `SELECT predicted_priority, COUNT(*) as count 
       FROM feedbacks 
       GROUP BY predicted_priority`
    );

    // Count by category
    const byCategory = await query(
      `SELECT predicted_category, COUNT(*) as count 
       FROM feedbacks 
       WHERE predicted_category IS NOT NULL
       GROUP BY predicted_category`
    );

    // Recent feedbacks (last 7 days)
    const recent = await query(
      `SELECT DATE(created_at) as date, COUNT(*) as count 
       FROM feedbacks 
       WHERE created_at >= DATE_SUB(NOW(), INTERVAL 7 DAY)
       GROUP BY DATE(created_at)
       ORDER BY date ASC`
    );

    return {
      byStatus: Object.fromEntries(byStatus.map(s => [s.status, s.count])),
      byPriority: Object.fromEntries(byPriority.map(p => [p.predicted_priority, p.count])),
      byCategory: Object.fromEntries(byCategory.map(c => [c.predicted_category, c.count])),
      recent,
    };
  }

  /**
   * Search feedbacks by keyword
   */
  static async search(keyword, page = 1, limit = 10) {
    const searchTerm = `%${keyword}%`;
    const offset = (page - 1) * limit;

    const feedbacks = await query(
      `SELECT f.*, u.full_name as student_name 
       FROM feedbacks f
       JOIN users u ON f.student_id = u.id
       WHERE f.title LIKE ? OR f.content LIKE ?
       ORDER BY f.created_at DESC
       LIMIT ? OFFSET ?`,
      [searchTerm, searchTerm, limit, offset]
    );

    const countResult = await queryOne(
      `SELECT COUNT(*) as total FROM feedbacks 
       WHERE title LIKE ? OR content LIKE ?`,
      [searchTerm, searchTerm]
    );

    return { feedbacks, total: countResult.total };
  }
}

module.exports = Feedback;
