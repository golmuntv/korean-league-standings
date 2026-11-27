"""Compare competitive balance across Korean leagues using the CSV snapshot.

For each league's main table, prints the standard deviation of winning
percentage (ties and draws count as half a win) and the Noll-Scully ratio:
the actual standard deviation divided by the "ideal" standard deviation
0.5 / sqrt(games), which is what pure coin-flip results would give.
A ratio near 1 means a very even league; higher means less balance.

    python competitive_balance.py ../data/korean_league_standings_2026-11-26.csv
"""
import csv
import math
import statistics
import sys
from collections import defaultdict

MAIN_STAGE = {"Regular season"}  # K League 1 also has Final A / Final B tables; use the regular season

path = sys.argv[1] if len(sys.argv) > 1 else "../data/korean_league_standings_2026-11-26.csv"
tables = defaultdict(list)
with open(path, encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        if row["stage"] in MAIN_STAGE:
            tables[(row["league_name"], row["sport"], row["season"])].append(row)

print(f"{'League':<16}{'Sport':<12}{'Teams':>6}{'Avg GP':>8}{'SD win%':>9}{'Noll-Scully':>13}")
for (name, sport, season), rows in tables.items():
    pcts, games = [], []
    for r in rows:
        gp = int(r["played"])
        half = int(r["drawn"] or 0) + int(r["ties"] or 0)
        if gp == 0:
            continue
        pcts.append((int(r["won"]) + 0.5 * half) / gp)
        games.append(gp)
    sd = statistics.pstdev(pcts)
    avg_gp = statistics.mean(games)
    ideal = 0.5 / math.sqrt(avg_gp)
    print(f"{name:<16}{sport:<12}{len(pcts):>6}{avg_gp:>8.1f}{sd:>9.3f}{sd / ideal:>13.2f}")

print("\nNote: KBO is a finished season; the other leagues were in progress on the snapshot date.")
