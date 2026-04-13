// ============================================================
// Authentication & Authorization Middleware
// ============================================================

const ResponseHandler = require('../utils/responseHandler');
const { verifyToken, extractToken } = require('../utils/jwt');

/**
 * Middleware để verify JWT token
 * Gắn user info vào req.user
 */
const authMiddleware = (req, res, next) => {
  try {
    const authHeader = req.headers.authorization;
    const token = extractToken(authHeader);

    if (!token) {
      return ResponseHandler.error(res, 'Thiếu token xác thực', 401);
    }

    const decoded = verifyToken(token);
    req.user = decoded;
    next();
  } catch (error) {
    return ResponseHandler.error(res, error.message, 401);
  }
};

/**
 * Middleware để check role (chỉ cho student)
 */
const studentOnly = (req, res, next) => {
  if (req.user.role !== 'student') {
    return ResponseHandler.error(res, 'Chỉ học sinh được phép truy cập', 403);
  }
  next();
};

/**
 * Middleware để check role (chỉ cho manager)
 */
const managerOnly = (req, res, next) => {
  if (req.user.role !== 'manager') {
    return ResponseHandler.error(res, 'Chỉ quản lý được phép truy cập', 403);
  }
  next();
};

/**
 * Middleware error handler
 */
const errorHandler = (err, req, res, next) => {
  console.error('[ERROR]', err);
  const statusCode = err.statusCode || 500;
  const message = err.message || 'Lỗi server nội bộ';
  ResponseHandler.error(res, message, statusCode);
};

module.exports = {
  authMiddleware,
  studentOnly,
  managerOnly,
  errorHandler,
};
