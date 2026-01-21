import pandas as pd
import random
import string

def generate_legitimate_urls(n=5000):
    tlds = ['.com', '.org', '.net', '.edu', '.gov', '.io', '.co']
    common_domains = ['google', 'facebook', 'amazon', 'wikipedia', 'twitter', 'linkedin', 'instagram', 'apple', 'microsoft', 'netflix', 'adobe', 'wordpress', 'blogspot', 'tumblr', 'quora', 'stackoverflow', 'github', 'medium', 'dropbox', 'paypal']
    
    urls = []
    for _ in range(n):
        domain = random.choice(common_domains)
        tld = random.choice(tlds)
        
        # 80% simple domain, 20% with subdomains/paths
        if random.random() < 0.8:
             url = f"https://www.{domain}{tld}"
        else:
            sub = ''.join(random.choices(string.ascii_lowercase, k=random.randint(3, 8)))
            path = ''.join(random.choices(string.ascii_lowercase + '/', k=random.randint(5, 15)))
            url = f"https://{sub}.{domain}{tld}/{path}"
            
        urls.append(url)
    return urls

def generate_phishing_urls(n=5000):
    suspicious_words = ['secure', 'login', 'account', 'verify', 'update', 'billing', 'support', 'alert', 'confirm', 'banking', 'signin', 'wallet', 'free', 'gift', 'bonus']
    tlds = ['.xyz', '.club', '.online', '.top', '.site', '.info', '.net']
    
    urls = []
    for _ in range(n):
        # Technique 1: IP address
        if random.random() < 0.1:
            ip = ".".join(map(str, (random.randint(0, 255) for _ in range(4))))
            url = f"http://{ip}/login"
            urls.append(url)
            continue
            
        # Technique 2: Long subdomains with target keywords
        target = random.choice(['paypal', 'google', 'apple', 'facebook', 'bankofamerica'])
        word = random.choice(suspicious_words)
        tld = random.choice(tlds)
        
        rand_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=5))
        
        structure = random.choice([
            f"http://{target}-{word}.{rand_str}{tld}",          # hyphenated
            f"http://{target}.{word}.{rand_str}{tld}",          # subdomain
            f"http://{rand_str}{tld}/{target}/{word}",          # path based
            f"http://{word}-{target}.com-{rand_str}{tld}",      # complex
            f"https://{target}-verify-account.{rand_str}{tld}"  # looks like https
        ])
        
        # Technique 3: Add special chars
        if random.random() < 0.3:
            structure += f"?token={rand_str}&id=123"
            
        urls.append(structure)
    return urls

if __name__ == "__main__":
    print("Generating dataset...")
    legit = generate_legitimate_urls(5000)
    phishing = generate_phishing_urls(5000)
    
    data = []
    for url in legit:
        data.append({'url': url, 'label': 0})
    for url in phishing:
        data.append({'url': url, 'label': 1})
        
    df = pd.DataFrame(data)
    # Shuffle
    df = df.sample(frac=1).reset_index(drop=True)
    
    output_path = 'data/enriched_dataset.csv'
    df.to_csv(output_path, index=False)
    print(f"Saved {len(df)} samples to {output_path}")
