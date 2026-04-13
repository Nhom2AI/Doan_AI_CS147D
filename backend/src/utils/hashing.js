// ============================================================
// Password Hashing Utility
// ============================================================

const crypto = require('crypto');

/**
 * Hash password using SHA256 (simple for demo)
 * Trong production, nên dùng bcrypt với salt
 * @param {string} password - Plain text password
 * @returns {string} Hashed password
 */
const hashPassword = (password) => {
  return crypto.createHash('sha256').update(password).digest('hex');
};

/**
 * Compare password with hash
 * @param {string} password - Plain text password
 * @param {string} hash - Hashed password
 * @returns {boolean} True if match
 */
const comparePassword = (password, hash) => {
  return hashPassword(password) === hash;
};

module.exports = {
  hashPassword,
  comparePassword,
};
