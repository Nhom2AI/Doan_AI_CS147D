-- ============================================================
-- SEED DATA: school_feedback_nlp
-- Dữ liệu mẫu cho phát triển và testing
-- ============================================================

USE school_feedback_nlp;

-- ============================================================
-- 1. Tạo danh mục phản ánh
-- ============================================================
INSERT INTO categories (name, description, color) VALUES
('Cơ sở vật chất', 'Về tình trạng phòng học, bàn ghế, đèn,...', '#FF6B6B'),
('Giáo dục', 'Về phương pháp dạy, chất lượng giáo dục', '#4ECDC4'),
('Nhân viên', 'Về thái độ, chuyên môn của giáo viên, nhân viên', '#45B7D1'),
('An toàn', 'Về vệ sinh, an toàn trường học', '#FFA07A'),
('Hành chính', 'Về quy trình, thủ tục hành chính', '#98D8C8'),
('Bạo lực học đường', 'Bạo lực, quấy rối học đường', '#FF6B9D'),
('Khác', 'Các phản ánh khác không thuộc danh mục trên', '#B4B4B4');

-- ============================================================
-- 2. Tạo tài khoản Student (Học sinh)
-- ============================================================
-- Mật khẩu tất cả là: password123
-- Hash: sha256('password123') = ef92b778bafe771e89245d171bafed6f07d4ab6824193f85aab9f1d6b53efb99
INSERT INTO users (email, password, full_name, role, student_id, class, is_active) VALUES
('student1@school.local', 'ef92b778bafe771e89245d171bafed6f07d4ab6824193f85aab9f1d6b53efb99', 'Nguyễn Văn A', 'student', 'SV001', '10A', 1),
('student2@school.local', 'ef92b778bafe771e89245d171bafed6f07d4ab6824193f85aab9f1d6b53efb99', 'Trần Thị B', 'student', 'SV002', '10B', 1),
('student3@school.local', 'ef92b778bafe771e89245d171bafed6f07d4ab6824193f85aab9f1d6b53efb99', 'Lê Văn C', 'student', 'SV003', '11A', 1),
('student4@school.local', 'ef92b778bafe771e89245d171bafed6f07d4ab6824193f85aab9f1d6b53efb99', 'Phạm Thị D', 'student', 'SV004', '10A', 1),
('student5@school.local', 'ef92b778bafe771e89245d171bafed6f07d4ab6824193f85aab9f1d6b53efb99', 'Hoàng Văn E', 'student', 'SV005', '12A', 1);

-- ============================================================
-- 3. Tạo tài khoản Manager (Quản lý)
-- ============================================================
INSERT INTO users (email, password, full_name, role, is_active) VALUES
('admin@school.local', 'ef92b778bafe771e89245d171bafed6f07d4ab6824193f85aab9f1d6b53efb99', 'Quản Trị Viên', 'manager', 1),
('manager1@school.local', 'ef92b778bafe771e89245d171bafed6f07d4ab6824193f85aab9f1d6b53efb99', 'Trần Văn Manager', 'manager', 1),
('manager2@school.local', 'ef92b778bafe771e89245d171bafed6f07d4ab6824193f85aab9f1d6b53efb99', 'Lê Thị Manager', 'manager', 1);

-- ============================================================
-- 4. Tạo phản ánh demo (cho training AI)
-- ============================================================
INSERT INTO feedbacks (
    student_id, title, content, 
    predicted_category, predicted_priority, confidence_score, 
    status, created_at
) 
VALUES

-- CƠ SỞ VẬT CHẤT - LOW/MEDIUM
(1, 'Bàn ghế lớp 10A cũ kỹ', 'Xin nhà trường thay bàn ghế lớp 10A. Các bàn bị gập, ghế bị nát. Học sinh rất khó chịu khi ngồi.', 'Cơ sở vật chất', 'low', 0.87, 'pending', DATE_SUB(NOW(), INTERVAL 5 DAY)),
(2, 'Đèn sáng ở phòng học không đủ', 'Phòng học của lớp 10B rất tối, đèn bị hỏng. Khó nhìn bảng đen. Cần sửa chữa gấp.', 'Cơ sở vật chất', 'medium', 0.91, 'pending', DATE_SUB(NOW(), INTERVAL 4 DAY)),
(3, 'Hệ thống điều hòa bị hỏng', 'Phòng học quá nóng, điều hòa không hoạt động. Rất khó chịu trong mùa hè.', 'Cơ sở vật chất', 'medium', 0.85, 'in_progress', DATE_SUB(NOW(), INTERVAL 3 DAY)),

