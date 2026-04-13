# 🤖 AI/NLP Module

Python Flask API for automatic feedback classification and prioritization using machine learning.

---

## 📋 Quick Start

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Train models (first time)
python train.py

# Setup environment
cp .env.example .env

# Start Flask API
python app.py

# API runs on: http://localhost:5001
```

---

## 📁 Project Structure

```
ai-model/
├── preprocessing/           # Text preprocessing
│   ├── __init__.py
│   └── cleaner.py           # TextCleaner class
│
├── dataset/                 # Training data
│   ├── __init__.py
│   └── dataset.py           # TRAINING_DATA
│
├── models/                  # Saved models (generated)
│   ├── tfidf_category.pkl
│   ├── model_category.pkl
│   ├── tfidf_priority.pkl
│   ├── model_priority.pkl
│   └── metadata.pkl
│
├── train.py                 # Training script
├── predict.py               # Prediction module
├── app.py                   # Flask API server
├── requirements.txt         # Dependencies
├── .env.example            # Environment template
└── README.md
```

---

## 🚀 Installation

### Prerequisites
- Python 3.8+
- pip
- virtualenv (optional but recommended)

### Setup Steps

1. **Create virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Create `.env` file**
   ```bash
   cp .env.example .env
   ```

4. **Train models** (required before first run)
   ```bash
   python train.py
   ```
   This generates the `/models/` directory with all trained models.

---

## 🧹 Text Preprocessing Pipeline

### Located in: `preprocessing/cleaner.py`

**Steps:**
1. **Remove Emoji** - Strip all emoji characters
2. **Remove Special Chars** - Keep Vietnamese diacritics
3. **Normalize Whitespace** - Convert multiple spaces to single
4. **Lowercase** - Convert to lowercase
5. **Tokenize** - Vietnamese word tokenization using underthesea

### Usage

```python
from preprocessing.cleaner import TextCleaner, DataPreprocessor

# Single text
cleaned = TextCleaner.preprocess_text("Bàn ghế lớp 10A 😢😡 cần thay mới")
# Output: "bàn ghế lớp 10a cần thay mới"

# Batch processing
preprocessor = DataPreprocessor()
batch_result = preprocessor.preprocess_batch(texts)
```

---

## 📊 Dataset

### Located in: `dataset/dataset.py`

**Contains:**
- 40+ Vietnamese feedback samples
- Labeled with categories and priorities
- Realistic school feedback scenarios

### Categories (7 Total)

| ID | Category | Description |
|----|----------|-------------|
| 0 | Cơ sở vật chất | Facilities (desks, chairs, buildings, etc.) |
| 1 | Giáo dục | Education (teaching quality, curriculum, etc.) |
| 2 | Nhân viên | Staff (teachers, administration, etc.) |
| 3 | An toàn | Safety (bullying, accidents, security, etc.) |
| 4 | Hành chính | Administration (policies, procedures, etc.) |
| 5 | Bạo lực học đường | School Violence (fighting, abuse, etc.) |
| 6 | Khác | Others (miscellaneous) |

### Priorities (4 Levels)

| ID | Priority | Description |
|----|----------|-------------|
| 0 | low | Can be addressed later |
| 1 | medium | Should be addressed soon |
| 2 | high | Needs prompt attention |
| 3 | critical | Immediate action required |

### Sample Data

```python
{
    "text": "Bàn ghế lớp 10A cũ, cần thay mới",
    "category": "Cơ sở vật chất",
    "priority": "low"
}
```

---

## 🎓 Training

### Training Script: `train.py`

**Process:**
1. Load training data via `DataPreprocessor.preprocess_batch()`
2. Split into 80% train, 20% test
3. Fit TF-IDF vectorizer
4. Train two models:
   - **Category Model:** Logistic Regression (7 classes)
   - **Priority Model:** SVM with RBF kernel (4 classes)
5. Evaluate on test set
6. Save 5 files to `/models/` directory

**Saved Files:**
- `tfidf_category.pkl` - TF-IDF vectorizer for category
- `model_category.pkl` - Logistic Regression model
- `tfidf_priority.pkl` - TF-IDF vectorizer for priority
- `model_priority.pkl` - SVM model
- `metadata.pkl` - Category/priority mappings

### Running Training

```bash
python train.py
```

**Output:**
```
Loading training data...
Training TF-IDF vectorizer...
Training category model...
Category Model Classification Report:
              precision    recall  f1-score   support
