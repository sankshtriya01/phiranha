import joblib

# load both saved files
model = joblib.load("benchmark_model.pkl")
features = joblib.load("benchmark_features.pkl")

# print model
print("Model loaded:")
print(model)

# print feature count
print(f"\nNumber of features: {len(features)}")

# print feature names
print("\nFeatures:")
print(features)