// ============================================================
// User Model
// ============================================================

const { query, queryOne } = require('../config/database');
const { hashPassword, comparePassword } = require('../utils/hashing');

class User {
  /**
   * Tìm user by email
   */
  static async findByEmail(email) {
    return queryOne('SELECT * FROM users WHERE email = ?', [email]);
  }

  /**
   * Tìm user by ID
   */
  static async findById(id) {
    return queryOne('SELECT id, email, full_name, role, student_id, class, is_active, created_at FROM users WHERE id = ?', [id]);
  }

  /**
   * Tạo user mới
   */
  static async create(userData) {
    const { email, password, full_name, role, student_id, class: className } = userData;
    const hashedPassword = hashPassword(password);

    const result = await query(
      'INSERT INTO users (email, password, full_name, role, student_id, class) VALUES (?, ?, ?, ?, ?, ?)',
      [email, hashedPassword, full_name, role, student_id, className]
    );

    return result.insertId;
  }

  /**
   * Verify password
   */
  static async verifyPassword(email, password) {
    const user = await this.findByEmail(email);
    if (!user) return null;

    const isMatch = comparePassword(password, user.password);
    if (!isMatch) return null;

    // Return user without password
    const { password: _, ...userWithoutPassword } = user;
    return userWithoutPassword;
  }

  /**
   * Get all students
   */
  static async getAllStudents() {
    return query('SELECT id, email, full_name, student_id, class FROM users WHERE role = ? ORDER BY full_name', ['student']);
  }

  /**
   * Get all managers
   */
  static async getAllManagers() {
    return query('SELECT id, email, full_name FROM users WHERE role = ? ORDER BY full_name', ['manager']);
  }

  /**
   * Update user
   */
  static async update(id, updates) {
    const fields = [];
    const values = [];

    Object.keys(updates).forEach((key) => {
      if (updates[key] !== undefined) {
        fields.push(`${key} = ?`);
        values.push(updates[key]);
      }
    });

    if (fields.length === 0) return false;

    values.push(id);
    const sql = `UPDATE users SET ${fields.join(', ')} WHERE id = ?`;
    await query(sql, values);
    return true;
  }
}

module.exports = User;
