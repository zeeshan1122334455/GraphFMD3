import csv
from pathlib import Path
from datetime import datetime
import sys
team, model, score = sys.argv[1], sys.argv[2], sys.argv[3]

CSV_PATH = Path("leaderboard/leaderboard.csv")
CSV_PATH.parent.mkdir(exist_ok=True)

exists = CSV_PATH.exists()

with CSV_PATH.open("a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    if not exists:
        writer.writerow(["team", "model", "score", "timestamp_utc", "notes"])
    
    writer.writerow([
        team,
        model,
        score,
        datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
        "Latest Submission"
    ])
print(f"leaderboard updated {team}-{score}")
