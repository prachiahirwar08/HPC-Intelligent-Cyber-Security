
import joblib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report

# Load dataset
data = pd.read_csv(
    "dataset/Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv",
    low_memory=False
)

data.columns = data.columns.str.strip()

# Clean dataset
data.replace([np.inf, -np.inf], np.nan, inplace=True)
data.dropna(inplace=True)

# Load model and features
model = joblib.load("cyber_model.pkl")
features = joblib.load("model_features.pkl")

# Prepare input and labels
X = data[features].astype("float32")
y = data["Label"].apply(
    lambda label: 0 if str(label).strip() == "BENIGN" else 1
)

# Use the same test split as model training
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Predict
predictions = model.predict(X_test)

# Calculate confusion matrix
cm = confusion_matrix(y_test, predictions)

print("CONFUSION MATRIX")
print(cm)

print("\nCLASSIFICATION REPORT")
print(classification_report(
    y_test,
    predictions,
    target_names=["Normal Traffic", "Attack Traffic"]
))

# Create heatmap
plt.figure(figsize=(8, 6))

plt.imshow(cm, interpolation="nearest", cmap="Blues")
plt.title("AI Cyber Attack Detection - Confusion Matrix")
plt.colorbar()

plt.xticks([0, 1], ["Normal", "Attack"])
plt.yticks([0, 1], ["Normal", "Attack"])

plt.xlabel("Predicted Label")
plt.ylabel("Actual Label")

for i in range(2):
    for j in range(2):
        plt.text(
            j, i, str(cm[i, j]),
            ha="center",
            va="center",
            fontsize=14
        )

plt.tight_layout()
plt.savefig("confusion_matrix.png", dpi=300)
plt.show()
