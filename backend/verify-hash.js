const mysql = require('mysql2/promise');
const crypto = require('crypto');

const hashPassword = (password) => {
  return crypto.createHash('sha256').update(password).digest('hex');
};

(async () => {
  const pool = mysql.createPool({
    host: 'localhost',
    user: 'root',
    password: '091105',
    database: 'school_feedback_nlp',
  });

  try {
    const [rows] = await pool.query('SELECT email, password FROM users WHERE email = ?', ['student1@school.local']);
    if (rows.length > 0) {
      const storedHash = rows[0].password;
      const generatedHash = hashPassword('password123');
      
      console.log('Student1 found:');
      console.log('  Stored hash in DB:  ', storedHash);
      console.log('  Generated hash:     ', generatedHash);
      console.log('  Match: ', storedHash === generatedHash);
      console.log('  Length of stored:', storedHash.length);
      console.log('  Length of generated:', generatedHash.length);
    } else {
      console.log('Student1 not found!');
    }
  } catch (e) {
    console.error('Error:', e.message);
  } finally {
    pool.end();
  }
})();
