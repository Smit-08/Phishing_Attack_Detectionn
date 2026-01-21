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
        # Extract features
        features = extractor.extract_features(url)
        # Reshape for model (1 sample)
        features_array = np.array(features).reshape(1, -1)
        
        # Predict
        prediction = model.predict(features_array)[0]
        probability = model.predict_proba(features_array)[0][1] # Probability of class 1 (Phishing)
        
        result = "Phishing" if prediction == 1 else "Legitimate"
        
        return jsonify({
            'url': url,
            'result': result,
            'probability': float(probability),
            'risk_score': round(float(probability) * 100, 2)
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500