-- GIÁO DỤC - MEDIUM/HIGH
(4, 'Giáo viên toán chưa giảng kỹ bài học', 'Giáo viên đôi khi bỏ qua những công thức quan trọng. Học sinh không hiểu rõ nội dung.', 'Giáo dục', 'medium', 0.82, 'pending', DATE_SUB(NOW(), INTERVAL 2 DAY)),
(1, 'Bài tập quá nhiều, không có thời gian ôn', 'Mỗi ngày học sinh phải làm quá nhiều bài tập. Không đủ thời gian để ôn tập cho kỳ thi.', 'Giáo dục', 'high', 0.89, 'in_progress', DATE_SUB(NOW(), INTERVAL 2 DAY)),

-- NHÂN VIÊN - MEDIUM/HIGH
(3, 'Thái độ của cô giáo Hóa rất tệ', 'Cô giáo Hóa thường chỉ trích học sinh, nói những lời chua xót. Chúng tôi thấy rất buồn.', 'Nhân viên', 'high', 0.88, 'pending', DATE_SUB(NOW(), INTERVAL 2 DAY)),
(2, 'Giáo viên Tiếng Anh không chuyên môn', 'Các em không thể nghe rõ phát âm của cô. Chương trình học không rõ ràng.', 'Nhân viên', 'medium', 0.80, 'pending', DATE_SUB(NOW(), INTERVAL 1 DAY)),

-- AN TOÀN - HIGH/CRITICAL
(5, 'Nhà vệ sinh bẩn, có chuột', 'Nhà vệ sinh các lớp rất bẩn, có nhiều chuột chạy loanh quanh. Rất nguy hiểm cho sức khỏe học sinh!', 'An toàn', 'critical', 0.93, 'pending', NOW()),
(4, 'Bậc thang không an toàn', 'Bậc thang giữa các tầng rất trơn, thiếu cầu chì. Học sinh có thể ngã khi đi lên xuống.', 'An toàn', 'high', 0.92, 'pending', NOW()),

-- HÀNH CHÍNH
(1, 'Quy trình chiếu lệnh không rõ ràng', 'Nhà trường thay đổi quy tắc nhưng không thông báo trước. Học sinh bị mắng vì không biết.', 'Hành chính', 'medium', 0.75, 'pending', DATE_SUB(NOW(), INTERVAL 6 HOUR)),

-- BẠNG LỰC HỌC ĐƯỜNG - CRITICAL
(3, 'Em bị bạn ức hiếp hàng ngày', 'Em bị một số bạn tấn công, chế nhạo hàng ngày. Rất sợ đi học. Xin nhà trường can thiệp!', 'Bạo lực học đường', 'critical', 0.91, 'pending', DATE_SUB(NOW(), INTERVAL 1 DAY)),
(2, 'Xảy ra đánh nhau giữa học sinh', 'Hôm qua lớp 11C xảy ra đánh nhau kịch liệt trước cổng. Rất lo lắng về an toàn.', 'Bạo lực học đường', 'critical', 0.94, 'in_progress', DATE_SUB(NOW(), INTERVAL 12 HOUR));

-- ============================================================
-- 5. Cập nhật feedback đã resolve
-- ============================================================
UPDATE feedbacks 
SET status = 'resolved', 
    resolved_by = 7,  -- admin
    resolved_at = DATE_SUB(NOW(), INTERVAL 1 DAY),
    resolution_notes = 'Đã cố gắng sửa chữa, tuy nhiên cần ngân sách cho việc thay mới.'
WHERE id = 3;

UPDATE feedbacks 
SET status = 'resolved', 
    resolved_by = 7,
    resolved_at = NOW(),
    resolution_notes = 'Đã tổ chức cuộc họp với giáo viên, nhắc nhở về thái độ chuyên nghiệp.'
WHERE id = 8;

-- ============================================================
-- END OF SEED DATA
-- ============================================================
