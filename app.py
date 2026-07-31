from PIL import Image
import streamlit as st
import joblib
import pandas as pd
import feature_extractor as fe

MODEL_FILE = "url_model.pkl"
FEATURE_FILE = "url_features.pkl"

# Load trained model and feature order
model = joblib.load(MODEL_FILE)
feature_names = joblib.load(FEATURE_FILE)


def predict_url(url):
    features = fe.extract_features(url)

    feature_values = pd.DataFrame(
        [[features[name] for name in feature_names]],
        columns=feature_names
    )

    prediction = model.predict(feature_values)[0]
    probabilities = model.predict_proba(feature_values)[0]

    return prediction, probabilities, features


def explain_url(features):
    indicators = []

    if features["https"] == 0:
        indicators.append("No HTTPS")

    if features["has_ip"] == 1:
        indicators.append(
            "IP address used instead of a normal domain"
        )

    if features["suspicious_tld"] == 1:
        indicators.append("Suspicious TLD detected")

    if features["uses_shortener"] == 1:
        indicators.append("URL shortener detected")

    if features["brand_name_count"] > 0:
        indicators.append(
            f"Known brand name detected "
            f"({features['brand_name_count']} occurrence(s))"
        )

    if features["suspicious_words"] > 0:
        indicators.append(
            f"Suspicious word pattern detected "
            f"({features['suspicious_words']})"
        )

    if features["dash_count"] > 0:
        indicators.append(
            f"Hyphen detected ({features['dash_count']})"
        )

    if features["digit_count"] > 0:
        indicators.append(
            f"Digits detected in URL ({features['digit_count']})"
        )

    return indicators


# --------------------------------------------------
# Page configuration
# --------------------------------------------------
logo = Image.open("images.png")

st.set_page_config(
    page_title="PHIRANHA - Phishing URL Detector",
    page_icon=logo,
    layout="centered"
)



col1, col2 = st.columns([1, 6])
with col1:
    st.image(logo, width=60)
with col2:
    st.title("Phishing URL Detector")

st.write(
    "Machine-learning based detection using URL characteristics."
)

st.divider()


# --------------------------------------------------
# URL input
# --------------------------------------------------

url = st.text_input(
    "Enter URL",
    placeholder="https://example.com"
)

analyze = st.button(
    "🔍 Analyze URL",
    use_container_width=True
)


# --------------------------------------------------
# Analysis
# --------------------------------------------------

if analyze:

    if not url.strip():
        st.warning("Please enter a URL.")

    else:

        try:
            prediction, probabilities, features = predict_url(url)

            # Model classes correspond to probabilities
            class_probabilities = dict(
                zip(model.classes_, probabilities)
            )

            phishing_probability = (
                    class_probabilities.get(0, 0) * 100
            )

            legitimate_probability = (
                    class_probabilities.get(1, 0) * 100
            )

            confidence = probabilities[prediction] * 100

            indicators = explain_url(features)

            st.divider()

            # --------------------------------------------------
            # Prediction
            # --------------------------------------------------

            if prediction == 1:
                st.success("### ✅ LEGITIMATE")
            else:
                st.error("### 🚨 PHISHING")

            st.metric(
                "Prediction Confidence",
                f"{confidence:.2f}%"
            )

            # --------------------------------------------------
            # Probability breakdown
            # --------------------------------------------------

            st.subheader("Prediction Probability")

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "🚨 Phishing",
                    f"{phishing_probability:.2f}%"
                )

            with col2:
                st.metric(
                    "✅ Legitimate",
                    f"{legitimate_probability:.2f}%"
                )

            st.progress(
                int(phishing_probability),
                text=f"Phishing probability: {phishing_probability:.2f}%"
            )

            # --------------------------------------------------
            # Indicators
            # --------------------------------------------------

            st.subheader("Detected URL Indicators")

            if indicators:
                for indicator in indicators:
                    st.write(f"• {indicator}")
            else:
                st.write(
                    "No obvious suspicious indicators detected."
                )

            # --------------------------------------------------
            # Extracted features
            # --------------------------------------------------

            with st.expander("View extracted features"):
                st.json(features)

        except Exception as e:
            st.error(f"Unable to analyze URL: {e}")


# --------------------------------------------------
# How it works
# --------------------------------------------------

st.divider()

st.subheader("🧠 How It Works")

st.markdown("""
1. **URL Input**  
   The user enters a URL into the detector.

2. **Feature Extraction**  
   The system analyzes characteristics such as URL length,
   dots, hyphens, HTTPS usage, suspicious words, suspicious
   TLDs, URL shorteners, and brand names.

3. **Machine Learning**  
   The extracted features are passed to a trained
   **Logistic Regression** model.

4. **Prediction**  
   The model predicts whether the URL is **legitimate (1)**
   or **phishing (0)**.

5. **Probability Analysis**  
   The model provides probabilities for both classes,
   allowing us to display the confidence of the prediction.

6. **Security Indicators**  
   The detector displays suspicious characteristics found
   in the URL to make the prediction easier to understand.
""")

st.caption(
    "This system analyzes URL characteristics and does not visit or execute the URL."
)