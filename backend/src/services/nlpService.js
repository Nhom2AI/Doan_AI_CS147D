// ============================================================
// NLP Service - Giao tiếp với AI Module
// ============================================================

const axios = require('axios');
require('dotenv').config();

const AI_SERVICE_URL = process.env.AI_SERVICE_URL || 'http://localhost:5001';
const AI_TIMEOUT = parseInt(process.env.AI_SERVICE_TIMEOUT || '30000');

class NLPService {
  /**
   * Gọi predict API của AI module
   * @param {string} text - Text cần phân loại
   * @returns {Promise} Prediction result: { category, priority, confidence }
   */
  static async predictFeedback(text) {
    try {
      const response = await axios.post(
        `${AI_SERVICE_URL}/api/predict`,
        { text },
        { timeout: AI_TIMEOUT }
      );

      return {
        category: response.data.category || 'Khác',
        priority: response.data.priority || 'low',
        confidence: response.data.confidence || 0,
      };
    } catch (error) {
      console.error('[NLP Service Error]', error.message);

      // Fallback: trả về default values nếu AI không khả dụng
      return {
        category: 'Khác',
        priority: 'low',
        confidence: 0,
      };
    }
  }

  /**
   * Batch predict - phân loại nhiều text cùng lúc
   */
  static async predictBatch(texts) {
    try {
      const response = await axios.post(
        `${AI_SERVICE_URL}/api/predict-batch`,
        { texts },
        { timeout: AI_TIMEOUT }
      );

      return response.data.predictions || [];
    } catch (error) {
      console.error('[NLP Batch Predict Error]', error.message);
      return texts.map(() => ({
        category: 'Khác',
        priority: 'low',
        confidence: 0,
      }));
    }
  }

  /**
   * Health check AI service
   */
  static async healthCheck() {
    try {
      const response = await axios.get(
        `${AI_SERVICE_URL}/health`,
        { timeout: 5000 }
      );
      return response.data.status === 'ok';
    } catch (error) {
      console.error('[AI Service Health Check Error]', error.message);
      return false;
    }
  }
}

module.exports = NLPService;
