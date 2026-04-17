# ============================================================
# Vietnamese Text Preprocessing Module
# ============================================================

import re
import unicodedata
from underthesea import word_tokenize

# Teencode & Abbreviation Dictionary
TEENCODE_DICT = {
    'bạn': 'bạn',
    'bn': 'bạn',
    'bnnn': 'bạn',
    'cô': 'cô',
    'cô gái': 'cô gái',
    'cty': 'công ty',
    'đkm': 'được không mà',
    'dms': 'đầu mặt sáp',
    'dmx': 'đầu mặt x',
    'dk': 'được không',
    'đt': 'điện thoại',
    'fb': 'facebook',
    'ff': 'facebook',
    'hk': 'học kỳ',
    'kh': 'không',
    'kh có': 'không có',
    'k': 'không',
    'ko': 'không',
    'khó': 'khó',
    'lm': 'làm',
    'lắm': 'lắm',
    'ms': 'mới',
    'mình': 'mình',
    'mk': 'mình',
    'mn': 'mọn người',
    'ơi': 'ơi',
    'pk': 'phòng kỹ',
    'pt': 'phòng thầy',
    'quá': 'rất',
    'qá': 'rất',
    'sao': 'sao',
    'scs': 'sư cơm sữa',
    't': 'tôi',
    'tại': 'tại',
    'thách': 'thách',
    'thích': 'thích',
    'tk': 'tật kỳ',
    'tm': 'tạm',
    'vch': 'vừa chỉnh hành',
    'vl': 'vô lý',
    've': 'về',
    'wc': 'nhà vệ sinh',
    'wtf': 'gì thế',
    'yeu': 'yêu',
    'yêu': 'yêu',
}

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

    @staticmethod
    def expand_teencode(text):
        """
        Chuyển teencode/viết tắt sang tiếng Việt đúng
        VD: 'bn' → 'bạn', 'k' → 'không', 'fb' → 'facebook'
        """
        words = text.split()
        expanded_words = []
        
        for word in words:
            # Tìm trong dictionary (case-insensitive)
            lower_word = word.lower()
            if lower_word in TEENCODE_DICT:
                expanded_words.append(TEENCODE_DICT[lower_word])
            else:
                expanded_words.append(word)
        
        return ' '.join(expanded_words)

    @classmethod
    def clean(cls, text):
        """
        Pipeline làm sạch text hoàn chỉnh:
        1. Xóa emoji
        2. Xóa ký tự đặc biệt
        3. Chuẩn hóa khoảng trắng
        4. Chuyển về chữ thường
        5. Chuyển teencode sang tiếng Việt đúng (NEW)
        """
        # 1. Xóa emoji
        text = cls.remove_emoji(text)
        
        # 2. Xóa ký tự đặc biệt
        text = cls.remove_special_chars(text)
        
        # 3. Chuẩn hóa khoảng trắng
        text = cls.normalize_whitespace(text)
        
        # 4. Chuyển về chữ thường
        text = cls.to_lowercase(text)
        
        # 5. NEW: Chuyển teencode sang tiếng Việt đúng
        text = cls.expand_teencode(text)
        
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
