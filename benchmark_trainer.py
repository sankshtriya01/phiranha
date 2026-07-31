import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
)

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------
DATA_PATH = "real_dataset/PhiUSIIL_Phishing_URL_Dataset.csv"   # adjust path as needed
LABEL_COL = "label"                                # adjust if your CSV uses a different name
RANDOM_STATE = 42
TEST_SIZE = 0.2

# PhiUSIIL convention: 0 = phishing, 1 = legitimate.
# Phishing is the class we care about catching, so it's our positive class
# for precision/recall/F1.
POS_LABEL = 0

DROP_COLS = ["URL", "Domain", "Title", "FILENAME", "TLD"]


def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    print(f"Loaded dataset: {df.shape[0]} rows, {df.shape[1]} columns")
    return df


def select_features(df: pd.DataFrame, label_col: str, drop_cols: list[str]):
    existing_drops = [c for c in drop_cols if c in df.columns]
    df = df.drop(columns=existing_drops)

    if label_col not in df.columns:
        raise ValueError(f"Label column '{label_col}' not found in dataset columns: {df.columns.tolist()}")

    y = df[label_col]
    X = df.drop(columns=[label_col])
    X = X.select_dtypes(include=["number"])

    print(f"Dropped columns: {existing_drops}")
    print(f"Using {X.shape[1]} numeric features: {X.columns.tolist()}")

    return X, y


def train_and_evaluate(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE, stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=200,
        random_state=RANDOM_STATE,
        n_jobs=-1,
    )


    model.fit(X_train, y_train)

    joblib.dump(model, "benchmark_model.pkl")
    joblib.dump(X.columns.tolist(), "benchmark_features.pkl")

    print("\nSaved model to benchmark_model.pkl")
    print("Saved feature list to benchmark_features.pkl")

    y_pred = model.predict(X_test)

    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred, pos_label=POS_LABEL)
    rec = recall_score(y_test, y_pred, pos_label=POS_LABEL)
    f1 = f1_score(y_test, y_pred, pos_label=POS_LABEL)
    cm = confusion_matrix(y_test, y_pred)

    print("\n=== Benchmark Results (Random Forest on PhiUSIIL features) ===")
    print(f"Accuracy:  {acc:.4f}")
    print(f"Precision (phishing=0): {prec:.4f}")
    print(f"Recall (phishing=0):    {rec:.4f}")
    print(f"F1 (phishing=0):        {f1:.4f}")
    print("\nConfusion Matrix:")
    print(cm)
    print("\nFull classification report (both classes):")
    print(classification_report(y_test, y_pred))

    return model, {
        "accuracy": acc,
        "precision": prec,
        "recall": rec,
        "f1": f1,
        "confusion_matrix": cm,
    }


def main():
    df = load_data(DATA_PATH)
    X, y = select_features(df, LABEL_COL, DROP_COLS)
    model, metrics = train_and_evaluate(X, y)
    return model, metrics


if __name__ == "__main__":
    main()