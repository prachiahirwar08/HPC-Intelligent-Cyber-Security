import time
import joblib
import pandas as pd
from datetime import datetime

print("=" * 50)
print(" HPC INTELLIGENT CYBER SECURITY")
print(" LIVE AI THREAT DETECTION")
print("=" * 50)

# Load trained AI model
model = joblib.load("cyber_model.pkl")
features = joblib.load("model_features.pkl")

# Dataset path
dataset_path = "dataset/Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv"

print("\nAI Model Loaded Successfully!")
print("Starting Live Traffic Simulation...\n")

total_records = 0
total_attacks = 0
total_benign = 0

# Read traffic in small batches
for chunk in pd.read_csv(dataset_path, chunksize=500):

    chunk.columns = chunk.columns.str.strip()

    # Select model features
    X = chunk[features]

    # Clean invalid values
    X = X.replace([float("inf"), float("-inf")], float("nan"))
    X = X.dropna()

    if len(X) == 0:
        continue

    # AI prediction
    predictions = model.predict(X)

    attacks = sum(predictions == 1)
    benign = sum(predictions == 0)

    total_records += len(predictions)
    total_attacks += attacks
    total_benign += benign

    print("\n" + "-" * 40)
    print("Time:", datetime.now().strftime("%H:%M:%S"))
    print("Traffic Batch:", len(predictions))
    print("Detected ATTACK:", attacks)
    print("Detected BENIGN:", benign)
    print("Total Analyzed:", total_records)
    print("Total Attacks:", total_attacks)
    print("Total Normal:", total_benign)

    time.sleep(1)

print("\nLIVE SIMULATION COMPLETED!")