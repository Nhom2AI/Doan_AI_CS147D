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
    
    # ===== THÊM DATA - 165 SAMPLES MỚI (lên 300 total) =====
    
    # FACILITY (Cơ sở vật chất) - thêm ~35 samples
    ("Cội điện trong phòng máy tính bị nhếp lửa liên tục", "Cơ sở vật chất", "high"),
    ("Phòng học lớp 11B quá ẩm, có mùi mốc", "Cơ sở vật chất", "medium"),
    ("Máy lạnh phòng học không làm lạnh được", "Cơ sở vật chất", "medium"),
    ("Bàn thí nghiệm tại phòng Lý bị gỉ sét", "Cơ sở vật chất", "medium"),
    ("Sàn phòng thí nghiệm trơn, dễ ngã", "Cơ sở vật chất", "high"),
    ("Kính cửa sổ phòng học bị nứt từ lâu", "Cơ sở vật chất", "high"),
    ("Dụng cụ họp ở thư viện thiếu nhiều", "Cơ sở vật chất", "low"),
    ("Hệ thống thoát nước ở sân trường bị tắc", "Cơ sở vật chất", "medium"),
    ("Nước sạch ở nhà vệ sinh không đủ", "Cơ sở vật chất", "high"),
    ("Bảng viết phòng học ở gần sổ quá sáng, khó nhìn", "Cơ sở vật chất", "low"),
    ("Ghế tại phòng máy tính cũ, bị gãy nhiều", "Cơ sở vật chất", "medium"),
    ("Căng không được sáng phòng học, lờ mờ", "Cơ sở vật chất", "medium"),
    ("Cửa phòng học bị va, không đóng chặt được", "Cơ sở vật chất", "medium"),
    ("Quạt trần phòng tập thể dục không quay", "Cơ sở vật chất", "low"),
    ("Bồn rửa tay ở sân không có xà phòng", "Cơ sở vật chất", "low"),
    ("Thảm tập thể dục bị rách, không an toàn", "Cơ sở vật chất", "high"),
    ("Tủ sách thư viện bị lung lay, dễ đổ", "Cơ sở vật chất", "high"),
    ("Màn chiếu phòng học cũ, hình ảnh mờ", "Cơ sở vật chất", "low"),
    ("Ghế ở phòng chủ nhiệm hôi, có côn trùng", "Cơ sở vật chất", "high"),
    ("Lò nướng ở bếp trường hỏng không sử dụng được", "Cơ sở vật chất", "medium"),
    ("Ba lô của học sinh bị thất lạc ở sân trường", "Cơ sở vật chất", "medium"),
    ("Nước chảy từ vòi ở phòng học yếu lắm", "Cơ sở vật chất", "low"),
    ("Trần phòng hội họp có vết nước bị dột", "Cơ sở vật chất", "high"),
    ("Bảng đen phòng học bị cứng, viết lên khó xóa", "Cơ sở vật chất", "low"),
    ("Đèn ở tầng một bị liên tục nháy tắt", "Cơ sở vật chất", "medium"),
    ("Khu vực giữ xe không che mưa, xe bị ướt", "Cơ sở vật chất", "low"),
    ("Máy in ở phòng quản lý bị hỏng từ lâu", "Cơ sở vật chất", "medium"),
    ("Bồn cây quanh sân trường bị héo, không sạch", "Cơ sở vật chất", "low"),
    ("Nắp cống ở sân cả cuốc lỏng lẻo, dễ bị tai nạn", "Cơ sở vật chất", "high"),
    ("Thang bộ ở thư viện bị gỉ, không an toàn", "Cơ sở vật chất", "high"),
    ("Điều hòa phòng quản lý rò nước ra sàn", "Cơ sở vật chất", "medium"),
    ("Bục đứng dạy ở phòng học cũ, bị lung lay", "Cơ sở vật chất", "medium"),
    ("Tấm lót dưới bàn phòng học bị lỏng, dễ trượt chân", "Cơ sở vật chất", "high"),
    ("Thùng rác ở hành lang bị mở toang, rộc rách", "Cơ sở vật chất", "low"),
    ("Cáp mạng nằm lộn xộn trên sàn, dễ vấp ngã", "Cơ sở vật chất", "high"),
    
    # EDUCATION (Giáo dục) - thêm ~25 samples
    ("Cô giáo Anh không chuẩn bị bài giảng", "Giáo dục", "medium"),
    ("Thầy toán chỉ cho làm bài tập, không giải thích", "Giáo dục", "high"),
    ("Lịch học thêm buộc quá nhiều, mệt học sinh", "Giáo dục", "high"),
    ("Sách giáo khoa của một số môn quá khó", "Giáo dục", "medium"),
    ("Giáo viên không feedback bài kiểm tra kỹ lưỡng", "Giáo dục", "medium"),
    ("Dạy Hóa chỉ dùng lý thuyết, không thực hành", "Giáo dục", "medium"),
    ("Bài tập giao về quá nhiều, học sinh không kịp", "Giáo dục", "high"),
    ("Phương pháp dạy cũ kỹ, không hấp dẫn", "Giáo dục", "medium"),
    ("Kiểm tra liên tục, học sinh áp lực", "Giáo dục", "high"),
    ("Cô dạy Lý không trả lời câu hỏi của học sinh", "Giáo dục", "medium"),
    ("Nội dung bài học không liên hệ với thực tế", "Giáo dục", "low"),
    ("Lịch kiểm tra quá dày đặc vào cuối kỳ", "Giáo dục", "high"),
    ("Giáo viên đến lớp quá muộn thường xuyên", "Giáo dục", "medium"),
    ("Không có tài liệu ôn tập cho các kỳ thi lớn", "Giáo dục", "high"),
    ("Thầy dạy Sinh quá nhanh, học sinh không theo kịp", "Giáo dục", "medium"),
    ("Học thêm chiều không được hỗ trợ kinh phí", "Giáo dục", "low"),
    ("Các tiết thực hành Địa bị đặt quá khuya", "Giáo dục", "medium"),
    ("Giáo viên không cho xem lại kiểm tra", "Giáo dục", "medium"),
    ("Chương trình học quá nặng so với thời gian", "Giáo dục", "high"),
    ("Không có môn học thực hành thêm", "Giáo dục", "low"),
    ("Kiểm tra giữa kỳ quá khó so với bài dạy", "Giáo dục", "high"),
    ("Giáo viên không giải đáp trong giờ học tự do", "Giáo dục", "medium"),
    ("Tài liệu giáo dục quá lỗi tiếng", "Giáo dục", "low"),
    ("Dạy Sử không cập nhật kiến thức mới", "Giáo dục", "low"),
    ("Bài kiểm tra không bám sát chương trình", "Giáo dục", "medium"),
    
    # STAFF (Nhân viên) - thêm ~20 samples
    ("Nhân viên canteen lấy khối lượng ít, giá cao", "Nhân viên", "medium"),
    ("Cô vệ sinh không quét sạch lớp", "Nhân viên", "low"),
    ("Bảo vệ trường không tử tế với học sinh", "Nhân viên", "medium"),
    ("Thư ký trường trả lời chậm, thiếu tư tế", "Nhân viên", "medium"),
    ("Nhân viên y tế chưa chuyên môn", "Nhân viên", "high"),
    ("Giáo viên chủ nhiệm không hỗ trợ học sinh", "Nhân viên", "medium"),
    ("Thầy dạy Tin không kiên nhẫn", "Nhân viên", "medium"),
    ("Cô lao công ở nhà vệ sinh không thân thiện", "Nhân viên", "low"),
    ("Nhân viên quán cơm trường thái độ xấu", "Nhân viên", "medium"),
    ("Giám thị quận chế học sinh quá khắt khe", "Nhân viên", "high"),
    ("Viên chức hành chính không giúp đỡ học sinh", "Nhân viên", "low"),
    ("Thầy dạy Thể dục quá gay gắt", "Nhân viên", "medium"),
    ("Cô thư thư không hỗ trợ tìm sách", "Nhân viên", "low"),
    ("Nhân viên điều hành bán trú quá quy tắc", "Nhân viên", "low"),
    ("Giao viên phụ trách đội không tổ chức hoạt động", "Nhân viên", "low"),
    ("Đầu bếp trường nấu ăn sơ sài", "Nhân viên", "medium"),
    ("Kỹ sư mạng trường không support khi có sự cố", "Nhân viên", "high"),
    ("Nhân viên vệ sinh không tuân thủ ATTP", "Nhân viên", "high"),
    ("Giáo viên chiều tối không tư tế với học sinh", "Nhân viên", "medium"),
    ("Thanh tra trường không công bằng khi kiểm tra", "Nhân viên", "high"),
    
    # SAFETY (An toàn) - thêm ~20 samples
    ("Cáp điện ngoài trời có dấu hiệu chập", "An toàn", "critical"),
    ("Cửa phòng học không có khóa an toàn", "An toàn", "high"),
    ("Thang dây phụ ở phòng thao tác thiếu", "An toàn", "high"),
    ("Hóa chất thí nghiệm bảo quản không đúng", "An toàn", "critical"),
    ("Bề mặt sân thượng bị rêu trơn", "An toàn", "high"),
    ("Ga-cơn gas bếp trường bị rò rỉ", "An toàn", "critical"),
    ("Tủ locker cao, học sinh nhỏ không tới được", "An toàn", "medium"),
    ("Không có bó dây cứu hộ ở hồ bơi", "An toàn", "critical"),
    ("Vạch sơn đường xuyên qua sân không rõ", "An toàn", "low"),
    ("Thang máy trường hay bị kẹt", "An toàn", "high"),
    ("Bậc thang cuối hành lang cụt cao", "An toàn", "high"),
    ("Rào khu vệ sinh nữ bị lỏng, dễ bị nhìn thấy", "An toàn", "high"),
    ("Giếng trên sân không có nắp đậy", "An toàn", "critical"),
    ("Tấm lợp ở khu xây dựng bị lung lay", "An toàn", "critical"),
    ("Không có ánh sáng ở khu vực đỗ xe", "An toàn", "high"),
    ("Cáp điện chập xuống sân vào trời mưa", "An toàn", "critical"),
    ("Cửa thoát hiểm bị niêm phong", "An toàn", "critical"),
    ("Chưa có kế hoạch sơ tán khi hỏa hoạn", "An toàn", "critical"),
    ("Bình chữa cháy không được kiểm tra định kỳ", "An toàn", "high"),
    ("Nhà vệ sinh ngoài không an toàn khi trời tối", "An toàn", "high"),
    
    # SCHOOL VIOLENCE (Bạo lực học đường) - thêm ~20 samples
    ("Học sinh lớp trên thường quấy rối em", "Bạo lực học đường", "critical"),
    ("Xảy ra va chạm giữa nhóm học sinh lớp 12", "Bạo lực học đường", "critical"),
    ("Em bị đe dọa trước cửa trường", "Bạo lực học đường", "critical"),
    ("Nhóm học sinh lập nhóm để lôi kéo cùng tục", "Bạo lực học đường", "critical"),
    ("Có học sinh mang dao vào trường", "Bạo lực học đường", "critical"),
    ("Bạn cùng lớp bị đánh tại phòng học", "Bạo lực học đường", "critical"),
    ("Tẩy chay em trong lớp học", "Bạo lực học đường", "high"),
    ("Bị quỵt tiền ăn trưa bắt buộc", "Bạo lực học đường", "high"),
    ("Có em bị cô lập xã hội bị đẩy ra khỏi nhóm", "Bạo lực học đường", "high"),
    ("Học sinh sử dụng ngôn ngữ xúc phạm trước mặt em", "Bạo lực học đường", "high"),
    ("Đất lên mạng xã hội để xúc phạm bạn", "Bạo lực học đường", "high"),
    ("Bạn bị ép làm những việc không muốn", "Bạo lực học đường", "high"),
    ("Có lừa gạt em, lấy tiền không trả", "Bạo lực học đường", "high"),
    ("Đe dọa em nếu không làm theo", "Bạo lực học đường", "critical"),
    ("Bị xúc phạm từ lỏm trên mạng Discord", "Bạo lực học đường", "high"),
    ("Em bị đánh kín đáo, không ai can thiệp", "Bạo lực học đường", "critical"),
    ("Xảy ra cãi nhau gay gắt giữa hai nhóm", "Bạo lực học đường", "high"),
    ("Học sinh lớp cao xâm phạm khu vực của em", "Bạo lực học đường", "high"),
    ("Bị quấy rối qua tin nhắn WhatsApp liên tục", "Bạo lực học đường", "high"),
    ("Có em bị buộc dậu vào tủ vệ sinh", "Bạo lực học đường", "critical"),
    
    # ADMINISTRATION (Hành chính) - thêm ~20 samples
    ("Giá học thêm tăng đột ngột không báo trước", "Hành chính", "medium"),
    ("Báo cáo điểm số chứa nhiều sai sót", "Hành chính", "high"),
    ("Thông báo tuyển sinh quá muộn", "Hành chính", "medium"),
    ("Hóa đơn dịch vụ trường không cõng rõ", "Hành chính", "medium"),
    ("Không được cấp chứng chỉ hành vi tốt", "Hành chính", "medium"),
    ("Yêu cầu xin giấy tờ quá phức tạp", "Hành chính", "low"),
    ("Lịch thi cuối kỳ công bố quá sát giờ", "Hành chính", "high"),
    ("Bảng thành tích học sinh không públic đúng lúc", "Hành chính", "medium"),
    ("Phí hoạt động ngoài khóa tăng mà không hỏi ý kiến", "Hành chính", "medium"),
    ("Không nhận được giấy xác nhận những gì yêu cầu", "Hành chính", "high"),
    ("Đơn xin học từng phần được trả lời chậm", "Hành chính", "medium"),
    ("System quản lý điểm thường xuyên bị lỗi", "Hành chính", "high"),
    ("Không công bố rõ ràng những quy tắc mới", "Hành chính", "low"),
    ("Thông tin tuyển sinh ĐH không được hỗ trợ", "Hành chính", "medium"),
    ("Cấp chứng chỉ hoàn thành khóa học quá lâu", "Hành chính", "medium"),
    ("Email hàng loạt từ trường bị nhầm lẫn", "Hành chính", "low"),
    ("Quyết định xử phạt học sinh không rõ lý do", "Hành chính", "high"),
    ("Không có bộ phận hỗ trợ tâm lý cho học sinh", "Hành chính", "medium"),
    ("Yêu cầu nộp hồ sơ riêng rẽ quá mệt", "Hành chính", "low"),
    ("Không được thông báo về những thay đổi chương trình", "Hành chính", "medium"),
    
    # OTHERS (Khác) - thêm ~15 samples
    ("Nước uống ở máy uống không sạch sẽ", "Khác", "medium"),
    ("Không có khu vực để bồi bổ sung năng lượng", "Khác", "low"),
    ("Thời gian giải lao quá ngắn", "Khác", "low"),
    ("Cấu trúc ngày học quá dài, mệt", "Khác", "medium"),
    ("Không có buổi giao lưu giữa các khối lớp", "Khác", "low"),
    ("Sinh viên thực tập đầy ở trường gây ồn", "Khác", "low"),
    ("Lịch sự kiện của trường không được thông báo", "Khác", "medium"),
    ("Quần áo đồng phục quá chật hoặc rộng", "Khác", "low"),
    ("Không có chuyên gia tư vấn hướng nghiệp", "Khác", "medium"),
    ("Các hoạt động ngoại khoá không đa dạng", "Khác", "low"),
    ("Không có phòng làm việc cho các câu lạc bộ", "Khác", "low"),
    ("Buổi lễ khai giảng tổ chức vội vã", "Khác", "low"),
    ("Không có quỹ hỗ trợ cho học sinh giỏi", "Khác", "medium"),
    ("Lịch tổ chức hội thảo không phù hợp", "Khác", "low"),
    ("Không đủ tài nguyên cho các dự án nghiên cứu", "Khác", "low"),
    
    # ===== THÊM 10 SAMPLES CUỐI ĐỂ LÊN 300 =====
    ("Máy photocopy bị hỏng, không có phòng sao", "Cơ sở vật chất", "high"),
    ("Khu vườn của trường không được chăm sóc", "Cơ sở vật chất", "low"),
    ("Không có bảng xếp hạng học sinh giỏi công khai", "Hành chính", "low"),
    ("Thầy hiệu trưởng không tiếp xúc được với phụ huynh", "Hành chính", "medium"),
    ("Đội bóng đá của trường không được support", "Khác", "low"),
    ("Lớp học thêm thì giáo viên thay muôn lần", "Giáo dục", "medium"),
    ("Không có dự án thực tế cho sinh viên", "Giáo dục", "medium"),
    ("Học sinh bị trêu chọc trên Tiktok toàn trường", "Bạo lực học đường", "high"),
    ("Cây xanh trong trưởng bị chết hết", "Cơ sở vật chất", "low"),
    ("Không được hỗ trợ để tham gia cuộc thi", "Hành chính", "medium"),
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
