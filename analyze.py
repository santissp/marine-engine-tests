import csv
import sqlite3
from pathlib import Path

folder = Path(__file__).resolve().parent
db = sqlite3.connect(":memory:")
db.execute("""
    CREATE TABLE trials (
        design TEXT, trial INTEGER, completed INTEGER, speed REAL
    )
""")

with (folder / "trials.csv").open(newline="") as file:
    for row in csv.DictReader(file):
        completed = int(row["completed"])

        # Don't include incomplete runs in the average speed.
        speed = None
        if completed:
            speed = float(row["distance_m"]) / float(row["time_s"])

        db.execute("INSERT INTO trials VALUES (?, ?, ?, ?)",
                   (row["design"], int(row["trial"]), completed, speed))

results = db.execute((folder / "analysis.sql").read_text())
headers = [col[0] for col in results.description]
rows = results.fetchall()

with (folder / "test_report.csv").open("w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(headers)
    writer.writerows(rows)

for design, trials, finished, rate, speed, speed_range in rows:
    print(f"Design {design}: {finished}/{trials} finished, avg speed = {speed} m/s")

db.close()
