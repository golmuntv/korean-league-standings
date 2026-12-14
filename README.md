# Korean League Standings

Open standings data for seven South Korean professional sports leagues, with English and Korean team names.

| League | Sport | API id |
|---|---|---|
| KBO League | Baseball | `kbo` |
| K League 1 | Football | `kleague1` |
| K League 2 | Football | `kleague2` |
| KBL | Basketball (men) | `kbl` |
| WKBL | Basketball (women) | `wkbl` |
| V-League Men | Volleyball | `vleague-men` |
| V-League Women | Volleyball | `vleague-women` |

This repository has three parts:

- **`data/`**: a CSV and JSON snapshot taken on 26 November 2026, licensed CC BY 4.0 and archived on Zenodo with a DOI ([10.5281/zenodo.24557150](https://doi.org/10.5281/zenodo.24557150)).
- **`examples/`**: short Python and R scripts for the free JSON API, which serves the current tables (no key, no sign-up, CORS enabled).
- **`openapi.json`**: an OpenAPI 3.0 description of the API, for Postman, Swagger UI and client generators. The API serves the same file at https://thesportswave.net/api/public/v1/openapi.json.

## Quick start

```bash
curl https://thesportswave.net/api/public/v1/standings/kbo
```

Python (standard library only):

```bash
python examples/fetch_standings.py kleague1
```

R:

```r
library(jsonlite)
kbo <- fromJSON("https://thesportswave.net/api/public/v1/standings/kbo")
kbo$tables$rows[[1]]
```

pandas:

```python
import pandas as pd
df = pd.read_csv("data/korean_league_standings_2026-11-26.csv")
df[df.league == "kbo"][["rank", "team", "won", "lost", "win_pct"]]
```

Full API documentation: https://thesportswave.net/developers

OpenAPI description: [`openapi.json`](openapi.json)

## Snapshot (`data/`)

| League | Season | Tables | Status on 2026-11-26 |
|---|---|---|---|
| KBO League | 2026 | Regular season | Final |
| K League 1 | 2026 | Final A, Final B, Regular season (33 rounds) | Two rounds left |
| K League 2 | 2026 | Regular season | In progress |
| KBL | 2026-27 | Regular season | In progress |
| WKBL | 2026-27 | Regular season | In progress |
| V-League Men | 2026-27 | Regular season | In progress |
| V-League Women | 2026-27 | Regular season | In progress |

CSV columns: `league`, `league_name`, `sport`, `season`, `stage` (table name), `rank`, `team` (English), `team_ko` (Korean), `played`, `won`, `drawn` (football), `ties` (baseball), `lost`, `goals_for`, `goals_against`, `goal_difference`, `points` (football, volleyball), `win_pct` (baseball, basketball), `updated_at_utc`, `source_url` (the league's own table), `attribution_url`.

Columns that do not apply to a sport are empty. The KBO table has no runs scored or allowed.

Ranking rules differ by sport: K League ranks by points (3-1-0), V-League by points (3 for a 3-0 or 3-1 win, 2 for a 3-2 win, 1 for a 2-3 loss), and KBO and basketball by winning percentage.

## Example analysis

`examples/competitive_balance.py` computes the standard deviation of winning percentage and the Noll-Scully ratio for each league from the snapshot:

```
League          Sport        Teams  Avg GP  SD win%  Noll-Scully
KBO League      baseball        10   144.0    0.081         1.95
K League 1      football        12    33.0    0.103         1.18
K League 2      football        17    31.1    0.143         1.59
KBL             basketball      10    15.4    0.153         1.20
WKBL            basketball       6     7.0    0.232         1.23
V-League Men    volleyball       7     6.3    0.221         1.11
V-League Women  volleyball       7     6.3    0.280         1.40
```

Only the KBO season was complete on the snapshot date, so the other ratios are early-season values.

## Source

The standings are compiled by GOLMUN TV from published match results and checked against each league's own table (`source_url`). This is not an official league feed.

Live tables by league: [KBO](https://thesportswave.net/kbo-standings) · [K League](https://thesportswave.net/k-league-standings) · [KBL](https://thesportswave.net/kbl-standings) · [V-League](https://thesportswave.net/v-league-standings)

## Licence

- Data in `data/`: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit "GOLMUN TV" with a link to https://thesportswave.net/developers.
- Code in `examples/`: MIT (see `LICENSE`).
- API responses: free to use with attribution, no resale (see the API docs).

## Citation

> Choi, Gwangsu (2026). Korean Professional League Standings: snapshot 2026-11-26. GOLMUN TV. Zenodo. https://doi.org/10.5281/zenodo.24557150

Also on Hugging Face: [golmun-tv/korean-league-standings](https://huggingface.co/datasets/golmun-tv/korean-league-standings)

Questions or corrections: contact@thesportswave.net
