// ============================================================
// Validation Helper Functions
// ============================================================

const Joi = require('joi');

/**
 * Validate email format
 */
const validateEmail = (email) => {
  const schema = Joi.string().email({ tlds: { allow: false } }).required();
  return schema.validate(email);
};

/**
 * Validate login
 */
const validateLogin = (data) => {
  const schema = Joi.object({
    email: Joi.string()
      .pattern(/^[^\s@]+@[^\s@]+\.[^\s@]+$/) // Allow any email format including .local domains
      .required()
      .messages({
        'string.pattern.base': 'Email không hợp lệ',
        'any.required': 'Email là bắt buộc',
      }),
    password: Joi.string().min(6).required().messages({
      'string.min': 'Mật khẩu phải ít nhất 6 ký tự',
      'any.required': 'Mật khẩu là bắt buộc',
    }),
  });
  return schema.validate(data);
};

/**
 * Validate feedback
 */
const validateFeedback = (data) => {
  const schema = Joi.object({
    title: Joi.string().min(3).max(255).required().messages({
      'string.min': 'Tiêu đề phải ít nhất 3 ký tự',
      'any.required': 'Tiêu đề là bắt buộc',
    }),
    content: Joi.string().min(10).required().messages({
      'string.min': 'Nội dung phải ít nhất 10 ký tự',
      'any.required': 'Nội dung là bắt buộc',
    }),
    initial_category: Joi.string().allow('').optional(),
  });
  return schema.validate(data);
};

/**
 * Validate update feedback status
 */
const validateUpdateFeedback = (data) => {
  const schema = Joi.object({
    status: Joi.string()
      .valid('pending', 'in_progress', 'resolved', 'closed')
      .required(),
    resolution_notes: Joi.string().allow('').optional(),
  });
  return schema.validate(data);
};

module.exports = {
  validateEmail,
  validateLogin,
  validateFeedback,
  validateUpdateFeedback,
};
