import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, precision_score, recall_score, f1_score)

data = pd.read_csv("processed_dataset.csv")


X = data.drop("label", axis=1)
y = data["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    shuffle=True
)

model = LogisticRegression(max_iter=1000)
model.fit(X_train,y_train)

joblib.dump(model, "url_model.pkl")
joblib.dump(X.columns.tolist(), "url_features.pkl")

print("Live URL model saved.")

predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
precision = precision_score(y_test, predictions, pos_label=0)
recall = recall_score(y_test, predictions, pos_label=0)
f1 = f1_score(y_test, predictions, pos_label=0)
cm = confusion_matrix(y_test,predictions, labels=[0, 1])


print("Model trained successfully!")

print("Predictions:\n", predictions)
print("Actual labels:\n", list(y_test))
print("Accuracy:\n", accuracy)
print("Precision:\n", precision)
print("Recall:\n", recall)
print("F1 Score:\n ", f1)

print("\nConfusion Matrix:")
print(cm)

tn, fp, fn, tp = cm.ravel()
print(f"\nTN: {tn}  FP: {fp}")
print(f"FN: {fn}  TP: {tp}")




feature_names = X.columns

print("\nFeature Weights:")
for feature, weight in zip(feature_names, model.coef_[0]):
    print(f"{feature:20} {weight:.4f}")