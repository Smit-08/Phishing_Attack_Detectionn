import pandas as pd
import xgboost as xgb
import joblib
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from ml.feature_extractor import URLFeatureExtractor
import os

def train_model():
    # 1. Load Data
    data_path = 'data/enriched_dataset.csv'
    if not os.path.exists(data_path):
        print("Data file not found!")
        return

    df = pd.read_csv(data_path)
    X_urls = df['url'].values
    y = df['label'].values

    # 2. Extract Features
    extractor = URLFeatureExtractor()
    X = []
    print("Extracting features...")
    for url in X_urls:
        features = extractor.extract_features(url)
        X.append(features)
    
    # 3. Split Data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 4. Train Model
    print("Training XGBoost model...")
    model = xgb.XGBClassifier(use_label_encoder=False, eval_metric='logloss')
    model.fit(X_train, y_train)

    # 5. Evaluate
    y_pred = model.predict(X_test)
    print("Accuracy:", accuracy_score(y_test, y_pred))
    print(classification_report(y_test, y_pred))

    # 6. Save Model
    os.makedirs('models', exist_ok=True)
    joblib.dump(model, 'models/phishing_model.pkl')
    print("Model saved to models/phishing_model.pkl")

if __name__ == "__main__":
    train_model()
