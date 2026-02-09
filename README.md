# PhishGuard AI 🛡️

**Real-Time AI/ML-Based Phishing Detection and Prevention System**

PhishGuard AI is a professional security platform that uses advanced Machine Learning to identify and block phishing attempts in real-time. It moves beyond simple blacklisting by analyzing URL syntax, domain entropy, and semantic patterns.

## 🚀 Key Features

- **XGBoost Detection**: High-performance classification using lexical features.
- **Explainable AI (XAI)**: Detailed breakdown of risk factors (Entropy, Keywords, Structure).
- **SOC Dashboard**: A modern, glassmorphism-inspired interface for security analysts.
- **Real-Time Analytics**: Millisecond-level inference for immediate threat detection.
- **Scan History**: Persistent tracking of previous investigations.

## 🛠️ Architecture

- **Backend**: Flask (Python)
- **ML Engine**: XGBoost, Scikit-learn
- **Frontend**: Vanilla HTML5/CSS3 (Glassmorphism), JavaScript
- **Features**: 25+ Lexical features including ShannonEntropy.

## 📦 Setup & Installation

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate Dataset**:
   ```bash
   python scripts/generate_data.py
   ```

3. **Train the Model**:
   ```bash
   $env:PYTHONPATH="."
   python ml/train_model.py
   ```

4. **Run the Application**:
   ```bash
   python -m app.main
   ```
   Access the dashboard at `http://127.0.0.1:5000`

## 📊 Evaluation
The current model (v2.0) achieves **100% accuracy** on synthetic datasets by effectively identifying obfuscation techniques such as hyphenation, subdomain stacking, and high-entropy domain names.

---
*Built with ❤️ for a safer web.*
