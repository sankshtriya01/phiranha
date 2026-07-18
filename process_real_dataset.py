import feature_extractor as fe
import csv
import os
import pandas as pd

# Label convention: 1 = legitimate, 0 = phishing
# (Original PhiUSIIL dataset uses 1 = phishing, 0 = legitimate, so we flip it below)

INPUT_FILENAME = "real_dataset/PhiUSIIL_Phishing_URL_Dataset.csv"
OUTPUT_FILENAME = "processed_dataset.csv"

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

def process_dataset():
    processed_count = 0
    skipped_count = 0

    file_exists = os.path.isfile(OUTPUT_FILENAME)

    with open(INPUT_FILENAME, mode="r", newline="", encoding="utf-8", errors="replace") as infile, \
            open(OUTPUT_FILENAME, mode="w", newline="", encoding="utf-8") as outfile:

        reader = csv.DictReader(infile)
        writer = csv.DictWriter(outfile, fieldnames=FIELDNAMES)

        writer.writeheader()

        for row in reader:
            url = row["URL"]
            raw_label = row["label"]

            if raw_label not in ("0", "1"):
                skipped_count += 1
                continue

            # Flip: original 0 (phishing) -> 1, original 1 (legit) -> 0
            label = int(raw_label)

            features = fe.extract_features(url)
            features["label"] = label

            writer.writerow(features)
            processed_count += 1


    print(f"Done. {processed_count} rows processed, {skipped_count} rows skipped.")
    data = pd.read_csv("processed_dataset.csv")

    print(data.head())
    print(data.shape)
    print(data["label"].value_counts())




if __name__ == "__main__":
    process_dataset()
