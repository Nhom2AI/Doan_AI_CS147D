// ============================================================
// Database Connection Configuration
// ============================================================
const mysql = require('mysql2/promise');
require('dotenv').config();

/**
 * Tạo pool kết nối MySQL với promise support
 * @returns {Object} MySQL connection pool
 */
const createPool = () => {
  return mysql.createPool({
    host: process.env.DB_HOST || 'localhost',
    port: process.env.DB_PORT || 3306,
    user: process.env.DB_USER || 'root',
    password: process.env.DB_PASSWORD || '091105',
    database: process.env.DB_NAME || 'school_feedback_nlp',
    waitForConnections: true,
    connectionLimit: 10,
    queueLimit: 0,
    enableKeepAlive: true,
    keepAliveInitialDelayMs: 0,
  });
};

const pool = createPool();

/**
 * Kiểm tra kết nối database
 */
const testConnection = async () => {
  try {
    const connection = await pool.getConnection();
    console.log('[DB] ✓ Kết nối MySQL thành công');
    connection.release();
    return true;
  } catch (error) {
    console.error('[DB] ✗ Lỗi kết nối MySQL:', error.message);
    return false;
  }
};

/**
 * Thực thi query với pool connection
 * @param {string} query - SQL query
 * @param {Array} values - Query parameters
 * @returns {Promise} Query result
 */
const query = async (sql, values = []) => {
  try {
    const connection = await pool.getConnection();
    const [results] = await connection.query(sql, values);
    connection.release();
    return results;
  } catch (error) {
    console.error('[DB] Query Error:', error);
    throw error;
  }
};

/**
 * Execute query và trả về single row
 */
const queryOne = async (sql, values = []) => {
  const results = await query(sql, values);
  return results.length > 0 ? results[0] : null;
};

module.exports = {
  pool,
  query,
  queryOne,
  testConnection,
};
