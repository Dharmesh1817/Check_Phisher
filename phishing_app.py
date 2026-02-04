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

# ---------------- Chrome Extension Section ----------------
st.markdown("---")
st.subheader("🔌 Phisher 2.0 Chrome Extension")

st.write(
    "Enable real-time phishing detection directly in your browser "
    "using our Chrome Extension."
)

st.markdown(
    """
    <a href="https://github.com/Dharmesh1817/phisher-chrome-extension" target="_blank">
        <button style="
            padding:10px 18px;
            font-size:15px;
            background-color:#1f6f43;
            color:white;
            border:none;
            border-radius:6px;
            cursor:pointer;">
            Add Chrome Extension
        </button>
    </a>
    """,
    unsafe_allow_html=True
)

st.caption(
    "Steps: Download ZIP → Chrome → Extensions → Enable Developer Mode → Load Unpacked"
)

