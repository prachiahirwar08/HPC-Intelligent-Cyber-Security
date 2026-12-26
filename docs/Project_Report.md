# HPC INTELLIGENT CYBER SECURITY
## AI-Based Cyber Attack Detection Using High Performance Computing

### 1. Introduction

Cyber security is an important area of computer science that focuses on protecting computer systems, networks, and data from unauthorized access and malicious activities.

Network traffic contains large amounts of information. Analyzing this traffic manually is difficult and time-consuming.

This project uses Artificial Intelligence, Machine Learning, and High Performance Computing to identify suspicious network traffic efficiently.

### 2. Problem Statement

Traditional network traffic analysis can become slow when processing large datasets.

The objective is to develop a system that:
- Identifies malicious network traffic.
- Classifies traffic as normal or attack.
- Uses MPI parallel processing to distribute computation.
- Compares sequential and parallel execution performance.

### 3. Objectives

1. Develop an AI-based cyber attack detection model.
2. Process network traffic using a Random Forest classifier.
3. Implement sequential data analysis.
4. Implement parallel processing using MPI.
5. Compare execution times.
6. Develop a Flask-based web dashboard.
7. Generate downloadable PDF reports.

### 4. Dataset Description

The project uses the CIC-IDS2017 dataset.

Selected dataset:
Friday-WorkingHours-Afternoon-PortScan.

Dataset details:

| Parameter | Value |
|---|---:|
| Original Records | 286,467 |
| Cleaned Records | 286,096 |
| Selected Features | 8 |
| Classes | BENIGN and ATTACK |

### 5. System Architecture

The system follows this workflow:

1. Network traffic dataset is loaded.
2. Data preprocessing removes missing and infinite values.
3. Selected features are extracted.
4. Random Forest model predicts traffic labels.
5. Sequential and MPI-based processing are performed.
6. Results are displayed through a Flask dashboard.
7. PDF reports are generated for analysis.

### 6. Machine Learning Implementation

Algorithm: Random Forest Classifier.

Selected features:
- Destination Port
- Flow Duration
- Total Fwd Packets
- Total Backward Packets
- Total Length of Fwd Packets
- Total Length of Bwd Packets
- Flow Bytes/s
- Flow Packets/s

The model classifies traffic into:
- BENIGN
- ATTACK

Model accuracy: Approximately 99.98%.

###