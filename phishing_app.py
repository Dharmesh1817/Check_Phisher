import streamlit as st
import joblib
import re
import pandas as pd

from feature_extractor import extract_features


# Load the trained model
model = joblib.load("phishing_model.pkl")

st.title("🔐 Phishing Website Detector")

# Feature extraction function
def extract_features(url):
    features = {}
    features['has_ip'] = 1 if re.search(r'(\d{1,3}\.){3}\d{1,3}', url) else 0
    features['has_at'] = 1 if '@' in url else 0
    features['url_length'] = len(url)
    features['count_dots'] = url.count('.')
    features['has_https'] = 1 if url.startswith("https") else 0
    suspicious_words = ['login', 'update', 'secure', 'account', 'banking', 'verify']
    features['has_suspicious_words'] = 1 if any(word in url.lower() for word in suspicious_words) else 0
    return pd.DataFrame([features])

# User input
url = st.text_input("Enter a URL to check:")
if st.button("Predict"):
    if url:
        features_df = extract_features(url)
        prediction = model.predict(features_df)[0]
        result = "🚨 Phishing Website" if prediction == 1 else "✅ Legitimate Website"
        st.subheader("Result:")
        
        if prediction == 0:
            st.success(result)
        else:
            st.error(result)
    else:
        st.warning("Please enter a URL.")

