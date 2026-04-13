"""
Training Dataset for Vietnamese School Feedback Classification
"""

# Category mapping
CATEGORIES = {
    'Cơ sở vật chất': 0,       # Facility
    'Giáo dục': 1,             # Education
    'Nhân viên': 2,            # Staff
    'An toàn': 3,              # Safety
    'Hành chính': 4,           # Administration
    'Bạo lực học đường': 5,   # School Violence
    'Khác': 6,                 # Others
}

# Priority mapping
PRIORITY_MAPPING = {
    'low': 0,
    'medium': 1,
    'high': 2,
    'critical': 3,
}

# Training data (Dữ liệu mẫu để training)
TRAINING_DATA = [
    # FACILITY (Cơ sở vật chất)
    ("Bàn ghế lớp 10A rất cũ kỹ, bị hỏng. Thay mới để học sinh thoải mái", "Cơ sở vật chất", "low"),
    ("Đèn sáng phòng học không đủ, rất tối. Khó nhìn bảng đen", "Cơ sở vật chất", "medium"),
    ("Hệ thống điều hòa không hoạt động, phòng quá nóng", "Cơ sở vật chất", "medium"),
    ("Chỗ nước trong nhà vệ sinh bị hỏng, nước không chảy", "Cơ sở vật chất", "high"),
    ("Cửa sổ phòng học bị vỡ, rất mưa nước lọt vào", "Cơ sở vật chất", "high"),
    ("Mái trường bị rò nước, ảnh hưởng đến sức khỏe học sinh", "Cơ sở vật chất", "high"),
    ("Sân chơi rất bẩn, có các mảnh lego nhọn",  "Cơ sở vật chất", "high"),

    # EDUCATION (Giáo dục)
    ("Giáo viên toán dạy không rõ, các công thức không hiểu", "Giáo dục", "medium"),
    ("Bài tập quá nhiều mỗi ngày, không có thời gian ôn tập", "Giáo dục", "high"),
    ("Chương trình học không lôi cuốn, học sinh ngủ gật", "Giáo dục", "medium"),
    ("Cô giáo Tiếng Anh phát âm không rõ, các em không hiểu", "Giáo dục", "medium"),
    ("Phương pháp dạy học lạc hậu, không phù hợp với thế hệ trẻ", "Giáo dục", "medium"),
    ("Kiểm tra quá khó so với bài dạy", "Giáo dục", "medium"),
    ("Không có đủ tài liệu học tập trong thư viện", "Giáo dục", "low"),

    # STAFF (Nhân viên)
    ("Cô giáo Hóa thường chỉ trích, nói lời chua xót về học sinh", "Nhân viên", "high"),
    ("Thầy dạy Văn không chuyên môn, sai kiến thức lịch sử", "Nhân viên", "high"),
    ("Giáo viên thể dục quá nghiêm khắc, gây tâm lý xấu", "Nhân viên", "medium"),
    ("Cô thủ thư thái độ rất tệ với học sinh", "Nhân viên", "medium"),
    ("Nhân viên canteen bán đồ ăn hôi thối", "Nhân viên", "high"),
    ("Giáo viên thường vắng mặt không lý do", "Nhân viên", "medium"),

    # SAFETY (An toàn)
    ("Nhà vệ sinh bẩn, có chuột chạy loanh quanh rất nguy hiểm", "An toàn", "critical"),
    ("Bậc thang giữa tầng rất trơn, thiếu cầu chì. Dễ ngã", "An toàn", "high"),
    ("Tủ locker không an toàn, có thể rơi trúng học sinh", "An toàn", "high"),
    ("Dây điện lộ ra nguy hiểm", "An toàn", "critical"),
    ("Điều hòa tường rơi vào được một học sinh, nguy hiểm", "An toàn", "critical"),
    ("Cửa phòng học không khóa được, dễ bị trộm", "An toàn", "high"),
    ("Không có bộ sơ cứu trong trường", "An toàn", "high"),

    # SCHOOL VIOLENCE (Bạo lực học đường)
    ("Em bị bạn ức hiếp hàng ngày, chế nhạo về ngoại hình", "Bạo lực học đường", "critical"),
    ("Xảy ra đánh nhau giữa học sinh lớp 11 rất kịch liệt", "Bạo lực học đường", "critical"),
    ("Nhóm bạn quấy rối tình dục em, rất sợ đi học", "Bạo lực học đường", "critical"),
    ("Bạn tôi bị ép hút thuốc trong nhà vệ sinh", "Bạo lực học đường", "critical"),
    ("Lee bị mạo danh lấy tiền từ bạn khác", "Bạo lực học đường", "high"),

    # ADMINISTRATION (Hành chính)
    ("Quy tắc nhà trường thay đổi nhưng không thông báo", "Hành chính", "medium"),
    ("Hóa đơn học phí không rõ, chi phí nào?", "Hành chính", "low"),
    ("Cấp bằng tốt nghiệp quá chậm, ảnh hưởng dự tuyển ĐH", "Hành chính", "medium"),
    ("Hồ sơ xin học bổ túc quá phức tạp", "Hành chính", "low"),
]

def get_training_data():
    """
    Trả về training data dưới dạng:
    {
        'texts': [list of text],
        'categories': [list of category labels],
        'priorities': [list of priority labels]
    }
    """
    texts = []
    categories = []
    priorities = []
    
    for text, category, priority in TRAINING_DATA:
        texts.append(text)
        categories.append(CATEGORIES[category])
        priorities.append(PRIORITY_MAPPING[priority])
    
    return {
        'texts': texts,
        'categories': categories,
        'priorities': priorities,
        'category_names': list(CATEGORIES.keys()),
        'priority_names': list(PRIORITY_MAPPING.keys()),
    }


if __name__ == '__main__':
    data = get_training_data()
    print(f"Total training samples: {len(data['texts'])}")
    print(f"Categories: {data['category_names']}")
    print(f"Priorities: {data['priority_names']}")
    print(f"\nFirst sample:")
    print(f"  Text: {data['texts'][0]}")
    print(f"  Category ID: {data['categories'][0]} ({data['category_names'][data['categories'][0]]})")
    print(f"  Priority ID: {data['priorities'][0]} ({data['priority_names'][data['priorities'][0]]})")
