# 💵 GraphFMD: Graph-based Financial Misconduct Detection

**GraphFMD** is a benchmark competition for detecting illicit transactions on the Bitcoin network. Using Graph Neural Networks (GNNs) and the **Elliptic Dataset**, participants must identify fraudulent activity within a complex transaction graph.

This repository is designed for **Human vs. LLM** evaluation studies, where participants submit predictions only, ensuring a safe and reproducible competition environment.

---

## 1. Task Overview

* **Task:** Binary Node Classification (Licit vs. Illicit).
* **Domain:** Cryptocurrency (Bitcoin) Forensics.
* **Target:** Predict the probability that a transaction is **Illicit (Class 1)**.
* **Metric:** **F1-Score** (calculated specifically on the Illicit class).

### The Data
* **Nodes:** Bitcoin transactions.
* **Edges:** The flow of BTC between transactions.
* **Features:** 165 local and aggregate features (masked for privacy).

---

## 2. Repository Structure

```text
.
├── data/
│   ├── public/            
│   │   ├── train_nodes.csv
│   │   ├── train_labels.csv
│   │   ├── test_nodes.csv
│   │   └── edgelist.csv
├── competition/
│   ├── baseline.py         # Starter GCN model
│   ├── evaluate.py         # Scoring logic
│   ├── metrics.py          # F1-Score calculation
│   └── update_leaderboard.py
├── submissions/            # Submission directory
│   └── participant1
│   │  └── predictions.csv
├── leaderboard/            # CSV/Markdown rankings
└── docs/                   # Interactive Leaderboard
```

## 3. Submission Format
To enter the competition, you must submit a CSV file named exactly prediction.csv inside the submissions/ folder.

submissions/prediction.csv

📊 3. Submission Format
To enter the competition, you must submit a CSV file named exactly prediction.csv inside the submissions/ folder.
```csv
submissions/participant1/prediction.csv
id,y_pred
6418,1
7952,2
.....
.....
```
id: Transaction ID (must match test_nodes.csv).

y_pred: The predicted class label:

- 1: Illicit (Fraudulent)
- 2: Licit (Legal)


## Difficulty level:
- Temporal Shifiting: Time-based split (Train: 1–34, Test: 35+)
- Artificial Class Imbalance: Preserving 100% of illicit nodes while sampling only 50% of licit nodes.
- High Sparsity: Removed 50% of licit nodes and 100% unknowns to make the make the graph structure significantly more sparse.



