# phase3_ai/02_anomaly_detection.py
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import pickle
import os
from utils import get_engine, log

MODEL_PATH = "./models/isolation_forest.pkl"
SCALER_PATH = "./models/scaler.pkl"

def train_and_detect():
    engine = get_engine()

    # Load sales amounts
    df = pd.read_sql("""
        SELECT order_id, total_amount, item_count
        FROM reconciliation_sales
        WHERE total_amount IS NOT NULL
    """, engine)

    log(f"Loaded {len(df):,} transactions for anomaly detection", "OK")

    # Feature engineering
    features = df[["total_amount", "item_count"]].copy()
    features["amount_per_item"] = (
        features["total_amount"] / features["item_count"].replace(0, 1)
    )

    # Scale features
    scaler = StandardScaler()
    X = scaler.fit_transform(features)

    # Train Isolation Forest
    log("Training Isolation Forest...", "INFO")
    model = IsolationForest(
        n_estimators=200,
        contamination=0.02,   # expect ~2% anomalies
        random_state=42,
        n_jobs=-1
    )
    df["anomaly_score"] = model.fit_predict(X)
    df["anomaly_raw_score"] = model.score_samples(X)

    # Save model for reuse in production
    os.makedirs("./models", exist_ok=True)
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)
    with open(SCALER_PATH, "wb") as f:
        pickle.dump(scaler, f)
    log("Model saved to models/", "OK")

    # -1 = anomaly, 1 = normal
    anomalies = df[df["anomaly_score"] == -1].copy()
    log(f"Anomalies detected: {len(anomalies):,} of {len(df):,} records", "WARN")

    # Calculate stats for context
    mean_amount = df["total_amount"].mean()
    std_amount  = df["total_amount"].std()
    p99_amount  = df["total_amount"].quantile(0.99)

    issues = []
    for _, row in anomalies.iterrows():
        deviation = abs(row["total_amount"] - mean_amount) / std_amount

        if row["total_amount"] > p99_amount:
            severity = "CRITICAL"
            direction = "unusually HIGH"
        elif row["total_amount"] < df["total_amount"].quantile(0.01):
            severity = "HIGH"
            direction = "unusually LOW"
        else:
            severity = "MEDIUM"
            direction = "statistically anomalous"

        issues.append({
            "order_id":         row["order_id"],
            "issue_type":       "ANOMALY_AMOUNT",
            "source_system":    "Sales",
            "target_system":    "ML_Model",
            "sales_amount":     row["total_amount"],
            "finance_amount":   None,
            "difference":       round(row["total_amount"] - mean_amount, 2),
            "pct_difference":   round(deviation * 100, 2),
            "description":      (
                f"Order {row['order_id']} has {direction} amount: "
                f"₹{row['total_amount']:,.2f} "
                f"({deviation:.1f}σ from mean ₹{mean_amount:,.2f}). "
                f"Isolation Forest confidence: {abs(row['anomaly_raw_score']):.3f}"
            ),
            "severity":         severity,
            "confidence_pct":   min(int(abs(row["anomaly_raw_score"]) * 200), 99),
            "phase":            "Phase3"
        })

    df_issues = pd.DataFrame(issues)
    log(f"Anomaly issues created: {len(df_issues):,}", "OK")
    return df_issues


if __name__ == "__main__":
    df = train_and_detect()
    print(df[["order_id", "sales_amount", "severity", "confidence_pct"]].head(10))