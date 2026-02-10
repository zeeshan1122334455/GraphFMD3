# import csv
# from pathlib import Path
# from datetime import datetime

# ROOT = Path(__file__).resolve().parents[1]
# CSV_PATH = ROOT / "leaderboard" / "leaderboard.csv"
# MD_PATH = ROOT / "leaderboard" / "leaderboard.md"
# HTML_PATH = ROOT / "docs" / "index.html"
# def read_rows():
#     if not CSV_PATH.exists():
#         return []
#     with CSV_PATH.open("r", encoding="utf-8") as f:
#         reader = csv.DictReader(f)
#         rows = [r for r in reader if (r.get("team") or "").strip()]
#     return rows

# def main():
#     rows = read_rows()
#     def score_key(r):
#         try: return float(r.get("score","-inf"))
#         except: return float("-inf")
#     def ts_key(r):
#         try: return datetime.fromisoformat(r.get("timestamp_utc","").replace("Z","+00:00"))
#         except: return datetime.fromtimestamp(0)

#     rows.sort(key=lambda r: (score_key(r), ts_key(r)), reverse=True)

#     md_lines = ["# Leaderboard\n", "| Rank | Team | Model | Score | Date (UTC) | Notes |\n", "|---:|---|---|---:|---|---|\n"]
#     for i, r in enumerate(rows, start=1):
#         md_lines.append(f"| {i} | {r['team']} | `{r['model']}` | {r['score']} | {r['timestamp_utc']} | {r['notes']} |\n")
#     MD_PATH.write_text("".join(md_lines), encoding="utf-8")
#     HTML_PATH.parent.mkdir(exist_ok=True)
    
#     html_content = f"""
#     <!DOCTYPE html>
#     <html>
#     <head>
#         <title>GraphFMD2 Leaderboard</title>
#         <style>
#             body {{ font-family: sans-serif; margin: 40px; line-height: 1.6; background: #f4f4f9; }}
#             table {{ border-collapse: collapse; width: 100%; background: white; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }}
#             th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }}
#             th {{ background-color: #4CAF50; color: white; }}
#             tr:hover {{ background-color: #f5f5f5; }}
#             h1 {{ color: #333; }}
#         </style>
#     </head>
#     <body>
#         <h1>GraphFMD2 Competition Leaderboard</h1>
#         <p>Last updated: {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC</p>
#         <table>
#             <thead>
#                 <tr><th>Rank</th><th>Team</th><th>Model</th><th>Score</th><th>Timestamp</th></tr>
#             </thead>
#             <tbody>
#                 {''.join([f"<tr><td>{i+1}</td><td>{r['team']}</td><td>{r['model']}</td><td>{r['score']}</td><td>{r['timestamp_utc']}</td></tr>" for i, r in enumerate(rows)])}
#             </tbody>
#         </table>
#     </body>
#     </html>
#     """
#     HTML_PATH.write_text(html_content, encoding="utf-8")

# if __name__ == "__main__":
#     main()


import csv
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "leaderboard" / "leaderboard.csv"
MD_PATH = ROOT / "leaderboard" / "leaderboard.md"
HTML_PATH = ROOT / "docs" / "index.html"

def read_rows():
    if not CSV_PATH.exists():
        return []
    with CSV_PATH.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = [r for r in reader if (r.get("team") or "").strip()]
    return rows

def main():
    rows = read_rows()
    def score_key(r):
        try: 
            return float(r.get("macro_f1", "-inf"))
        except: 
            return float("-inf")
            
    def ts_key(r):
        try: 
            dt_str = r.get("submitted_at", "").replace(" UTC", "")
            return datetime.strptime(dt_str, "%Y-%m-%d %H:%M:%S")
        except: 
            return datetime.fromtimestamp(0)

    rows.sort(key=lambda r: (score_key(r), ts_key(r)), reverse=True)

    md_lines = [
        "# Leaderboard\n", 
        "| Rank | Team | Run ID | Score (Macro F1) | Author | Model | Date (UTC) |\n", 
        "|---:|---|---|---:|---|---|---|\n"
    ]
    for i, r in enumerate(rows, start=1):
        md_lines.append(
            f"| {i} | {r.get('team', 'N/A')} | {r.get('run_id', 'N/A')} | "
            f"**{r.get('macro_f1', '0.0')}** | {r.get('author_type', 'N/A')} | "
            f"`{r.get('model', 'N/A')}` | {r.get('submitted_at', 'N/A')} |\n"
        )
    MD_PATH.write_text("".join(md_lines), encoding="utf-8")

    HTML_PATH.parent.mkdir(exist_ok=True)
    
    table_rows = []
    for i, r in enumerate(rows):
        row_html = (
            f"<tr>"
            f"<td>{i+1}</td>"
            f"<td>{r['team']}</td>"
            f"<td>{r['run_id']}</td>"
            f"<td><strong>{r['macro_f1']}</strong></td>"
            f"<td>{r['author_type']}</td>"
            f"<td>{r['model']}</td>"
            f"<td>{r['submitted_at']}</td>"
            f"</tr>"
        )
        table_rows.append(row_html)

    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>GraphFMD2 Leaderboard</title>
        <style>
            body {{ font-family: sans-serif; margin: 40px; line-height: 1.6; background: #f4f4f9; }}
            table {{ border-collapse: collapse; width: 100%; background: white; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }}
            th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }}
            th {{ background-color: #4CAF50; color: white; }}
            tr:hover {{ background-color: #f5f5f5; }}
            h1 {{ color: #333; }}
            .timestamp {{ color: #666; font-size: 0.9em; }}
        </style>
    </head>
    <body>
        <h1>GraphFMD2 Competition Leaderboard</h1>
        <p class="timestamp">Last updated: {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC</p>
        <table>
            <thead>
                <tr>
                    <th>Rank</th>
                    <th>Team</th>
                    <th>Run ID</th>
                    <th>Score (Macro F1)</th>
                    <th>Author</th>
                    <th>Model</th>
                    <th>Submitted At</th>
                </tr>
            </thead>
            <tbody>
                {''.join(table_rows)}
            </tbody>
        </table>
    </body>
    </html>
    """
    HTML_PATH.write_text(html_content, encoding="utf-8")

if __name__ == "__main__":
    main()