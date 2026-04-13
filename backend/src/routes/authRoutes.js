// ============================================================
// Authentication Routes
// ============================================================

const express = require('express');
const AuthController = require('../controllers/authController');
const { authMiddleware } = require('../middlewares/authMiddleware');

const router = express.Router();

/**
 * POST /api/auth/login
 * Public endpoint - Đăng nhập
 */
router.post('/login', AuthController.login);

/**
 * GET /api/auth/me
 * Protected endpoint - Lấy thông tin user hiện tại
 */
router.get('/me', authMiddleware, AuthController.getMe);

/**
 * POST /api/auth/logout
 * Protected endpoint - Đăng xuất (chủ yếu cho frontend xóa token)
 */
router.post('/logout', authMiddleware, AuthController.logout);

module.exports = router;
