import time
import joblib
import pandas as pd
import threading

from datetime import datetime
from flask import Flask, render_template, jsonify

app = Flask(__name__)

model = joblib.load("cyber_model.pkl")
features = joblib.load("model_features.pkl")

dataset_path = "dataset/Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv"

live_data = {
    "total": 0,
    "attacks": 0,
    "benign": 0,
    "threat": "LOW",
    "time": "--",
    "batch": 0,
    "message": "Initializing AI Detection Engine..."
}

def detect_traffic():

    global live_data

    try:
        for chunk in pd.read_csv(dataset_path, chunksize=500):

            chunk.columns = chunk.columns.str.strip()

            X = chunk[features]

            X = X.replace([float("inf"), float("-inf")], float("nan"))
            X = X.dropna()

            if len(X) == 0:
                continue

            predictions = model.predict(X)

            attacks = int(sum(predictions == 1))
            benign = int(sum(predictions == 0))

            live_data["total"] += len(predictions)
            live_data["attacks"] += attacks
            live_data["benign"] += benign
            live_data["batch"] += 1

            if attacks > 100:
                live_data["threat"] = "HIGH"
            elif attacks > 20:
                live_data["threat"] = "MEDIUM"
            else:
                live_data["threat"] = "LOW"

            live_data["time"] = datetime.now().strftime("%H:%M:%S")
            live_data["message"] = "AI Traffic Analysis Running"

            time.sleep(1)

        live_data["message"] = "Dataset Simulation Completed"

    except Exception as e:
        live_data["message"] = "Error: " + str(e)


@app.route("/")
def dashboard():
    return render_template("live_dashboard.html")


@app.route("/api/live-data")
def api_live_data():
    return jsonify(live_data)


if __name__ == "__main__":

    thread = threading.Thread(target=detect_traffic, daemon=True)
    thread.start()

    app.run(debug=False, port=5001)