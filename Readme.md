Phishing Website Detection System

A machine learning-powered application that detects whether a given URL is **legitimate** or a **phishing** website using URL-based features.

Features

- Extracts features like:
  - Presence of IP address
  - Use of `@` symbol
  - URL length
  - Number of dots
  - HTTPS presence
  - Suspicious keywords
- Trained with real phishing and legitimate URLs
- Streamlit-based web interface
- Instant predictions with clear results

 Project Structure

phishing-website-detector

phishing_app.py      - Main Streamlit app
phishing_model.pkl   - Trained ML model
feature_extractor.py - Feature extraction logic
phishing_dataset.csv - Dataset (used for training)
train_model.py       - Script to train the model
README.md            - Project documentation

 Requirements

 - Python 3.8+
 - Install dependencies:

 Train the Model

python train_model.py

It will generate a phishing_model.pkl file.

Run the App Locally

streamlit run phishing_app.py


Deploy on Streamlit Cloud

Push this project folder to GitHub.

Go to streamlit.io/cloud and connect your GitHub repo.

Set the main file to phishing_app.py.

Click Deploy.

Example URLs to Test
Legitimate:

https://www.google.com

https://www.amazon.in

Phishing:

http://198.51.100.0/login.php

http://secure-update-verify.com/account

Author
Dharmesh S – BSc IT Mini Project
Phishing Website Detector using Machine Learning and Streamlit


