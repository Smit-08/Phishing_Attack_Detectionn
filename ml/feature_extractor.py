import re
from urllib.parse import urlparse
import socket
import ipaddress

class URLFeatureExtractor:
    def __init__(self):
        self.special_chars = ['@', '?', '-', '=', '.', '#', '%', '+', '$', '!', '*', ',', '//']

    def is_ip_address(self, domain):
        try:
            ipaddress.ip_address(domain)
            return 1
        except ValueError:
            return 0

    def extract_features(self, url):
        features = {}
        try:
            parsed_url = urlparse(url)
            domain = parsed_url.netloc
            path = parsed_url.path
            
            # 1. URL Length
            features['url_length'] = len(url)
            
            # 2. Domain Length
            features['domain_length'] = len(domain)
            
            # 3. Count of Special Characters
            for char in self.special_chars:
                features[f'count_{char}'] = url.count(char)
                
            # 4. Has IP Address
            features['has_ip'] = self.is_ip_address(domain)
            
            # 5. Is HTTPS
            features['is_https'] = 1 if parsed_url.scheme == 'https' else 0
            
            # 6. Digit Count
            features['digit_count'] = sum(c.isdigit() for c in url)
            
            # 7. Letter Count
            features['letter_count'] = sum(c.isalpha() for c in url)
            
            # 8. Directory Count
            features['dir_count'] = path.count('/')
            
            # Return as list for model prediction (ensure verified order)
            feature_vector = [
                features['url_length'],
                features['domain_length'],
                features['count_@'],
                features['count_?'],
                features['count_-'],
                features['count_='],
                features['count_.'],
                features['count_#'],
                features['count_%'],
                features['count_+'],
                features['count_$'],
                features['count_!'],
                features['count_*'],
                features['count_,'],
                features['count_//'],
                features['has_ip'],
                features['is_https'],
                features['digit_count'],
                features['letter_count'],
                features['dir_count']
            ]
            
            return feature_vector
            
        except Exception as e:
            print(f"Error extracting features: {e}")
            return [0] * 20 # Return zero vector on error

if __name__ == "__main__":
    extractor = URLFeatureExtractor()
    test_url = "https://www.google.com/search?q=phishing"
    print(f"Features for {test_url}: {extractor.extract_features(test_url)}")
