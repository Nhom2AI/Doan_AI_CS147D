const mysql = require('mysql2/promise');
const crypto = require('crypto');

const hashPassword = (password) => {
  return crypto.createHash('sha256').update(password).digest('hex');
};

const correctHash = hashPassword('password123');

(async () => {
  const pool = mysql.createPool({
    host: 'localhost',
    user: 'root',
    password: '091105',
    database: 'school_feedback_nlp',
  });

  try {
    // Delete old incorrect users
    await pool.query('DELETE FROM users WHERE email LIKE "%@school.local"');
    console.log('✓ Deleted old users');
    
    // Insert students with correct hash
    const studentData = [
      { email: 'student1@school.local', name: 'Nguyễn Văn A', role: 'student', student_id: 'SV001', class: '10A' },
      { email: 'student2@school.local', name: 'Trần Thị B', role: 'student', student_id: 'SV002', class: '10B' },
      { email: 'student3@school.local', name: 'Lê Văn C', role: 'student', student_id: 'SV003', class: '11A' },
      { email: 'student4@school.local', name: 'Phạm Thị D', role: 'student', student_id: 'SV004', class: '10A' },
      { email: 'student5@school.local', name: 'Hoàng Văn E', role: 'student', student_id: 'SV005', class: '12A' },
    ];

    for (const student of studentData) {
      await pool.query(
        'INSERT INTO users (email, password, full_name, role, student_id, class, is_active) VALUES (?, ?, ?, ?, ?, ?, 1)',
        [student.email, correctHash, student.name, student.role, student.student_id, student.class]
      );
    }
    console.log('✓ Inserted students with correct hash');

    // Insert managers
    const managerData = [
      { email: 'admin@school.local', name: 'Quản Trị Viên', role: 'manager' },
      { email: 'manager1@school.local', name: 'Trần Văn Manager', role: 'manager' },
      { email: 'manager2@school.local', name: 'Lê Thị Manager', role: 'manager' },
    ];

    for (const manager of managerData) {
      await pool.query(
        'INSERT INTO users (email, password, full_name, role, is_active) VALUES (?, ?, ?, ?, 1)',
        [manager.email, correctHash, manager.name, manager.role]
      );
    }
    console.log('✓ Inserted managers with correct hash');

    console.log('\n✓ Database users fixed!');
    console.log(`  Password hash used: ${correctHash}`);
    console.log('  Test credentials:');
    console.log('    - student1@school.local / password123');
    console.log('    - admin@school.local / password123');

    pool.end();
  } catch (e) {
    console.error('✗ Error:', e.message);
    pool.end();
  }
})();
