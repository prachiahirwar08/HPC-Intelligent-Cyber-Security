import pandas as pd
import joblib
import time

print("Loading AI Model...")
model = joblib.load("cyber_model.pkl")
features = joblib.load("model_features.pkl")

file_path = "dataset/Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv"

print("Loading Network Traffic...")
data = pd.read_csv(file_path, low_memory=False)

data.columns = data.columns.str.strip()

data.replace([float("inf"), float("-inf")], float("nan"), inplace=True)
data.dropna(subset=features, inplace=True)

X = data[features].astype("float32")

print("Starting Sequential Detection...")

start_time = time.time()

predictions = model.predict(X)

end_time = time.time()

attacks = int((predictions == 1).sum())
benign = int((predictions == 0).sum())

execution_time = end_time - start_time

print("\nSEQUENTIAL ANALYSIS RESULTS")
print("Total Records:", len(predictions))
print("Detected Attacks:", attacks)
print("Normal Traffic:", benign)
print("Execution Time:", round(execution_time, 4), "seconds")