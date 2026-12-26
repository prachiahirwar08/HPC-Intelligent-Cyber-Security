import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

print("Loading CIC-IDS2017 Dataset...")

file_path = "dataset/Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv"

data = pd.read_csv(file_path, low_memory=False)

data.columns = data.columns.str.strip()

print("Dataset Shape:", data.shape)

features = [
    "Destination Port",
    "Flow Duration",
    "Total Fwd Packets",
    "Total Backward Packets",
    "Total Length of Fwd Packets",
    "Total Length of Bwd Packets",
    "Flow Bytes/s",
    "Flow Packets/s"
]

data.replace([float("inf"), float("-inf")], float("nan"), inplace=True)

data.dropna(subset=features + ["Label"], inplace=True)

X = data[features].astype("float32")

y = data["Label"].str.strip().apply(
    lambda label: 0 if label == "BENIGN" else 1
)

print("Benign:", (y == 0).sum())
print("Attack:", (y == 1).sum())

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training Random Forest...")

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)
precision = precision_score(y_test, predictions)
recall = recall_score(y_test, predictions)
f1 = f1_score(y_test, predictions)

cm = confusion_matrix(y_test, predictions)

print("\nMODEL EVALUATION")
print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)
print("F1 Score:", f1)

print("\nConfusion Matrix:")
print(cm)

print("\nClassification Report:")
print(classification_report(y_test, predictions))

joblib.dump(model, "cyber_model.pkl")
joblib.dump(features, "model_features.pkl")

print("\nModel Saved Successfully!")