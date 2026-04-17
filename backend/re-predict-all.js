const mysql = require('mysql2/promise');
const axios = require('axios');
require('dotenv').config();

// DB config
const DB_CONFIG = {
  host: process.env.DB_HOST || 'localhost',
  user: process.env.DB_USER || 'root',
  password: process.env.DB_PASSWORD || 'password',
  database: process.env.DB_NAME || 'school_feedback_nlp',
};

const PYTHON_API = 'http://localhost:5001/predict';

/**
 * Re-predict all feedbacks
 */
async function rePredictAll() {
  let connection;
  try {
    console.log('\n' + '='.repeat(70));
    console.log('Re-predicting All Feedbacks with Improved Model');
    console.log('='.repeat(70) + '\n');

    // Connect to database
    connection = await mysql.createConnection(DB_CONFIG);
    console.log('[Database] Connected successfully\n');

    // Get all feedbacks
    const [feedbacks] = await connection.query(
      'SELECT id, title, content FROM feedbacks ORDER BY id'
    );

    const total = feedbacks.length;
    console.log(`[Total] Found ${total} feedbacks\n`);

    let updated = 0;
    let errors = 0;

    // Process each feedback
    for (let idx = 0; idx < feedbacks.length; idx++) {
      try {
        const { id, title, content } = feedbacks[idx];
        const text = `${title}. ${content}`;

        // Call Python API to predict
        try {
          const response = await axios.post(
            PYTHON_API,
            { text },
            { timeout: 15000 }
          );

          const { category, priority, confidence } = response.data;

          // Update database
          await connection.query(
            'UPDATE feedbacks SET predicted_category = ?, predicted_priority = ?, confidence_score = ? WHERE id = ?',
            [category, priority, confidence, id]
          );

          updated++;

          // Print progress
          if ((idx + 1) % 5 === 0 || idx === feedbacks.length - 1) {
            console.log(
              `  [${idx + 1}/${total}] ✓ ${title.substring(0, 35)}...`
            );
            console.log(`           Category: ${category}`);
            console.log(`           Priority: ${priority}`);
            console.log(`           Confidence: ${(confidence * 100).toFixed(1)}%\n`);
          }
        } catch (err) {
          if (err.code === 'ECONNREFUSED') {
            throw new Error('Python API not running on port 5001');
          }
          throw err;
        }
      } catch (err) {
        errors++;
        console.log(
          `  [ERROR] Feedback ${feedbacks[idx].id}: ${err.message}`
        );
      }
    }

    // Get updated category distribution
    const [categoryCount] = await connection.query(
      'SELECT predicted_category, COUNT(*) as count FROM feedbacks WHERE predicted_category IS NOT NULL GROUP BY predicted_category ORDER BY count DESC'
    );

    // Summary
    console.log('\n' + '='.repeat(70));
    console.log('[SUMMARY]');
    console.log(`  ✓ Successfully updated: ${updated}/${total}`);
    console.log(`  ✗ Errors: ${errors}`);
    console.log('\n[UPDATED CATEGORY DISTRIBUTION]');
    for (const row of categoryCount) {
      const pct = ((row.count / total) * 100).toFixed(1);
      console.log(`  ${row.predicted_category}: ${row.count} (${pct}%)`);
    }
    console.log('='.repeat(70) + '\n');

    await connection.end();
    process.exit(0);
  } catch (error) {
    console.error('\n[FATAL ERROR]', error.message);
    if (connection) await connection.end();
    process.exit(1);
  }
}

// Start
rePredictAll();

