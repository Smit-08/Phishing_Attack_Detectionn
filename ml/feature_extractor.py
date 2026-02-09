import re
from urllib.parse import urlparse
import socket
import ipaddress
import math
from collections import Counter

class URLFeatureExtractor:
    def __init__(self):
        # Lexical features to extract
        self.special_chars = ['@', '?', '-', '=', '.', '#', '%', '+', '$', '!', '*', ',', '//']
        self.suspicious_keywords = [
            'login', 'verify', 'account', 'secure', 'update', 'banking', 
            'signin', 'wallet', 'confirm', 'billing', 'support', 'alert', 
            'paypal', 'google', 'amazon', 'apple', 'microsoft', 'netflix'
        ]

    def get_entropy(self, text):
        """Calculate Shannon entropy to detect algorithmically generated domains."""
        if not text:
            return 0
        counter = Counter(text)
        length = len(text)
        entropy = -sum((count / length) * math.log2(count / length) for count in counter.values())
        return entropy

    def is_ip_address(self, domain):
        try:
            # Handle potential port numbers
            base_domain = domain.split(':')[0]
            ipaddress.ip_address(base_domain)
            return 1
        except ValueError:
            return 0

    def extract_features(self, url):
        """Extracts a dictionary of features from a URL."""
        features = {}
        try:
            parsed_url = urlparse(url)
            domain = parsed_url.netloc
            path = parsed_url.path
            
            # Basic Lexical Features
            features['url_length'] = len(url)
            features['domain_length'] = len(domain)
            
            # Special Character Counts
            for char in self.special_chars:
                features[f'count_{char}'] = url.count(char)
            
            # IP Address and Security
            features['has_ip'] = self.is_ip_address(domain)
            features['is_https'] = 1 if parsed_url.scheme == 'https' else 0
            
            # Component Counts
            features['digit_count'] = sum(c.isdigit() for c in url)
            features['letter_count'] = sum(c.isalpha() for c in url)
            features['dir_count'] = path.count('/')
            features['num_parameters'] = len(parsed_url.query.split('&')) if parsed_url.query else 0
            features['num_subdomains'] = domain.count('.')
            
            # Content Features (Lexical)
            features['entropy'] = self.get_entropy(url)
            
            # Keyword Presence (Binary and Count)
            keyword_score = 0
            for word in self.suspicious_keywords:
                if word in url.lower():
                    keyword_score += 1
            features['keyword_score'] = keyword_score
            
            return features
            
        except Exception as e:
            print(f"Error extracting features: {e}")
            return None

    def get_feature_vector(self, url):
        """Returns features in a fixed-order list for model prediction."""
        features = self.extract_features(url)
        if not features:
            return [0] * 25 # Fallback vector size
            
        # Define exact order for XGBoost
        feature_order = [
            'url_length', 'domain_length', 'has_ip', 'is_https', 
            'digit_count', 'letter_count', 'dir_count', 'num_parameters', 
            'num_subdomains', 'entropy', 'keyword_score'
        ]
        # Add special char counts in order
        for char in self.special_chars:
            feature_order.append(f'count_{char}')
            
        return [features.get(key, 0) for key in feature_order]

if __name__ == "__main__":
    extractor = URLFeatureExtractor()
    test_url = "https://secure-login.paypal.com/verify?id=123"
    features = extractor.extract_features(test_url)
    print(f"Detailed Features: {features}")
    print(f"Feature Vector: {extractor.get_feature_vector(test_url)}")
