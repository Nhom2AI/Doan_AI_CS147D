"""
Training Script for School Feedback Classification Models
Trains multiple models: Baseline, Logistic Regression, SVM
"""

import os
import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.model_selection import train_test_split

# Import custom modules
from preprocessing import DataPreprocessor
from dataset.dataset import get_training_data, CATEGORIES, PRIORITY_MAPPING


class FeedbackClassifier:
    """
    Lớp để training và save models
    """

    def __init__(self):
        self.tfidf_category = None
        self.tfidf_priority = None
        self.model_category = None
        self.model_priority = None
        self.category_le = None
        self.priority_le = None

    def prepare_data(self):
        """
        Chuẩn bị dữ liệu training
        """
        print("[Dataset] Đang tải dữ liệu...")
        data = get_training_data()
        
        texts = data['texts']
        categories = np.array(data['categories'])
        priorities = np.array(data['priorities'])
        
        # Preprocess texts
        print("[Preprocessing] Đang xử lý text...")
        processed_texts = DataPreprocessor.preprocess_batch(texts)
        
        print(f"✓ Loaded {len(processed_texts)} samples")
        print(f"  Categories: {data['category_names']}")
        print(f"  Priorities: {data['priority_names']}")
        
        return processed_texts, categories, priorities, data

    def train_category_model(self, X_train, y_train, X_test, y_test):
        """
        Train category classification model
        """
        print("\n[Category Model] Training...")
        
        # TF-IDF Vectorizer
        self.tfidf_category = TfidfVectorizer(
            max_features=500,
            lowercase=True,
            ngram_range=(1, 2),
            min_df=1,
            max_df=0.8,
        )
        
        X_train_tfidf = self.tfidf_category.fit_transform(X_train)
        X_test_tfidf = self.tfidf_category.transform(X_test)
        
        # Train Logistic Regression (chính)
        print("  - Training Logistic Regression...")
        self.model_category = LogisticRegression(
            max_iter=200,
            class_weight='balanced'
        )
        self.model_category.fit(X_train_tfidf, y_train)
        
        # Evaluate
        y_pred = self.model_category.predict(X_test_tfidf)
        accuracy = accuracy_score(y_test, y_pred)
        print(f"  ✓ Accuracy: {accuracy:.4f}")
        print(f"\n  Classification Report:\n{classification_report(y_test, y_pred)}")
        
        return accuracy

    def train_priority_model(self, X_train, y_train, X_test, y_test):
        """
        Train priority prediction model
        """
        print("\n[Priority Model] Training...")
        
        # TF-IDF Vectorizer
        self.tfidf_priority = TfidfVectorizer(
            max_features=500,
            lowercase=True,
            ngram_range=(1, 2),
            min_df=1,
            max_df=0.8,
        )
        
        X_train_tfidf = self.tfidf_priority.fit_transform(X_train)
        X_test_tfidf = self.tfidf_priority.transform(X_test)
        
        # Train SVM
        print("  - Training SVM...")
        self.model_priority = SVC(
            kernel='rbf',
            C=1.0,
            probability=True,
            random_state=42,
            class_weight='balanced'
        )
        self.model_priority.fit(X_train_tfidf, y_train)
        
        # Evaluate
        y_pred = self.model_priority.predict(X_test_tfidf)
        accuracy = accuracy_score(y_test, y_pred)
        print(f"  ✓ Accuracy: {accuracy:.4f}")
        print(f"\n  Classification Report:\n{classification_report(y_test, y_pred)}")
        
        return accuracy

    def save_models(self, model_path='models'):
        """
        Save trained models
        """
        if not os.path.exists(model_path):
            os.makedirs(model_path)
        
        print(f"\n[Models] Saving to {model_path}...")
        
        joblib.dump(self.tfidf_category, f'{model_path}/tfidf_category.pkl')
        joblib.dump(self.model_category, f'{model_path}/model_category.pkl')
        
        joblib.dump(self.tfidf_priority, f'{model_path}/tfidf_priority.pkl')
        joblib.dump(self.model_priority, f'{model_path}/model_priority.pkl')
        
        # Save metadata
        metadata = {
            'categories': CATEGORIES,
            'priorities': PRIORITY_MAPPING,
        }
        joblib.dump(metadata, f'{model_path}/metadata.pkl')
        
        print(f"  ✓ Models saved successfully!")

    def train(self):
        """
        Full training pipeline
        """
        print("=" * 60)
        print("School Feedback NLP - Model Training Pipeline")
        print("=" * 60)
        
        # Prepare data
        X, y_cat, y_pri, data = self.prepare_data()
        
        # Split data
        print("\n[Data Split] 80% train, 20% test...")
        X_train, X_test, y_cat_train, y_cat_test, y_pri_train, y_pri_test = train_test_split(
            X, y_cat, y_pri,
            test_size=0.2,
            random_state=42,
            stratify=y_cat
        )
        
        print(f"  Train samples: {len(X_train)}")
        print(f"  Test samples: {len(X_test)}")
        
        # Train models
        cat_accuracy = self.train_category_model(
            X_train, y_cat_train, X_test, y_cat_test
        )
        
        pri_accuracy = self.train_priority_model(
            X_train, y_pri_train, X_test, y_pri_test
        )
        
        # Save models
        self.save_models()
        
        print("\n" + "=" * 60)
        print("Training Complete!")
        print(f"Category Model Accuracy: {cat_accuracy:.4f}")
        print(f"Priority Model Accuracy: {pri_accuracy:.4f}")
        print("=" * 60)


if __name__ == '__main__':
    classifier = FeedbackClassifier()
    classifier.train()
