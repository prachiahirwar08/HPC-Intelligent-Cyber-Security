# HPC Intelligent Cyber Security – AI-Based Cyber Attack Detection

## 1. Project Overview

HPC Intelligent Cyber Security is an AI/ML-based cyber attack detection system that analyzes network traffic and identifies potentially malicious activities.

The project combines Machine Learning, High Performance Computing (HPC), MPI parallel processing, and Flask web development.

## 2. Problem Statement

Cyber attacks generate large amounts of network traffic. Analyzing this traffic efficiently is challenging.

This project uses a Machine Learning model and parallel processing to detect suspicious network traffic and compare sequential and parallel execution performance.

## 3. Technologies Used

- Python
- Machine Learning
- Random Forest Classifier
- Pandas
- NumPy
- MPI (mpi4py)
- Flask
- HTML
- CSS
- JavaScript
- Matplotlib
- ReportLab

## 4. Dataset

Dataset: CIC-IDS2017

Selected dataset: Friday Working Hours – Afternoon PortScan.

- Original records: 286,467
- Cleaned records: 286,096
- Features: 8 selected network traffic features
- Classification: BENIGN and ATTACK

## 5. Machine Learning Model

Algorithm: Random Forest Classifier

The model identifies network traffic as:

- BENIGN (Normal Traffic)
- ATTACK (Suspicious Traffic)

Model Accuracy: Approximately 99.98%

## 6. HPC Implementation

The project implements two processing approaches:

### Sequential Processing
Processes network traffic using a single execution flow.

### MPI Parallel Processing
Divides the dataset among four MPI processes and combines their prediction results.

## 7. Performance Results

| Parameter | Result |
|---|---:|
| Sequential Execution Time | 0.4897 seconds |
| MPI Parallel Execution Time | 0.4098 seconds |
| MPI Processes | 4 |
| Speedup | 1.20x |
| Time Reduction | 16.31% |

## 8. Web Application Features

- Cyber Security Dashboard
- CSV Dataset Upload
- AI-Based Traffic Analysis
- Attack and Normal Traffic Statistics
- Performance Analytics
- PDF Report Download

## 9. Project Structure

```text
HPC-Cyber-Attack-Detection/
│
├── dataset/
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   └── style.css
│
├── train_model.py
├── app.py
├── sequential_analysis.py
├── parallel_analysis.py
├── performance_comparision.py
├── confusion_matrix.py
│
├── cyber_model.pkl
├── model_features.pkl
├── performance_comparison.png
├── confusion_matrix.png
└── README.md
```

## 10. How to Run

Install required libraries:

```bash
pip install pandas numpy scikit-learn flask joblib matplotlib mpi4py reportlab
```

Train the model:

```bash
python train_model.py
```

Run sequential analysis:

```bash
python sequential_analysis.py
```

Run MPI parallel analysis:

```bash
mpiexec -n 4 python parallel_analysis.py
```

Generate performance graph:

```bash
python performance_comparision.py
```

Generate confusion matrix:

```bash
python confusion_matrix.py
```

Start the Flask application:

```bash
python app.py
```

Open in browser:

```text
http://127.0.0.1:5000
```

## 11. Future Scope

- Real-time network traffic monitoring
- Deep Learning-based attack detection
- Multi-class attack classification
- Cloud-based deployment
- Advanced security analytics

## 12. Conclusion

This project demonstrates how Machine Learning and High Performance Computing can be combined to analyze network traffic and detect cyber attacks.

MPI parallel processing provides an opportunity to improve processing performance when analyzing large datasets.
```

learning git step by step