#!/usr/bin/env python
"""
Test model predict bias - xem nó predict category gì chủ yếu
"""

from predict import FeedbackPredictor
from collections import Counter

predictor = FeedbackPredictor('models')

# Test với 30 dòng random feedbacks
test_feedbacks = [
    "Bàn ghế lớp cũ",
    "Giáo viên dạy tốt",
    "Bạn bị bắt nạt",
    "Hóa đơn học phí không rõ",
    "Nhân viên tư thế không tốt",
    "Dây điện lộ ra",
    "Máy chiếu hỏng",
    "Thầy chỉ trích học sinh",
    "Xảy ra đánh nhau",
    "Thư viện đóng sớm",
    "Trần nhà rò nước",
    "Kiểm tra quá khó",
    "Bảo vệ thiếu tôn trọng",
    "Nhà vệ sinh bẩn",
    "Lịch học kiểm tra dày",
    "Cô y tế không có mặt",
    "Cửa vỡ mưa vào",
    "Danh sách lớp muộn",
    "Cô lao công ồn",
    "Em bị ức hiếp",
    "Tủ locker nguy hiểm",
    "Tài liệu thư viện cũ",
    "Sàn hành lang trơn",
    "Quy tắc nha trường thay đổi",
    "Canteen chậm",
    "Bàn học lung lay",
    "Loa phát thanh âm nhỏ",
    "Phòng quá nóng",
    "Website trường lỗi",
    "Cô giáo không chuyên môn",
]

category_predictions = []
priority_predictions = []

print("=" * 70)
print("TESTING MODEL PREDICTIONS")
print("=" * 70)

for text in test_feedbacks:
    result = predictor.predict(text)
    category_predictions.append(result['category'])
    priority_predictions.append(result['priority'])
    print(f"\n{text}")
    print(f"  → Category: {result['category']} (conf={result['details']['category_confidence']})")
    print(f"  → Priority: {result['priority']} (conf={result['details']['priority_confidence']})")

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)

category_dist = Counter(category_predictions)
priority_dist = Counter(priority_predictions)

print("\nCategory Distribution:")
for cat, count in category_dist.most_common():
    pct = (count / len(category_predictions)) * 100
    print(f"  {cat:20s}: {count:2d} ({pct:5.1f}%)")

print("\nPriority Distribution:")
for pri, count in priority_dist.most_common():
    pct = (count / len(priority_predictions)) * 100
    print(f"  {pri:10s}: {count:2d} ({pct:5.1f}%)")

print("\n🔴 ISSUE DETECTED:")
print(f"  - Only {len(category_dist)} unique categories predicted")
print(f"  - Expected: 7 categories (Facility, Education, Staff, Safety, Admin, Violence, Other)")
print(f"  - Missing: {7 - len(category_dist)} categories")
