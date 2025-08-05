import re
import pandas as pd
from urllib.parse import urlparse

def extract_features(url):
    features = {
        'has_ip': has_ip(url),
        'has_at': has_at(url),
        'url_length': url_length(url),
        'count_dots': count_dots(url),
        'has_https': has_https(url),
        'has_suspicious_words': has_suspicious_words(url)
    }
    return pd.DataFrame([features])

def has_ip(url):
    return 1 if re.search(r'(\d{1,3}\.){3}\d{1,3}', url) else 0

def has_at(url):
    return 1 if "@" in url else 0

def url_length(url):
    return len(url)

def count_dots(url):
    return url.count(".")

def has_https(url):
    return 1 if urlparse(url).scheme == "https" else 0

def has_suspicious_words(url):
    suspicious_words = ['secure', 'account', 'webscr', 'login', 'signin', 'banking']
    return 1 if any(word in url.lower() for word in suspicious_words) else 0
