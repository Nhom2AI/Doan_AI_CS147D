// ============================================================
// Main Express Application
// ============================================================

const express = require('express');
const cors = require('cors');
require('dotenv').config();

const { testConnection, pool } = require('./config/database');
const { errorHandler } = require('./middlewares/authMiddleware');
const authRoutes = require('./routes/authRoutes');
const feedbackRoutes = require('./routes/feedbackRoutes');
const NLPService = require('./services/nlpService');

const app = express();
const PORT = process.env.PORT || 5000;

// ============================================================
// MIDDLEWARE
// ============================================================

// CORS
app.use(cors({
  origin: (process.env.CORS_ORIGIN || 'http://localhost:3000').split(','),
  credentials: true,
}));

// Body parser
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Logging middleware
app.use((req, res, next) => {
  console.log(`[${new Date().toISOString()}] ${req.method} ${req.path}`);
  next();
});

// ============================================================
// HEALTH CHECK
// ============================================================

/**
 * GET /health
 * Server health check
 */
app.get('/health', (req, res) => {
  res.json({ status: 'ok', timestamp: new Date().toISOString() });
});

/**
 * GET /health/db
 * Database health check
 */
app.get('/health/db', async (req, res) => {
  try {
    const isConnected = await testConnection();
    res.json({
      status: isConnected ? 'ok' : 'error',
      database: 'mysql',
      timestamp: new Date().toISOString(),
    });
  } catch (error) {
    res.status(500).json({ status: 'error', message: error.message });
  }
});

/**
 * GET /health/ai
 * AI Service health check
 */
app.get('/health/ai', async (req, res) => {
  try {
    const isHealthy = await NLPService.healthCheck();
    res.json({
      status: isHealthy ? 'ok' : 'error',
      service: 'nlp',
      timestamp: new Date().toISOString(),
    });
  } catch (error) {
    res.status(500).json({ status: 'error', message: error.message });
  }
});

// ============================================================
// API ROUTES
// ============================================================

/**
 * Authentication routes
 */
app.use('/api/auth', authRoutes);

/**
 * Feedback routes
 */
app.use('/api/feedbacks', feedbackRoutes);

// ============================================================
// 404 HANDLER
// ============================================================

app.use((req, res) => {
  res.status(404).json({
    success: false,
    message: 'Endpoint không được tìm thấy',
    path: req.path,
  });
});

// ============================================================
// ERROR HANDLER
// ============================================================

app.use(errorHandler);

// ============================================================
// SERVER STARTUP
// ============================================================

const startServer = async () => {
  try {
    // Test database connection
    const dbConnected = await testConnection();
    if (!dbConnected) {
      console.error('[FATAL] Không thể kết nối tới MySQL. Dừng server.');
      process.exit(1);
    }

    // Test AI service (optional - không ngừng server nếu AI không khả dụng)
    const aiHealthy = await NLPService.healthCheck();
    console.log(`[AI Service] Status: ${aiHealthy ? '✓ Online' : '✗ Offline'}`);

    // Start server
    app.listen(PORT, () => {
      console.log(`
╔════════════════════════════════════════════════════════════╗
║   School Feedback NLP - Backend Server                    ║
║   API running on: http://localhost:${PORT}                    ║
║   Environment: ${process.env.NODE_ENV || 'development'}                         ║
╚════════════════════════════════════════════════════════════╝
      `);
    });
  } catch (error) {
    console.error('[FATAL] Error starting server:', error);
    process.exit(1);
  }
};

// Graceful shutdown
process.on('SIGINT', async () => {
  console.log('\n[Server] Shutting down gracefully...');
  await pool.end();
  process.exit(0);
});

module.exports = app;

// Start server only if this is the main module
if (require.main === module) {
  startServer();
}
