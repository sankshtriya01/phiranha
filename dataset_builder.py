import feature_extractor as fe
import csv
import os

# Label convention: 1 = legitimate, 0 = phishing

FILENAME = "dataset.csv"

FIELDNAMES = [
    "url_length",
    "dot_count",
    "dash_count",
    "https",
    "has_ip",
    "suspicious_words",
    "slash_count",
    "digit_count",
    "suspicious_tld",
    "uses_shortener",
    "brand_name_count",
    "label"
]

def add_url_to_dataset(url, label):
    if label not in (0, 1):
        return False

    features = fe.extract_features(url)
    features["label"] = label

    file_exists = os.path.isfile(FILENAME)

    with open(FILENAME, mode="a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)

        if not file_exists:
            writer.writeheader()

        writer.writerow(features)

    return True

def add_url_interactively():
    url = input("Enter your URL: ")
    label_input = input("Enter label (1 = legitimate, 0 = phishing): ")

    if label_input not in ("0", "1"):
        print("Enter a valid label.")
        return

    label = int(label_input)
    success = add_url_to_dataset(url, label)

    if success:
        print("Saved!")
    else:
        print("Failed to save. Invalid label.")

if __name__ == "__main__":
    add_url_interactively()
