const mysql = require('mysql2/promise');

(async () => {
  const pool = mysql.createPool({
    host: 'localhost',
    user: 'root',
    password: '091105',
    database: 'school_feedback_nlp',
  });

  try {
    const [rows] = await pool.query('SELECT id, email, full_name, role, password FROM users LIMIT 10');
    console.log('Users in database:');
    rows.forEach(r => {
      console.log(`  - ${r.email} (${r.role})`);
      console.log(`    Password hash: ${r.password.substring(0, 20)}...`);
    });
  } catch (e) {
    console.error('Error:', e.message);
  } finally {
    pool.end();
  }
})();