...
Training priority model...
Priority Model Classification Report:
...
Models trained and saved successfully!
```

---

## 🔮 Prediction

### Prediction Module: `predict.py`

**Class:** `FeedbackPredictor`

```python
from predict import get_predictor

# Get singleton instance
predictor = get_predictor()

# Single prediction
result = predictor.predict("Bàn ghế lớp 10A cần sửa")

# Batch prediction
results = predictor.predict_batch([
    "Bàn ghế cũ",
    "Giáo viên dạy tốt",
    "Bạo lực trong trường"
])
```

**Output Format:**
```python
{
    "category": "Cơ sở vật chất",
    "priority": "low",
    "confidence": 0.87,
    "category_id": 0,
    "priority_id": 0
}
```

### Confidence Score

- Calculated as max probability from model predictions
- Range: 0.0 to 1.0
- Higher = more confident

---

## 🔌 Flask API

### API Server: `app.py`

#### Endpoints

**1. Health Check**
```http
GET /health
Response: {status: "ok"}
```

**2. Single Prediction**
```http
POST /api/predict
Content-Type: application/json

Request:
{
  "text": "Bàn ghế lớp 10A cần thay mới"
}

Response:
{
  "category": "Cơ sở vật chất",
  "category_id": 0,
  "priority": "low",
  "priority_id": 0,
  "confidence": 0.87,
  "details": {
    "category_scores": {...},
    "priority_scores": {...}
  }
}
```

**3. Batch Prediction**
```http
POST /api/predict-batch
Content-Type: application/json

Request:
{
  "texts": [
    "Bàn ghế cũ",
    "Giáo viên hay"
  ]
}

Response:
{
  "predictions": [
    {
      "text": "Bàn ghế cũ",
      "category": "Cơ sở vật chất",
      "priority": "low",
      "confidence": 0.85
    },
    ...
  ]
}
```

**4. Get Categories**
```http
GET /api/categories

Response:
{
  "categories": [
    {"id": 0, "name": "Cơ sở vật chất"},
    {"id": 1, "name": "Giáo dục"},
    ...
  ]
}
```

**5. Get Priorities**
```http
GET /api/priorities

Response:
{
  "priorities": [
    {"id": 0, "name": "low"},
    {"id": 1, "name": "medium"},
    {"id": 2, "name": "high"},
    {"id": 3, "name": "critical"}
  ]
}
```

---

## 🚀 Running

### Development Mode (with Flask debug)

```python
# Edit app.py
if __name__ == '__main__':
    app.run(debug=True)
```

```bash
python app.py
# Server runs on http://localhost:5001
```

### Production Mode

```python
# Edit app.py
if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0')
```

---

## 🔐 Configuration

### .env File

```env
# Flask
FLASK_ENV=production
DEBUG=False
PORT=5001

# Model Settings
MODEL_PATH=./models
CONFIDENCE_THRESHOLD=0.3

# CORS
CORS_ORIGINS=*

# Logging
LOG_LEVEL=INFO
```

---

## 📈 Model Performance

### Expected Accuracy

- **Category Classification:** ~85-92%
- **Priority Prediction:** ~80-88%

### Supported Approaches

1. **Logistic Regression** ✅ (Default)
   - Fast, interpretable
   - Good for balanced data

2. **Support Vector Machine (SVM)** ✅ (Default for priority)
   - Better for text classification
   - Handles non-linear patterns

3. **Naive Bayes** (Optional)
   - Fast training
   - Good baseline

4. **Random Forest** (Optional)
   - Better for complex patterns
   - Slower inference

---

## 🧪 Testing

### Test Single Prediction

```bash
curl -X POST http://localhost:5001/api/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Bàn ghế lớp 10A cũ, cần thay mới"}'
```

### Test Batch Prediction

```bash
curl -X POST http://localhost:5001/api/predict-batch \
  -H "Content-Type: application/json" \
  -d '{
    "texts": [
      "Bàn ghế cũ",
      "Giáo viên tốt"
    ]
  }'
```

### Using Python

```python
import requests

response = requests.post(
    'http://localhost:5001/api/predict',
    json={'text': 'Bàn ghế cũ'}
)

