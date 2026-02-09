import pandas as pd
import sys
import os
from datetime import datetime

def main(team_name, score, model_name="GNN-Baseline", notes=""):
    csv_path = "leaderboard/leaderboard.csv"
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    if not os.path.exists(csv_path):
        df = pd.DataFrame(columns=["timestamp_utc", "team", "model", "score", "notes"])
    else:
        df = pd.read_csv(csv_path)
    df = df[df['team'] != team_name]

    new_row = {
        "timestamp_utc": datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
        "team": team_name,
        "model": model_name,
        "score": round(float(score), 8),
        "notes": notes
    }

    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(csv_path, index=False)
    print(f"Successfully added {team_name} with score {score}")

if __name__ == "__main__":
    if len(sys.argv) >= 3:
        main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv)>3 else "GNN-Baseline")