#!/usr/bin/env python
"""
Diagnostic script để phát hiện vấn đề prediction
"""

import joblib
from predict import FeedbackPredictor

# Test 1: Metadata checking
print("=" * 70)
print("TEST 1: METADATA CHECK")
print("=" * 70)

metadata = joblib.load('models/metadata.pkl')

print("\nCategories:")
for name, id in metadata['categories'].items():
    print(f"  ID {id}: {name}")

print("\nPriorities:")
for name, id in metadata['priorities'].items():
    print(f"  ID {id}: {name}")

# Test 2: Test predictions
print("\n" + "=" * 70)
print("TEST 2: TEST PREDICTIONS")
print("=" * 70)

predictor = FeedbackPredictor('models')

test_cases = [
    # Test category
    ("Bàn ghế lớp 10A rất cũ, cần thay mới", "Should be: Cơ sở vật chất (Facility)"),
    ("Thầy dạy toán không rõ, các công thức không hiểu", "Should be: Giáo dục (Education)"),
    ("Em bị bạn ức hiếp hàng ngày, chế nhạo ngoại hình", "Should be: Bạo lực học đường (Violence)"),
    ("Hệ thống điểm online cập nhật chậm, có sai sót", "Should be: Hành chính (Admin)"),
    ("Nhân viên canteen bán đồ ăn hôi thối", "Should be: Nhân viên (Staff)"),
    ("Dây điện lộ ra rất nguy hiểm", "Should be: An toàn (Safety)"),
]

for text, expected in test_cases:
    result = predictor.predict(text)
    print(f"\nText: {text[:50]}...")
    print(f"Expected: {expected}")
    print(f"Predicted: Category={result['category']}, Priority={result['priority']}, Confidence={result['confidence']}")
    print(f"Details: Category_conf={result['details']['category_confidence']}, Priority_conf={result['details']['priority_confidence']}")

# Test 3: Priority distribution check
print("\n" + "=" * 70)
print("TEST 3: PRIORITY PREDICTION TEST")
print("=" * 70)

priority_test_cases = [
    ("Bàn ghế cũ, cần thay", "low"),
    ("Đèn tối, khó nhìn bảng", "medium"),
    ("Cửa vỡ, mưa vào lớp", "high"),
    ("Chuột trong nhà vệ sinh, nguy hiểm", "critical"),
]

for text, expected_priority in priority_test_cases:
    result = predictor.predict(text)
    print(f"\nText: {text}")
    print(f"Expected priority: {expected_priority}")
    print(f"Predicted priority: {result['priority']}")
    print(f"Confidence: {result['details']['priority_confidence']}")
