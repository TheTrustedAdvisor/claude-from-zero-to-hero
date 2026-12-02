"""Count pipeline runs and failures in one week's run log.

    python3 scripts/count_runs.py data/pipeline-runs-week-47.csv
"""
import csv
import sys

with open(sys.argv[1], newline="") as f:
    rows = list(csv.DictReader(f))
failed = [r for r in rows if r["status"] == "failed"]
print(f"runs: {len(rows)}")
print(f"failed: {len(failed)}")
for r in failed:
    print(f"  {r['started']}  {r['pipeline']}  {r['error']}")
