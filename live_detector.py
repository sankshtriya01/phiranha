import joblib
import pandas as pd
import feature_extractor as fe

MODEL_FILE = "url_model.pkl"
FEATURE_FILE = "url_features.pkl"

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
        indicators.append("IP address used instead of a normal domain")

    if features["suspicious_tld"] == 1:
        indicators.append("Suspicious TLD detected")

    if features["uses_shortener"] == 1:
        indicators.append("URL shortener detected")

    if features["brand_name_count"] > 0:
        indicators.append(
            f"Known brand name detected ({features['brand_name_count']} occurrence(s))"
        )

    if features["suspicious_words"] > 0:
        indicators.append(
            f"Suspicious word pattern detected ({features['suspicious_words']})"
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


def main():
    url = input("Enter URL: ")

    prediction, probabilities, features = predict_url(url)

    if prediction == 1:
        result = "LEGITIMATE"
    else:
        result = "PHISHING"

    confidence = probabilities[prediction] * 100

    print("\n==============================")
    print("       URL ANALYSIS")
    print("==============================")
    print(f"URL: {url}")
    print(f"Prediction: {result}")
    print(f"Confidence: {confidence:.2f}%")

    indicators = explain_url(features)

    if indicators:
        print("\nDetected indicators:")
        for indicator in indicators:
            print(f"- {indicator}")
    else:
        print("\nNo obvious suspicious indicators detected.")

    print("==============================")


if __name__ == "__main__":
    main()