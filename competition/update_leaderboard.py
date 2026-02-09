# import csv
# from pathlib import Path
# from datetime import datetime
# import sys

# team, model, score = sys.argv[1], sys.argv[2], sys.argv[3]

# CSV_PATH = Path("leaderboard/leaderboard.csv")
# CSV_PATH.parent.mkdir(exist_ok=True)

# exists = CSV_PATH.exists()

# with CSV_PATH.open("a", newline="", encoding="utf-8") as f:
#     writer = csv.writer(f)
#     if not exists:
#         writer.writerow(["timestamp_utc", "team", "model", "score", "notes"])
#     writer.writerow([
#         datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
#         team,
#         model,
#         score,
#         ""
#     ])

# print(f"Leaderboard updated for {team} with score {score}")

import csv
from pathlib import Path
from datetime import datetime
import sys

# Get arguments from sys.argv
team, model, score = sys.argv[1], sys.argv[2], sys.argv[3]

CSV_PATH = Path("leaderboard/leaderboard.csv")
CSV_PATH.parent.mkdir(exist_ok=True)

exists = CSV_PATH.exists()

with CSV_PATH.open("a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    if not exists:
        # Corrected Header Order
        writer.writerow(["team", "model", "score", "timestamp_utc", "notes"])
    
    # Corrected Data Order to match header
    writer.writerow([
        team,
        model,
        score,
        datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
        "Latest Submission" # Hardcoded notes as per your example
    ])

print(f"Leaderboard updated for {team} with score {score}")
