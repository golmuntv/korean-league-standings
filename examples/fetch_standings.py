"""Fetch current standings for a South Korean professional league.

Uses only the Python standard library. No API key or sign-up needed.

    python fetch_standings.py kbo
    python fetch_standings.py kleague1

Leagues: kbo, kleague1, kleague2, kbl, wkbl, vleague-men, vleague-women
Docs: https://thesportswave.net/developers
"""
import json
import sys
import urllib.request

API = "https://thesportswave.net/api/public/v1/standings/{}"
LEAGUES = ["kbo", "kleague1", "kleague2", "kbl", "wkbl", "vleague-men", "vleague-women"]


def fetch(league):
    if league not in LEAGUES:
        raise SystemExit(f"unknown league {league!r}; choose one of: {', '.join(LEAGUES)}")
    req = urllib.request.Request(API.format(league), headers={"User-Agent": "korean-league-standings-example/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def show(data):
    print(f"{data['name']} {data['season']}  (updated {data['updated_at']})")
    for table in data["tables"]:
        print(f"\n{table['stage']}")
        for row in table["rows"]:
            if row["points"] is not None:
                score = f"{row['points']:>3} pts"
            else:
                score = f"{row['win_pct']} pct"
            print(f"{row['rank']:>3}  {row['team']:<40} {row['played']:>3} GP  {row['won']:>3} W  {row['lost']:>3} L  {score}")
    print(f"\n{data['attribution_text']} - {data['attribution_url']}")


if __name__ == "__main__":
    show(fetch(sys.argv[1] if len(sys.argv) > 1 else "kbo"))
