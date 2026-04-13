# ============================================================
# Vietnamese Text Preprocessing Module
# ============================================================

import re
import unicodedata
from underthesea import word_tokenize

class TextCleaner:
    """
    Lớp để làm sạch và chuẩn hóa text tiếng Việt
    """

    @staticmethod
    def remove_special_chars(text):
        """
        Xóa ký tự đặc biệt, giữ lại chữ cái, số và khoảng trắng
        """
        # Xóa URL
        text = re.sub(r'http\S+', '', text)
        
        # Xóa email
        text = re.sub(r'\S+@\S+', '', text)
        
        # Giữ chữ cái Việt, số, và khoảng trắng
        text = re.sub(r'[^\w\s\u0100-\u01B0\u1E00-\u1EFF]', ' ', text)
        
        return text

    @staticmethod
    def remove_emoji(text):
        """
        Xóa emoji từ text
        """
        emoji_pattern = re.compile(
            "["
            "\U0001F600-\U0001F64F"  # emoticons
            "\U0001F300-\U0001F5FF"  # symbols & pictographs
            "\U0001F680-\U0001F6FF"  # transport & map symbols
            "]+", flags=re.UNICODE
        )
        return emoji_pattern.sub(r'', text)

    @staticmethod
    def normalize_whitespace(text):
        """
        Chuẩn hóa khoảng trắng (thay thế nhiều khoảng trắng bằng 1)
        """
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    @staticmethod
    def to_lowercase(text):
        """
        Chuyển về chữ thường
        """
        return text.lower()

    @staticmethod
    def remove_accents(text):
        """
        Xóa dấu tiếng Việt (tùy chọn - nếu muốn)
        """
        nfd_form = unicodedata.normalize('NFD', text)
        return ''.join(char for char in nfd_form if unicodedata.category(char) != 'Mn')

    @classmethod
    def clean(cls, text):
        """
        Pipeline làm sạch text hoàn chỉnh
        """
        # 1. Xóa emoji
        text = cls.remove_emoji(text)
        
        # 2. Xóa ký tự đặc biệt
        text = cls.remove_special_chars(text)
        
        # 3. Chuẩn hóa khoảng trắng
        text = cls.normalize_whitespace(text)
        
        # 4. Chuyển về chữ thường
        text = cls.to_lowercase(text)
        
        return text

    @staticmethod
    def tokenize(text):
        """
        Tách từ tiếng Việt
        """
        try:
            tokens = word_tokenize(text)
            return tokens
        except Exception:
            # Fallback: đơn giản split bởi khoảng trắng
            return text.split()


class DataPreprocessor:
    """
    Lớp để xử lý preprocessing cho cả dataset
    """

    @staticmethod
    def preprocess_text(text):
        """
        Preprocess một text
        """
        # 1. Clean text
        cleaned = TextCleaner.clean(text)
        
        # 2. Tokenize
        tokens = TextCleaner.tokenize(cleaned)
        
        # 3. Join lại
        preprocessed = ' '.join(tokens)
        
        return preprocessed

    @staticmethod
    def preprocess_batch(texts):
        """
        Preprocess batch texts
        """
        return [DataPreprocessor.preprocess_text(text) for text in texts]


if __name__ == '__main__':
    # Test
    sample = "Xin nhà trường thay bàn ghế lớp 10A! 😢😭 Các bàn bị gập, rất khó chịu..."
    cleaned = TextCleaner.clean(sample)
    print(f"Original: {sample}")
    print(f"Cleaned: {cleaned}")
    
    preprocessed = DataPreprocessor.preprocess_text(sample)
    print(f"Preprocessed: {preprocessed}")
