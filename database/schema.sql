-- ============================================================
-- DATABASE SCHEMA: school_feedback_nlp
-- Hệ thống phân loại và ưu tiên xử lý phản ánh học sinh
-- ============================================================

-- Tạo database
CREATE DATABASE IF NOT EXISTS school_feedback_nlp CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE school_feedback_nlp;

-- ============================================================
-- 1. USERS TABLE - Bảng người dùng (Student + Manager)
-- ============================================================
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    email VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    full_name VARCHAR(255) NOT NULL,
    role ENUM('student', 'manager') NOT NULL DEFAULT 'student',
    student_id VARCHAR(50),
    class VARCHAR(50),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_email (email),
    INDEX idx_role (role),
    INDEX idx_student_id (student_id)
);

-- ============================================================
-- 2. FEEDBACKS TABLE - Bảng phản ánh học sinh
-- ============================================================
CREATE TABLE feedbacks (
    id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    title VARCHAR(255) NOT NULL,
    content LONGTEXT NOT NULL,
    initial_category VARCHAR(100),
    -- Dự đoán của AI/NLP
    predicted_category VARCHAR(100),
    predicted_priority ENUM('low', 'medium', 'high', 'critical') DEFAULT 'low',
    confidence_score FLOAT DEFAULT 0.0,
    -- Trạng thái xử lý
    status ENUM('pending', 'in_progress', 'resolved', 'closed') DEFAULT 'pending',
    resolution_notes LONGTEXT,
    resolved_by INT,
    resolved_at TIMESTAMP NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (student_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (resolved_by) REFERENCES users(id) ON DELETE SET NULL,
    INDEX idx_student_id (student_id),
    INDEX idx_status (status),
    INDEX idx_predicted_priority (predicted_priority),
    INDEX idx_created_at (created_at)
);

-- ============================================================
-- 3. CATEGORIES TABLE - Bảng danh mục phản ánh (để tham khảo)
-- ============================================================
CREATE TABLE categories (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL UNIQUE,
    description VARCHAR(255),
    color VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================================
-- 4. ACTIVITY LOGS TABLE - Bảng ghi nhật ký hoạt động
-- ============================================================
CREATE TABLE activity_logs (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT,
    action VARCHAR(255) NOT NULL,
    feedback_id INT,
    old_value TEXT,
    new_value TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL,
    FOREIGN KEY (feedback_id) REFERENCES feedbacks(id) ON DELETE CASCADE,
    INDEX idx_user_id (user_id),
    INDEX idx_feedback_id (feedback_id),
    INDEX idx_created_at (created_at)
);

-- ============================================================
-- 5. STATISTICS - Materialized view data (cache thống kê)
-- ============================================================
CREATE TABLE statistics_cache (
    id INT PRIMARY KEY AUTO_INCREMENT,
    metric_type VARCHAR(100) NOT NULL,
    data JSON,
    cached_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- ============================================================
-- Commit
-- ============================================================
COMMIT;
