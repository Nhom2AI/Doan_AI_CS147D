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
    ("Sân chơi rất bẩn, có các mảnh nhựa sắc nhọn", "Cơ sở vật chất", "high"),
    ("Quạt trần lớp học không quay, phòng rất nóng", "Cơ sở vật chất", "medium"),
    ("Máy chiếu phòng học bị hỏng liên tục", "Cơ sở vật chất", "medium"),
    ("Bảng viết đã cũ, chữ viết lên khó nhìn", "Cơ sở vật chất", "low"),
    ("Bàn học bị lung lay gây khó chịu khi viết bài", "Cơ sở vật chất", "low"),
    ("Nhà vệ sinh thiếu giấy vệ sinh thường xuyên", "Cơ sở vật chất", "medium"),
    ("Cửa lớp học bị kẹt khó đóng mở", "Cơ sở vật chất", "medium"),
    ("Sân bóng bị bong tróc mặt sân", "Cơ sở vật chất", "medium"),
    ("Máy lạnh phòng học kêu to và làm ảnh hưởng tiết học", "Cơ sở vật chất", "medium"),
    ("Rèm cửa lớp học bị rách khiến nắng chiếu trực tiếp vào lớp", "Cơ sở vật chất", "low"),
    ("Bồn rửa tay khu vệ sinh bị tắc nước", "Cơ sở vật chất", "medium"),
    ("Ổ cắm điện trong phòng máy tính bị hỏng", "Cơ sở vật chất", "high"),
    ("Phòng thí nghiệm thiếu nhiều dụng cụ thực hành", "Cơ sở vật chất", "medium"),
    ("Ghế ngồi hội trường bị gãy ở nhiều vị trí", "Cơ sở vật chất", "medium"),
    ("Loa lớp học bị rè, nghe không rõ", "Cơ sở vật chất", "low"),
    ("Trần lớp học có dấu hiệu bong sơn xuống bàn học", "Cơ sở vật chất", "high"),
    ("Bảng thông báo của trường thiết kế khó nhìn", "Hành chính", "low"),
    ("Thư viện đóng cửa sớm hơn lịch thông báo", "Hành chính", "low"),
    ("Ghế ngồi ở sân trường hơi cũ", "Cơ sở vật chất", "low"),
    ("Loa phát thanh buổi sáng âm lượng hơi nhỏ", "Cơ sở vật chất", "low"),
    ("Một số tài liệu thư viện đã cũ", "Giáo dục", "low"),
    ("Nhân viên thư viện phản hồi chậm", "Nhân viên", "low"),
    ("Danh sách lớp công bố hơi muộn", "Hành chính", "low"),
    ("Trang web trường giao diện khó sử dụng", "Hành chính", "low"),
    ("Sân trường thiếu ghế ngồi nghỉ", "Cơ sở vật chất", "low"),
    ("Loa phát thanh âm lượng nhỏ", "Cơ sở vật chất", "low"),
    ("Một số sách thư viện đã cũ", "Giáo dục", "low"),
    ("Thông báo trên bảng tin khó đọc", "Hành chính", "low"),
    ("Website trường giao diện chưa thân thiện", "Hành chính", "low"),
    ("Phòng học trang trí đơn điệu", "Cơ sở vật chất", "low"),
    ("Máy chiếu khởi động hơi chậm", "Cơ sở vật chất", "low"),
    ("Danh sách lớp đăng tải chậm vài giờ", "Hành chính", "low"),

    # EDUCATION (Giáo dục)
    ("Giáo viên toán dạy không rõ, các công thức không hiểu", "Giáo dục", "medium"),
    ("Bài tập quá nhiều mỗi ngày, không có thời gian ôn tập", "Giáo dục", "high"),
    ("Chương trình học không lôi cuốn, học sinh ngủ gật", "Giáo dục", "medium"),
    ("Cô giáo Tiếng Anh phát âm không rõ, các em không hiểu", "Giáo dục", "medium"),
    ("Phương pháp dạy học lạc hậu, không phù hợp với thế hệ trẻ", "Giáo dục", "medium"),
    ("Kiểm tra quá khó so với bài dạy", "Giáo dục", "medium"),
    ("Không có đủ tài liệu học tập trong thư viện", "Giáo dục", "low"),
    ("Giáo viên giảng quá nhanh nên học sinh không theo kịp", "Giáo dục", "medium"),
    ("Nội dung bài học quá nặng trong một tiết", "Giáo dục", "medium"),
    ("Thiếu tiết thực hành cho môn Tin học", "Giáo dục", "low"),
    ("Giáo viên không giải đáp thắc mắc đầy đủ", "Giáo dục", "medium"),
    ("Đề kiểm tra không bám sát nội dung đã học", "Giáo dục", "high"),
    ("Lịch kiểm tra dày đặc khiến học sinh quá tải", "Giáo dục", "high"),
    ("Giáo viên chỉ đọc slide mà không giải thích thêm", "Giáo dục", "medium"),
    ("Không có thời gian chữa bài sau kiểm tra", "Giáo dục", "medium"),
    ("Tiết học quá thiên về lý thuyết, thiếu ví dụ thực tế", "Giáo dục", "medium"),
    ("Nội dung học trùng lặp giữa nhiều môn", "Giáo dục", "low"),
    ("Lịch học thêm bắt buộc gây áp lực cho học sinh", "Giáo dục", "high"),
    ("Bài giảng thiếu hình ảnh minh họa nên khó hiểu", "Giáo dục", "medium"),
    ("Không có tài liệu ôn tập trước kỳ thi", "Giáo dục", "medium"),

    # STAFF (Nhân viên)
    ("Cô giáo Hóa thường chỉ trích, nói lời chua xót về học sinh", "Nhân viên", "high"),
    ("Thầy dạy Văn không chuyên môn, sai kiến thức lịch sử", "Nhân viên", "high"),
    ("Giáo viên thể dục quá nghiêm khắc, gây tâm lý xấu", "Nhân viên", "medium"),
    ("Cô thủ thư thái độ rất tệ với học sinh", "Nhân viên", "medium"),
    ("Nhân viên canteen bán đồ ăn hôi thối", "Nhân viên", "high"),
    ("Giáo viên thường vắng mặt không lý do", "Nhân viên", "medium"),
    ("Bảo vệ trường nói chuyện thiếu tôn trọng học sinh", "Nhân viên", "medium"),
    ("Giám thị xử lý học sinh thiếu công bằng", "Nhân viên", "high"),
    ("Nhân viên y tế trường không hỗ trợ nhiệt tình", "Nhân viên", "medium"),
    ("Căng tin phục vụ chậm và thái độ khó chịu", "Nhân viên", "medium"),
    ("Nhân viên văn phòng trả lời thắc mắc rất qua loa", "Nhân viên", "medium"),
    ("Giám thị quát mắng học sinh trước đám đông", "Nhân viên", "high"),
    ("Nhân viên thư viện không hỗ trợ tìm sách", "Nhân viên", "low"),
    ("Cô lao công dọn vệ sinh trong giờ học gây ồn", "Nhân viên", "low"),
    ("Nhân viên y tế không có mặt khi học sinh cần hỗ trợ", "Nhân viên", "high"),
    ("Giáo viên chủ nhiệm phản hồi phụ huynh quá chậm", "Nhân viên", "medium"),

    # SAFETY (An toàn)
    ("Nhà vệ sinh bẩn, có chuột chạy loanh quanh rất nguy hiểm", "An toàn", "critical"),
    ("Bậc thang giữa tầng rất trơn, dễ ngã", "An toàn", "high"),
    ("Tủ locker không an toàn, có thể rơi trúng học sinh", "An toàn", "high"),
    ("Dây điện lộ ra nguy hiểm", "An toàn", "critical"),
    ("Điều hòa tường rơi vào một học sinh, rất nguy hiểm", "An toàn", "critical"),
    ("Cửa phòng học không khóa được, dễ bị trộm", "An toàn", "high"),
    ("Không có bộ sơ cứu trong trường", "An toàn", "high"),
    ("Ổ điện trong lớp bị chập chờn phát tia lửa", "An toàn", "critical"),
    ("Lan can tầng cao thấp, học sinh dễ trèo qua", "An toàn", "high"),
    ("Kính cửa sổ bị nứt có thể vỡ bất cứ lúc nào", "An toàn", "high"),
    ("Sàn hành lang đọng nước rất trơn", "An toàn", "high"),
    ("Bình chữa cháy trong hành lang đã hết hạn", "An toàn", "critical"),
    ("Cửa thoát hiểm bị khóa không mở được", "An toàn", "critical"),
    ("Trần nhà khu cầu thang có mảng bê tông sắp rơi", "An toàn", "critical"),
    ("Khu vực sân sau trường thiếu đèn vào buổi tối", "An toàn", "high"),
    ("Có chó lạ thường xuyên vào sân trường", "An toàn", "high"),
    ("Bồn cây có nhiều côn trùng độc gần lớp học", "An toàn", "high"),
    ("Khu vực để xe quá chật dễ va chạm", "An toàn", "medium"),

    # SCHOOL VIOLENCE (Bạo lực học đường)
    ("Em bị bạn ức hiếp hàng ngày, chế nhạo về ngoại hình", "Bạo lực học đường", "critical"),
    ("Xảy ra đánh nhau giữa học sinh lớp 11 rất kịch liệt", "Bạo lực học đường", "critical"),
    ("Nhóm bạn quấy rối em, rất sợ đi học", "Bạo lực học đường", "critical"),
    ("Bạn tôi bị ép hút thuốc trong nhà vệ sinh", "Bạo lực học đường", "critical"),
    ("Một học sinh bị lấy tiền và đe dọa nếu tố cáo", "Bạo lực học đường", "high"),
    ("Có nhóm học sinh thường xuyên bắt nạt bạn yếu hơn", "Bạo lực học đường", "critical"),
    ("Em bị cô lập và tẩy chay trong lớp", "Bạo lực học đường", "high"),
    ("Bạn học đăng ảnh chế giễu em lên mạng", "Bạo lực học đường", "high"),
    ("Học sinh lớp trên chặn đường đe dọa", "Bạo lực học đường", "critical"),
    ("Bạn cùng lớp liên tục đe dọa đánh em sau giờ học", "Bạo lực học đường", "critical"),
    ("Có học sinh mang hung khí đến trường", "Bạo lực học đường", "critical"),
    ("Em bị lập nhóm chat để nói xấu và xúc phạm", "Bạo lực học đường", "high"),
    ("Một nhóm học sinh ép bạn khác mua đồ cho mình", "Bạo lực học đường", "high"),
    ("Bạn bị đánh trong nhà vệ sinh nhưng không ai can thiệp", "Bạo lực học đường", "critical"),
    ("Học sinh lớp trên thường xuyên chặn tiền tiêu vặt", "Bạo lực học đường", "critical"),
    ("Có học sinh mang vật sắc nhọn vào trường", "Bạo lực học đường", "critical"),
    ("Hệ thống điện phòng học phát tia lửa", "An toàn", "critical"),
    ("Bình chữa cháy không hoạt động", "An toàn", "critical"),
    ("Học sinh bị đánh chảy máu trong lớp", "Bạo lực học đường", "critical"),
    ("Có người lạ xâm nhập khuôn viên trường", "An toàn", "critical"),
    ("Trần nhà lớp học rơi xuống khi đang học", "An toàn", "critical"),
    ("Bạn bị đe dọa tống tiền mỗi ngày", "Bạo lực học đường", "critical"),
    ("Phát hiện chất nghi là ma túy trong nhà vệ sinh", "Bạo lực học đường", "critical"),
    ("Một học sinh bị đe dọa tung ảnh riêng tư nếu không nghe theo", "Bạo lực học đường", "critical"),
    ("Có nhóm học sinh khóa cửa nhốt bạn trong nhà vệ sinh", "Bạo lực học đường", "critical"),
    ("Phòng thí nghiệm bị rò rỉ hóa chất gây khó thở", "An toàn", "critical"),
    ("Chuông báo cháy của trường không hoạt động khi kiểm tra", "An toàn", "critical"),
    ("Lan can tầng ba bị lung lay nghiêm trọng", "An toàn", "critical"),
    ("Học sinh bị ép quay video nhục mạ bạn khác trong lớp", "Bạo lực học đường", "critical"),
    # ADMINISTRATION (Hành chính)
    ("Quy tắc nhà trường thay đổi nhưng không thông báo", "Hành chính", "medium"),
    ("Hóa đơn học phí không rõ, chi phí nào?", "Hành chính", "low"),
    ("Cấp bằng tốt nghiệp quá chậm, ảnh hưởng dự tuyển ĐH", "Hành chính", "medium"),
    ("Hồ sơ xin học bổ túc quá phức tạp", "Hành chính", "low"),
    ("Thủ tục xin giấy xác nhận học sinh quá lâu", "Hành chính", "medium"),
    ("Phòng đào tạo xử lý hồ sơ chậm", "Hành chính", "medium"),
    ("Thông báo lịch học thay đổi quá sát giờ", "Hành chính", "medium"),
    ("Website trường thường xuyên lỗi khi đăng ký môn học", "Hành chính", "high"),
    ("Danh sách lớp công bố quá trễ", "Hành chính", "low"),
    ("Thông tin lịch thi thay đổi liên tục", "Hành chính", "medium"),
    ("Quy trình xin nghỉ học quá nhiều bước", "Hành chính", "low"),
    ("Không nhận được email thông báo từ nhà trường", "Hành chính", "medium"),
    ("Sai thông tin cá nhân trên học bạ", "Hành chính", "high"),
    ("Hệ thống điểm online cập nhật chậm", "Hành chính", "medium"),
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
    from collections import Counter

    priority_counts = Counter([priority for _, _, priority in TRAINING_DATA])
    print("Priority Distribution:", priority_counts)
    print(f"Total training samples: {len(data['texts'])}")
    print(f"Categories: {data['category_names']}")
    print(f"Priorities: {data['priority_names']}")
    print(f"\nFirst sample:")
    print(f"  Text: {data['texts'][0]}")
    print(f"  Category ID: {data['categories'][0]} ({data['category_names'][data['categories'][0]]})")
    print(f"  Priority ID: {data['priorities'][0]} ({data['priority_names'][data['priorities'][0]]})")