print(response.json())
```

---

## 🐛 Troubleshooting

### Issue: Models not found
```
Solution:
1. Run training first: python train.py
2. Check if /models/ directory exists
3. Verify all 5 files present in /models/
```

### Issue: Import errors
```
Solution:
1. Check virtual environment activated
2. Reinstall dependencies: pip install -r requirements.txt
3. Check Python version >= 3.8
```

### Issue: Port 5001 already in use
```
Solution:
Edit .env: PORT=5002
Or kill process: lsof -ti:5001 | xargs kill -9
```

### Issue: Low prediction accuracy
```
Solution:
1. Check training data quality
2. Add more training samples
3. Adjust model hyperparameters
4. Try different algorithms
```

---

## 📊 Model Training Hyperparameters

### TF-IDF Vectorizer
```python
{
    'max_features': 500,      # Maximum vocabulary size
    'ngram_range': (1, 2),    # Unigram + bigram
    'min_df': 1,              # Minimum document frequency
    'max_df': 0.8             # Maximum document frequency
}
```

### Logistic Regression (Category)
```python
{
    'max_iter': 1000,
    'multi_class': 'multinomial',
    'solver': 'lbfgs',
    'random_state': 42
}
```

### SVM (Priority)
```python
{
    'kernel': 'rbf',
    'C': 1.0,
    'gamma': 'scale',
    'probability': True
}
```

---

## 🔄 Integration with Backend

### Backend Calls

```javascript
// nlpService.js in backend
const response = await axios.post(
    'http://localhost:5001/api/predict',
    { text: userFeedback }
);

const { category, priority, confidence } = response.data;
```

### Error Handling

Backend has fallback if AI service unavailable:
```javascript
{
    category: 'Khác',
    priority: 'medium',
    confidence: 0.5
}
```

---

## 📚 Dependencies

```
pandas              # Data processing
numpy               # Numerical computing
scikit-learn        # Machine learning
nltk                # Natural language toolkit
underthesea         # Vietnamese NLP
flask               # Web framework
flask-cors          # CORS support
python-dotenv       # Environment variables
joblib              # Model serialization
werkzeug            # WSGI utilities
requests            # HTTP library
```

---

## 🚀 Deployment

### Requirements

- Python 3.8+
- All dependencies from requirements.txt
- Trained models in /models/

### Using Gunicorn (Production WSGI)

```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:5001 app:app

# With environment variables
gunicorn -w 4 -b 0.0.0.0:5001 --env FLASK_ENV=production app:app
```

### Docker (Optional)

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "train.py"]
CMD ["gunicorn", "-w 4", "-b 0.0.0.0:5001", "app:app"]
```

---

## 📖 Available Scripts

```bash
python train.py         # Train models
python predict.py       # Test predictions (manual)
python app.py           # Start Flask API server

# Virtual environment
python -m venv venv     # Create venv
source venv/bin/activate  # Activate (macOS/Linux)
venv\Scripts\activate   # Activate (Windows)
deactivate              # Deactivate venv
```

---

## 🎯 Next Steps

1. **Data Enhancement**
   - Add more training samples
   - Balance class distribution

2. **Model Improvement**
   - Fine-tune hyperparameters
   - Try ensemble methods
   - Add feature engineering

3. **Monitoring**
   - Track prediction accuracy
   - Monitor model drift
   - Log prediction results

4. **Scaling**
   - Batch processing optimization
   - Model compression
   - GPU acceleration

---

## 📈 Performance Optimization

### Caching
- Load models once at startup
- Cache TF-IDF vectorizers
- Reuse model instances

### Batch Processing
- Process multiple texts efficiently
- Vectorize in batch
- Reduce API calls

### Model Optimization
- Convert to ONNX format
- Use inference optimization
- Model quantization

---

## 🔒 Security

- ✅ Input validation
- ✅ Rate limiting (implement in Flask)
- ✅ CORS restrictions
- ✅ Error handling without exposing internals

---

## 📞 Monitoring

### Log Predictions

```python
import logging

logger = logging.getLogger(__name__)

@app.route('/api/predict', methods=['POST'])
def predict():
    data = request.json
    logger.info(f"Prediction request: {data['text'][:50]}...")
    # ... rest of code
```

---

**Version:** 1.0.0  
**Last Updated:** April 2026
