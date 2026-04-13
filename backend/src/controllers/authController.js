// ============================================================
// Authentication Controller
// ============================================================

const ResponseHandler = require('../utils/responseHandler');
const { validateLogin } = require('../utils/validation');
const { generateToken } = require('../utils/jwt');
const User = require('../models/User');

class AuthController {
  /**
   * Login endpoint
   * POST /api/auth/login
   */
  static async login(req, res) {
    try {
      // Validate input
      const { error, value } = validateLogin(req.body);
      if (error) {
        return ResponseHandler.error(res, error.details[0].message, 400);
      }

      // Verify credentials
      const user = await User.verifyPassword(value.email, value.password);
      if (!user) {
        return ResponseHandler.error(res, 'Email hoặc mật khẩu không chính xác', 401);
      }

      if (!user.is_active) {
        return ResponseHandler.error(res, 'Tài khoản đã bị vô hiệu hóa', 403);
      }

      // Generate token
      const token = generateToken({
        id: user.id,
        email: user.email,
        role: user.role,
      });

      return ResponseHandler.success(res, {
        token,
        user,
      }, 'Đăng nhập thành công');
    } catch (error) {
      console.error('[Login Error]', error);
      return ResponseHandler.error(res, 'Lỗi máy chủ', 500);
    }
  }

  /**
   * Get current user info
   * GET /api/auth/me
   */
  static async getMe(req, res) {
    try {
      const user = await User.findById(req.user.id);
      if (!user) {
        return ResponseHandler.error(res, 'Không tìm thấy người dùng', 404);
      }

      return ResponseHandler.success(res, user, 'Thành công');
    } catch (error) {
      console.error('[GetMe Error]', error);
      return ResponseHandler.error(res, 'Lỗi máy chủ', 500);
    }
  }

  /**
   * Logout (frontend xóa token)
   * POST /api/auth/logout
   */
  static async logout(req, res) {
    // JWT không cần logout phía backend, chỉ xóa token phía frontend
    return ResponseHandler.success(res, null, 'Đăng xuất thành công');
  }
}

module.exports = AuthController;
