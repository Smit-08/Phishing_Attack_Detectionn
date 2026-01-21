from flask import Flask, render_template, request, jsonify
from app.api import api_bp
import os

app = Flask(__name__, template_folder='templates', static_folder='static')

# Register Blueprints
app.register_blueprint(api_bp, url_prefix='/api')

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    # Ensure necessary directories exist
    os.makedirs('models', exist_ok=True)
    app.run(debug=True, port=5000)
