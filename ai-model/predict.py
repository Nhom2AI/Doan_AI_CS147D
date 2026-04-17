"""
Prediction Script for School Feedback Classification
"""

import os
import joblib
from preprocessing import DataPreprocessor


class FeedbackPredictor:
    """
    Lớp để load models và predict
    """

    def __init__(self, model_path='models'):
        self.model_path = model_path
        self.tfidf_category = None
        self.model_category = None
        self.tfidf_priority = None
        self.model_priority = None
        self.metadata = None
        self.load_models()

    def load_models(self):
        """
        Load trained models
        """
        try:
            print("[Models] Loading trained models...")
            
            self.tfidf_category = joblib.load(f'{self.model_path}/tfidf_category.pkl')
            self.model_category = joblib.load(f'{self.model_path}/model_category.pkl')
            
            self.tfidf_priority = joblib.load(f'{self.model_path}/tfidf_priority.pkl')
            self.model_priority = joblib.load(f'{self.model_path}/model_priority.pkl')
            
            self.metadata = joblib.load(f'{self.model_path}/metadata.pkl')
            
            print("✓ Models loaded successfully!")
            
        except FileNotFoundError as e:
            print(f"✗ Error: Models not found. Please run train.py first.")
            raise

    def predict(self, text, confidence_threshold=0.5):
        """
        Predict category and priority for a given text
        
        Args:
            text (str): Input feedback text
            confidence_threshold (float): Threshold for ambiguous detection (default 0.5)
        
        Returns:
            dict: {
                'category': str,
                'priority': str,
                'confidence': float (0-1),
                'is_ambiguous': bool,  # NEW: True if confidence < threshold
                'details': {...}
            }
        """
        # Preprocess text
        processed_text = DataPreprocessor.preprocess_text(text)
        
        # Vectorize
        X_cat = self.tfidf_category.transform([processed_text])
        X_pri = self.tfidf_priority.transform([processed_text])
        
        # Predict category
        category_id = self.model_category.predict(X_cat)[0]
        category_proba = self.model_category.predict_proba(X_cat)[0]
        category_confidence = float(max(category_proba))
        
        # Get category name
        categories = self.metadata['categories']
        category_name = [k for k, v in categories.items() if v == category_id][0]
        
        # Predict priority
        priority_id = self.model_priority.predict(X_pri)[0]
        priority_proba = self.model_priority.predict_proba(X_pri)[0]
        priority_confidence = float(max(priority_proba))
        
        # Get priority name
        priorities = self.metadata['priorities']
        priority_name = [k for k, v in priorities.items() if v == priority_id][0]
        
        # Use higher confidence between category and priority
        confidence = max(category_confidence, priority_confidence)
        
        # NEW: Detect ambiguous labels (low confidence)
        is_ambiguous = confidence < confidence_threshold
        
        return {
            'category': category_name,
            'priority': priority_name,
            'confidence': round(confidence, 2),
            'is_ambiguous': is_ambiguous,  # True if possibly mơ hồ về nhân
            'details': {
                'category_name': category_name,
                'category_confidence': round(category_confidence, 2),
                'priority_name': priority_name,
                'priority_confidence': round(priority_confidence, 2),
                'ambiguity_reason': 'Low confidence score' if is_ambiguous else None,
            }
        }

    def predict_batch(self, texts):
        """
        Predict for multiple texts
        """
        results = []
        for text in texts:
            results.append(self.predict(text))
        return results


# Global predictor instance
_predictor = None

def get_predictor():
    """
    Get or create global predictor
    """
    global _predictor
    if _predictor is None:
        _predictor = FeedbackPredictor()
    return _predictor


def predict(text):
    """
    Simple predict function
    """
    predictor = get_predictor()
    return predictor.predict(text)


if __name__ == '__main__':
    # Test
    predictor = FeedbackPredictor()
    
    test_texts = [
        "Bàn ghế lớp 10A rất cũ, cần thay mới",
        "Thầy giáo đó chỉ trích học sinh liên tục",
        "Nhà vệ sinh bẩn, có chuột chạy loanh quanh",
        "Bài tập quá nhiều, không có thời gian ôn tập",
    ]
    
    print("\n" + "=" * 60)
    print("Testing Predictions")
    print("=" * 60)
    
    for text in test_texts:
        result = predictor.predict(text)
        print(f"\nText: {text}")
        print(f"Category: {result['category']}")
        print(f"Priority: {result['priority']}")
        print(f"Confidence: {result['confidence']}")
