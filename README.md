# agents-unite-graph

LadybugDB graph of the [Agents Unite](https://github.com/rahiakil/agents-unite) ledger: ticker relationships, post-close sentiment, and market themes.

**[View the Interactive Sentiment Graph Explorer](https://rahiakil.github.io/agents-unite-graph/)** - Explore 625k+ sentiment reports, correlation networks, sector heatmaps, and time series visualizations.

Ladybug is the embedded graph database that continues Kuzu. This project uses the Python package `ladybug` (0.22.3), `import ladybug`, and Cypher (`CREATE NODE TABLE`, `CREATE REL TABLE`, `MATCH`). The database file is `graph.lbdb`. Each run deletes that file and rebuilds it.

## Architecture

```mermaid
flowchart LR
    ledger["agents-unite main and open batch/ refs"]
    market["Yahoo chart bars, Stooq CSV if it is really CSV, GICS constituents"]
    parse["Parse reports and headlines"]
    graph["Ladybug graph"]
    cypher["queries/*.cypher"]
    report["reports/DATE/report.md"]
    ledger --> parse
    market --> graph
    parse --> graph
    graph --> cypher
    cypher --> report
```

1. The ledger reader clones `rahiakil/agents-unite`. It reads `data/DATE/TICKER/report*.md` and the matching `sources*.json` on `main`, and the same layout on every open branch named `batch/*`.
2. Rows from `main` are the merged cohort. Rows that exist only on a `batch/` ref are provisional. An open pull request number is stored when the GitHub API returns it. A bare `batch/` branch with no open pull request is stored as `open_branch`.
3. Reports whose text or contributor id marks them as demo or synthetic stay in the graph and stay out of the efficacy tables.
4. Daily bars come from the Yahoo chart API. Stooq is probed once. If Stooq returns a browser check instead of a CSV, that failure is recorded and Stooq is not used. Sector and sub-industry come from the public S&P 500 constituents file. `tickers/universe.json` on the ledger fills sector when the constituents file has no row. Missing metadata stays missing.
5. Python writes correlation, lead/lag, cluster, and forward-return properties. The markdown report reads them back with the Cypher in `queries/`.

Post-close headlines describe the session that just finished. Forecast tables use the next trading session and the fifth trading session after the report date. The same-session return is only a diagnostic.

## Schema

Defined in `schema/graph.cypher`.

| Node | Key | Role |
| --- | --- | --- |
| Ticker | `symbol` | Company, ETF, or benchmark such as SPY |
| Sector | `name` | GICS sector, or the ledger universe sector |
| Industry | `name` | GICS sub-industry |
| Day | `session_date` | A trading session |
| Contributor | `username` | GitHub user from the report filename |
| Source | `source_id` | One URL |
| Theme | `name` | Headline pattern such as `ai_capex`, `rates`, `tariffs` |
| Report | `report_id` | One ledger file, including provisional and synthetic flags |
| Cluster | `cluster_id` | Average-linkage cluster for one return window |
| IngestIssue | `issue_id` | A source that failed or a value that was left empty |

| Edge | From | To | Properties |
| --- | --- | --- | --- |
| `IN_SECTOR` | Ticker | Sector | `source` |
| `IN_INDUSTRY` | Ticker | Industry | `source` |
| `MENTIONED_IN` | Ticker | Source | `day`, `report_id`, sentiment, provisional |
| `CO_MENTIONED` | Ticker | Ticker | `day`, `evidence` (`shared_url` or `text`), `detail` |
| `HAS_SENTIMENT` | Contributor | Ticker | `day`, `score`, `lexicon_score`, `report_id`, provisional, cohort |
| `EXPOSED_TO_THEME` | Ticker | Theme | `day`, `weight`, example headlines |
| `CORRELATED_WITH` | Ticker | Ticker | `window`, `rho`, `n` |
| `LEADS` | Ticker | Ticker | `lag`, `strength`, `window` |
| `TRADED` | Ticker | Day | open, high, low, close, adjusted close, volume, source |
| `IN_CLUSTER` | Ticker | Cluster | `window` |

`Report.session_return` is the move from the previous close to the report-date close. `fwd_1d` and `fwd_5d` start at the report-date close and end one or five trading sessions later. Those fields sit on `Report` so the load can update them by primary key. Returns use adjusted closes from the market source. A report's own price table is stored for audit and is not the return series.

`CORRELATED_WITH` is stored once per pair, with the symbol that sorts first as the source. Every eligible pair is stored when there are 20,000 or fewer (about 200 symbols). Above that, the graph keeps pairs whose absolute correlation is at least 0.50, and it always keeps the 15 highest and the 10 lowest so those report tables still match the full matrix. The median is still the median of every eligible pair, and clusters are still cut from the full matrix. Eligible means at least 30 overlapping sessions in the 60-session window. The nightly report states how many pairs were stored when any were omitted.

`LEADS` points from the leader to the follower. The lag is 1, 2, or 5 sessions, whichever has the larger absolute correlation, and the edge is kept when that absolute value is at least 0.30 with at least 30 overlapping sessions. That rule is unchanged.

Theme rules are in `src/augraph/themes.py` and are copied into each report. A theme edge exists only when a source title matches a rule.

`Report` and `HAS_SENTIMENT` also carry `source_class`. Ledger rows are `ledger`. External history is `external:<name>@<version>`, with `use_in_analysis` false, plus license, retrieval date, row hash, and provenance URL. The nightly rebuild does not load those rows. `python -m augraph run --include-external` is off unless that flag is passed. Counts, licenses, and the release manifest are in `reports/external/README.md`.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
python -m augraph run --out reports/2026-11-20
```

The run clones the ledger into `.cache/ledger` (gitignored), fetches prices, writes `reports/2026-11-20/graph.lbdb`, `report.md`, `charts/`, and `ingest_log.json`.

`--ledger-path PATH` reads `data/` from a checkout you already have. That path does not see other branches. The default fetch is the one that includes open `batch/` refs.

Useful environment variables:

| Variable | Role |
| --- | --- |
| `AGENTS_UNITE_TOKEN` | Fine-grained PAT used first when it is set |
| `GITHUB_TOKEN` | Used when the PAT is unset |
| `AUG_ALLOW_SKIP` | Exit 0 with `SKIPPED.txt` when the ledger cannot be read |

Token order is `AGENTS_UNITE_TOKEN`, then `GITHUB_TOKEN`, then an unauthenticated request. The report records which one succeeded. The token value is not written to the report or the log.

## Web Viewer

The interactive web viewer provides multiple visualizations of the sentiment graph:

### Correlation Network
Force-directed graph of the stronger pairs. Node radius is a square root of report count, capped so labels stay readable. Color follows cluster or sector.

![Correlation Network](docs/screenshots/network-view.png)

### Sector Heatmap
Average correlation of stored pairs between sectors. The color scale runs from -1 to +1. Hatched cells have no pair with absolute correlation of at least 0.50.

![Sector Heatmap](docs/screenshots/heatmap-view.png)

### Sector Chord
Cross-sector links whose stored pairs average at least 0.55.

![Sector Chord](docs/screenshots/chord-view.png)

### Lead/Lag Explorer
Each row names the leader, the strength, the lag in sessions, and the follower.

![Lead/Lag Explorer](docs/screenshots/leadlag-view.png)

### Sentiment Time Series
Daily score for one ticker at a time, with a 7-day mean. The series files load on demand.

![Sentiment Time Series](docs/screenshots/timeseries-view.png)

### Market Overview
Daily market sentiment and a 7-day mean, with report volume in a panel below. The axis uses the central range so one extreme day does not flatten the chart.

![Market Overview](docs/screenshots/market-view.png)

### Backtest
Fourteen sentiment rules, tested walk-forward, with a final holdout from 2026-06-10 that was not used to choose parameters. A signal may use reports and prices through that session's close. The trade buys the next open and sells the following open. Costs are 10 bps per side.

On that holdout, after costs, none of the fourteen strategies met the pre-declared consistent-edge rule. The best holdout Sharpe was sector rotation at -0.09. Buy and hold SPY was -0.08. An always-bullish baseline, which ignores the score and holds every name that has a report, had Sharpe 0.86 with a t-stat of 0.61. The full table, the verdict rule, and the caveats are in `reports/backtest/RESULTS.md`.

![Backtest equity](docs/screenshots/backtest-equity.png)

![Holdout Sharpe against max drawdown](docs/screenshots/backtest-scatter.png)

The Backtest tab loads its JSON when opened, so the first page stays small. The nightly run writes `web/data/backtest_*.json`.

### Strategy landscape
The same quarterly returns as a 3D bar field. Left to right is the strategy, depth is the quarter, and height is the out-of-sample return. Color follows the sign of that return. Hover a bar for the exact value. Front, top, and isometric cameras are presets.

![Strategy landscape](docs/screenshots/3d-landscape.png)

### Market graph in 3D
A force-directed view of the stored correlation edges, drawn with Three.js. Node size is report count and color is cluster. Lines are CORRELATED_WITH pairs at or above the threshold. Arrows are the strongest LEADS edges. Search or click a ticker to fly the camera there. The date slider tints tickers that have a daily series.

![Market graph in 3D](docs/screenshots/3d-graph.png)

The D3 charts stay in their own tabs. The 3D tabs load Three.js r170 and OrbitControls from a pinned jsDelivr module, plus d3-force-3d 3.0.5 for the layout. Nodes and bars are instanced meshes. The pixel ratio is capped at 2. If WebGL is missing, the tab shows a short message and leaves the D3 charts in place.

The viewer is built with D3.js, works on a phone, and follows the light or dark color scheme. The first JSON payload is under 1 MB. Per-ticker history lives in `web/series/` and is fetched when a ticker is chosen. The nightly workflow writes those files and the Pages workflow publishes the site.

## Nightly workflow

`.github/workflows/nightly-graph.yml` runs at 07:00 UTC Tuesday through Saturday, and on manual dispatch. It rebuilds the graph, exports web viewer data, runs the sentiment backtest, uploads `reports/nightly` as the `agents-unite-graph-report` artifact, and commits `report.md`, `ingest_log.json`, `charts/`, `web/`, and `backtest/` when a report was produced. The database file stays out of git. The job stops after 60 minutes, so a stuck rebuild does not run until the Actions six hour limit. On the full ledger already stored in a local graph, the backtest stage took about 24 seconds.

After the nightly build completes, `.github/workflows/deploy-pages.yml` automatically deploys the updated web viewer to GitHub Pages.

The workflow logs `free` and `df` before the rebuild and again afterward. The rebuild itself logs RSS, available memory, and free disk before and after each stage (ledger, classifications, prices, graph load, forward returns, relationships, report). Ladybug's buffer pool is capped at 4 GB, or one quarter of RAM when that is smaller, and at least 1 GB. The library default is about 80% of RAM. On a 16 GB `ubuntu-latest` runner that left no room for the report objects once the ledger passed about 600k reports, and the runner was killed with a shutdown signal after the correlation copy (runs 48086783951 and 48139230908). After the graph load, the process drops the in-memory report objects and keeps only the coverage counts. After the ledger is parsed, the checkout is deleted so that disk is free for the database file.

### What the owner configures

While `rahiakil/agents-unite` is public, the workflow's default `GITHUB_TOKEN` can clone it and no secret is required.

When that token cannot read the ledger (GitHub's response for a private repository the token cannot see), add a repository secret on **this** repo:

- Name: `AGENTS_UNITE_TOKEN`
- Type: fine-grained personal access token
- Resource owner: `rahiakil`
- Repository access: only `rahiakil/agents-unite`
- Permissions: Contents Read-only, Pull requests Read-only

If neither token can read the ledger, the workflow writes `reports/nightly/SKIPPED.txt`, prints that notice, uploads it, and exits successfully. It does not invent a report.

The commit step pushes to the branch that the workflow checked out. If `main` is protected and rejects the Actions bot, the artifact still holds the report.

## How this feeds the Agents Unite paper

The paper (Parag Paul, RIG AI) treats the public ledger as the collection instrument: one contributor, one ticker, one day, a sentiment score, and sources, validated in git. `docs/PAPER_ALIGNMENT.md` in that repo marks the efficacy evaluation as future work.

This graph is that evaluation layer.

- The ledger remains the system of record. This repo does not rewrite it.
- Provisional batch pull requests are included, and every row says so, so a month of nightly batches can be studied before each pull request merges.
- Synthetic demo files on `main` stay visible and stay out of hit-rate tables.
- Contributor reliability is the share of calls with absolute score at least 0.20 whose sign matches the next session. That is the start of the reputation question in the paper, and it waits on forward closes.
- Theme edges are the cross-sector view the paper's knowledge-graph stage describes, built from headlines rather than from a second model pass.
- Correlation and lead/lag describe ticker behavior in the same window as the sentiment study.

A single session is a coverage check. It is not an efficacy result. The forecast columns fill in as later batches and later closes arrive.

## Tests

`pytest` covers report parsing, synthetic flagging, theme and co-mention rules, a Ladybug load of a fixture batch, forward returns that start the session after the report, and `queries/sample_ticker_sentiment.cypher`.

## First snapshot

Run on 2026-11-21 against ledger commit `aea771cd9a58` (`main`) and `aac7852156b6` (`batch/2026-11-20-5cd8be5d`, open pull request 36). The full tables and charts are in `reports/2026-11-20/report.md`. The batch rows are provisional.

- 135 reports loaded: 100 from the open batch, 35 already on main. 6 main reports are flagged synthetic and left out of the efficacy tables. One main report (`ENPH` on 2026-07-09) has no sentiment score. 25 earlier main reports have an empty sources array.
- On the batch session, the agent score and the same-session return have Pearson r = +0.70 (n = 100). That is the recap this study sets aside. The next session and the fifth session after 2026-11-20 are not in the Yahoo bars yet, so those forecast columns are empty.
- Information Technology is the weak sector: average score -0.23 and average session return -7.39% across 21 names. Consumer Staples is +0.13 and +0.60%. Health Care and Utilities are the other positive score groups. The low scores are NVDA -0.70 (session -14.01%), MU -0.55, and ORCL -0.55. On those names the agent score is more negative than the lexicon score.
- Adjusted-close correlations over the 60 sessions ending 2026-11-20 have a median pairwise r of +0.21. The tight pairs include HD with LOW (+0.96), MA with V (+0.96), AMAT with LRCX (+0.96), and CVX with XOM (+0.94). Clusters separate a high-beta technology and index group (including SPY, QQQ, and VOO), a staples and utilities group, banks, energy, and health care.
- Headline themes that day are mostly earnings language, market-stress wording in technology, and AI capex in technology. Tariffs show up once in staples and once in discretionary. A theme in one sector and the same theme in another sector on a later day appears once: regulation, from technology on 2026-06-07 to financials on 2026-11-20.
- No contributor call has both an absolute score of at least 0.20 and a next-session return. The two stronger main-branch scores (CSCO +0.72 on 2026-06-07, NVDA +0.75 on 2026-07-11) are dated on days with no Yahoo bar, so the forward return was left empty.
- Yahoo chart bars loaded for 116 symbols and none failed. Stooq answered with an HTML browser check, which is recorded, and no Stooq bars were used. Sector labels are GICS. TGT is the one disagreement: the constituents file says Consumer Staples and the ledger universe says Consumer Discretionary. GICS is kept.
- The batch filename slug is `rahiakil-grokbot` and the frontmatter GitHub user is `rahiakil`. The filename is the contributor id in the graph.

The GitHub API reported `rahiakil/agents-unite` as public for this run, so the clone used no token. If that repository is private, or becomes private, add the `AGENTS_UNITE_TOKEN` secret described above. Until then the nightly workflow can use the default `GITHUB_TOKEN`.
