"""
Flask API Server for NLP Prediction Service
"""

import os
import sys
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from predict import FeedbackPredictor, predict

load_dotenv()

app = Flask(__name__)
CORS(app)

# Global predictor
predictor = None

# ============================================================
# Initialize predictor
# ============================================================

@app.before_request
def initialize_predictor():
    """Initialize predictor on first request"""
    global predictor
    if predictor is None:
        try:
            print("[App] Initializing predictor...")
            predictor = FeedbackPredictor(model_path='models')
        except Exception as e:
            print(f"[Error] Failed to load models: {e}")

# ============================================================
# API Endpoints
# ============================================================

@app.route('/health', methods=['GET'])
def health():
    """Health check"""
    return jsonify({
        'status': 'ok',
        'service': 'nlp-classifier'
    }), 200


@app.route('/api/predict', methods=['POST'])
def api_predict():
    """
    Predict category and priority for feedback text
    
    Request:
    {
        "text": "Bàn ghế lớp 10A cũ, cần thay mới"
    }
    
    Response:
    {
        "category": "Cơ sở vật chất",
        "priority": "low",
        "confidence": 0.87
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({
                'error': 'Missing "text" field'
            }), 400
        
        text = data['text'].strip()
        if not text:
            return jsonify({
                'error': '"text" cannot be empty'
            }), 400
        
        if predictor is None:
            return jsonify({
                'error': 'Predictor not initialized'
            }), 500
        
        result = predictor.predict(text)
        
        return jsonify(result), 200
        
    except Exception as e:
        print(f"[Error] Prediction error: {e}")
        return jsonify({
            'error': str(e)
        }), 500


@app.route('/api/predict-batch', methods=['POST'])
def api_predict_batch():
    """
    Predict for multiple texts at once
    
    Request:
    {
        "texts": ["Text 1", "Text 2", ...]
    }
    
    Response:
    {
        "predictions": [
            {"category": "...", "priority": "...", "confidence": ...},
            ...
        ]
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'texts' not in data:
            return jsonify({
                'error': 'Missing "texts" field'
            }), 400
        
        texts = data['texts']
        if not isinstance(texts, list):
            return jsonify({
                'error': '"texts" must be a list'
            }), 400
        
        if predictor is None:
            return jsonify({
                'error': 'Predictor not initialized'
            }), 500
        
        predictions = predictor.predict_batch(texts)
        
        return jsonify({
            'predictions': predictions
        }), 200
        
    except Exception as e:
        print(f"[Error] Batch prediction error: {e}")
        return jsonify({
            'error': str(e)
        }), 500


@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Get available categories"""
    if predictor is None or predictor.metadata is None:
        return jsonify({'error': 'Predictor not initialized'}), 500
    
    categories = predictor.metadata.get('categories', {})
    return jsonify({
        'categories': {v: k for k, v in categories.items()}
    }), 200


@app.route('/api/priorities', methods=['GET'])
def get_priorities():
    """Get available priorities"""
    if predictor is None or predictor.metadata is None:
        return jsonify({'error': 'Predictor not initialized'}), 500
    
    priorities = predictor.metadata.get('priorities', {})
    return jsonify({
        'priorities': {v: k for k, v in priorities.items()}
    }), 200


# ============================================================
# Error Handler
# ============================================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'error': 'Not found'
    }), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({
        'error': 'Internal server error'
    }), 500


# ============================================================
# Main
# ============================================================

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5001))
    debug = os.getenv('DEBUG', 'False') == 'True'
    
    print(f"""
╔════════════════════════════════════════════════════════════╗
║   School Feedback NLP - API Server                        ║
║   Running on: http://localhost:{port}                         ║
║   Debug: {debug}                                              ║
╚════════════════════════════════════════════════════════════╝
    """)
    
    app.run(host='0.0.0.0', port=port, debug=debug)
