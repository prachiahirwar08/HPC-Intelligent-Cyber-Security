
import time
import joblib
import pandas as pd
import numpy as np
from mpi4py import MPI

# MPI setup
comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

# Load trained model and feature list
model = joblib.load("cyber_model.pkl")
features = joblib.load("model_features.pkl")

# Only Master Process reads dataset
if rank == 0:
    print("Loading network traffic dataset...")

    data = pd.read_csv(
        "dataset/Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv",
        low_memory=False
    )

    data.columns = data.columns.str.strip()

    data.replace(
        [np.inf, -np.inf],
        np.nan,
        inplace=True
    )

    data.dropna(subset=features, inplace=True)

    X = data[features].astype("float32").to_numpy()

    # Divide records among MPI processes
    chunks = np.array_split(X, size)

    print(f"Total Records: {len(X)}")
    print(f"MPI Processes: {size}")

else:
    chunks = None

# Send each process its own data chunk
local_data = comm.scatter(chunks, root=0)

# Wait until all processes receive their data
comm.Barrier()

# Start parallel prediction timing
start_time = time.time()

# Each process predicts its own chunk
local_predictions = model.predict(local_data)

local_attacks = int(np.sum(local_predictions == 1))
local_benign = int(np.sum(local_predictions == 0))

local_time = time.time() - start_time

# Combine results from all processes
total_attacks = comm.reduce(
    local_attacks,
    op=MPI.SUM,
    root=0
)

total_benign = comm.reduce(
    local_benign,
    op=MPI.SUM,
    root=0
)

parallel_time = comm.reduce(
    local_time,
    op=MPI.MAX,
    root=0
)

# Master Process displays final result
if rank == 0:
    print("\n===== MPI PARALLEL ANALYSIS =====")
    print(f"Total Records: {total_attacks + total_benign}")
    print(f"Detected Attacks: {total_attacks}")
    print(f"Normal Traffic: {total_benign}")
    print(f"MPI Processes: {size}")
    print(f"Parallel Prediction Time: {parallel_time:.4f} seconds")
