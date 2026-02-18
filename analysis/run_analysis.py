import pandas as pd
import sqlite3
from scipy import stats
import json
import os

DB_NAME = "ab_test_logs.db"



def run_analysis():
    if not os.path.exists(DB_NAME):
        print("Database not found.")
        return

    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM predictions", conn)
    conn.close()

    if df.empty:
        print("No data available for analysis.")
        return

    print("\n--- A/B Test Results ---")

    # Model A data
    df_A = df[df['model_variant'] == 'A']
    mean_pred_A = df_A['prediction'].mean()
    mean_latency_A = df_A['latency_ms'].mean()

    print(f"Model A: Mean Prediction = {mean_pred_A:.4f}, Mean Latency = {mean_latency_A:.2f} ms, N = {len(df_A)}")

    # Model B data
    df_B = df[df['model_variant'] == 'B']
    mean_pred_B = df_B['prediction'].mean()
    mean_latency_B = df_B['latency_ms'].mean()

    print(f"Model B: Mean Prediction = {mean_pred_B:.4f}, Mean Latency = {mean_latency_B:.2f} ms, N = {len(df_B)}")

    # Statistical test on latency
    p_value_latency = None
    if len(df_A) > 1 and len(df_B) > 1:
        _, p_value_latency = stats.ttest_ind(
            df_A['latency_ms'],
            df_B['latency_ms'],
            equal_var=False
        )
        print(f"Latency T-test p-value = {p_value_latency:.4f}")
    else:
        print("Not enough data for statistical test.")

    # Save results
    results = {
        "model_A": {
            "mean_prediction": float(mean_pred_A),
            "mean_latency": float(mean_latency_A),
            "N": int(len(df_A))
        },
        "model_B": {
            "mean_prediction": float(mean_pred_B),
            "mean_latency": float(mean_latency_B),
            "N": int(len(df_B))
        },
        "p_value_latency": float(p_value_latency) if p_value_latency else None
    }

    with open("analysis/results.json", "w") as f:
        json.dump(results, f, indent=4)

    print("\nAnalysis complete. Results saved to analysis/results.json")

if __name__ == "__main__":
    run_analysis()
