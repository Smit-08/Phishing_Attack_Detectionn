from flask import Blueprint, request, jsonify
import joblib
import os
import numpy as np
from ml.feature_extractor import URLFeatureExtractor

api_bp = Blueprint('api', __name__)

model_path = 'models/phishing_model.pkl'
model = None
extractor = URLFeatureExtractor()

def load_model():
    global model
    if model is None and os.path.exists(model_path):
        model = joblib.load(model_path)

@api_bp.route('/predict', methods=['POST'])
def predict():
    load_model()
    if not model:
        return jsonify({'error': 'Model not trained yet'}), 503

    data = request.get_json()
    if not data or 'url' not in data:
        return jsonify({'error': 'No URL provided'}), 400

    url = data['url']
    
    try:
        # Extract features (detailed and vector)
        detailed_features = extractor.extract_features(url)
        feature_vector = extractor.get_feature_vector(url)
        
        # Reshape for model (1 sample)
        features_array = np.array(feature_vector).reshape(1, -1)
        
        # Predict
        prediction = model.predict(features_array)[0]
        probability = model.predict_proba(features_array)[0][1] # Probability of class 1 (Phishing)
        
        result = "Phishing" if prediction == 1 else "Legitimate"
        
        # Format detailed features for the UI (Explainable AI)
        # We simplify some keys for better UI display
        analysis_breakdown = {
            'Entropy': round(detailed_features.get('entropy', 0), 2),
            'Keyword Score': detailed_features.get('keyword_score', 0),
            'Digit Count': detailed_features.get('digit_count', 0),
            'Subdomains': detailed_features.get('num_subdomains', 0),
            'HTTPS': "Yes" if detailed_features.get('is_https') == 1 else "No",
            'Special Chars': sum(v for k, v in detailed_features.items() if k.startswith('count_'))
        }
        
        return jsonify({
            'url': url,
            'result': result,
            'probability': float(probability),
            'risk_score': round(float(probability) * 100, 2),
            'analysis': analysis_breakdown,
            'timestamp': os.times().elapsed # Optional timestamp
        })

    except Exception as e:
        print(f"API Error: {e}")
        return jsonify({'error': str(e)}), 500
