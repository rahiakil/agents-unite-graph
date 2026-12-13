# External history

Processed sentiment from FNSPID, GDELT, and SEC EDGAR for the ledger ticker universe. Each row has `source_class` `external:<name>@<version>`, `use_in_analysis` false, and provenance (source URL, license, retrieval date `2026-12-13`, row hash). These rows are not Agents Unite ledger claims. The nightly graph rebuild does not load them. The backtest in `backtest/RESULTS.md` is a separate run. Its figures are not live ledger accuracy.

Article and filing text is not stored. The release parquet files are not in git. SHA-256 values are in `manifest.json`.

## Window

Sentiment window: 2015-01-01 through 2023-12-31.

Universe: 293 tickers from `https://raw.githubusercontent.com/rahiakil/agents-unite/main/tickers/universe.json`.

284 tickers have at least one external row. 160 tickers appear in all three sources. Nine tickers have no external row: ARM, ETHA, GRAB, IBIT, JEPI, JEPQ, SAP, SONY, SQ.

## FNSPID (`external:fnspid@1`)

License: CC BY-NC 4.0. Non-commercial research use, with attribution. Raw article text is not redistributed.

Citation: Dong, Fan, and Peng, FNSPID: A Comprehensive Financial News Dataset in Time Series, arXiv:2402.06698, 2024.

Source: `https://huggingface.co/datasets/Zihan1004/FNSPID`

Files read, Hugging Face LFS oids:

- `Stock_news/All_external.csv`, oid `5d4c018036bd82ca821da71b7a9c0c7db3289642e0fc6f897ea69f4a0c5135c3`
- `Stock_news/nasdaq_exteral_data.csv` (upstream spelling), oid `1a7a3eb8e6b97ec19f286f2cfca3371542bddb272ab1eb8f36e33ad98fa5c4da`

Together those files cover the window. `All_external.csv` alone ends on 2020-06-11. The nasdaq file supplies later dates, including rows through 2023-12-30.

A local title lexicon scores the headline. If the title is empty, the first 1,500 characters of the article are scored in memory and dropped. A 16-hex hash of the scored text is part of `row_hash`. Rows outside the universe, outside the window, or with no lexicon hit are not written.

| Item | Value |
| --- | --- |
| Rows read | 28,606,813 |
| Rows in the universe | 1,324,802 |
| Rows in the window | 1,074,236 |
| Scored rows written | 105,067 |
| Tickers | 249 |
| First date | 2015-01-02 |
| Last date | 2023-12-30 |
| Runtime | 235.0 seconds |
| Text stored | false |

## GDELT (`external:gdelt@1`)

License: free for any use. Cite the GDELT Project and `https://www.gdeltproject.org/`.

The DOC 2.0 API does not cover 2015. This run reads one daily GKG file per month, calendar day 15, or the nearest published day within three days if that file is missing. URL pattern: `https://data.gdeltproject.org/gkg/YYYYMMDD.gkg.csv.zip`. Full GKG history is multiple terabytes and was not downloaded. The files do not include article bodies.

Organization names are matched to ledger company aliases. Tone is scaled with `clip(tone / 10, -1, 1)`. GDELT tone runs from -100 to +100 and commonly sits between -10 and +10.

| Item | Value |
| --- | --- |
| Files requested | 108 |
| Files read | 108 |
| Files missing | 0 |
| Sentiment rows written | 1,141,630 |
| Co-mention rows | 116,119 |
| Tickers | 219 |
| First date | 2015-01-15 |
| Last date | 2023-12-15 |
| Runtime | 268.4 seconds |
| Text stored | false |

## SEC EDGAR (`external:edgar@1`)

License: US public domain government works.

User-Agent: `Parag Paul parag@rigai.co`. The client stays at 8 requests per second. The SEC limit is 10.

Forms indexed: 10-K, 10-K/A, 10-Q, 10-Q/A, 8-K, 8-K/A. Only 10-K and 10-K/A are scored. The client reads at most 1 MB, strips tags, scores a window from Item 7 or the management discussion when that heading is present, and discards the text. 10-Q and 8-K rows keep the filing URL and a null score. Session date is the filing date.

`BRK.B` is matched to the SEC ticker `BRK-B`. That pass took 1.9 seconds after the first pass of 398.5 seconds. The runtime below is the sum.

| Item | Value |
| --- | --- |
| Symbols requested | 293 |
| Symbols mapped to a CIK | 249 |
| Symbols with no CIK | 44 |
| Filings indexed | 32,086 |
| 10-K and 10-K/A documents downloaded | 1,809 |
| Filings with a lexicon score | 885 |
| Tickers | 215 |
| First date | 2015-01-02 |
| Last date | 2023-12-29 |
| Runtime | 400.4 seconds |
| Text stored | false |

The 44 symbols with no CIK are mostly ETFs, plus a few names absent from `company_tickers.json`: QQQ, IWM, SQ, ROKU, FI, WBD, EA, ATVI, SGEN, EXAS, BITF, TLT, HYG, XLF, XLK, XLE, XLV, XLI, XLP, XLY, XLU, XLB, XLRE, ARKK, ARKG, SOXL, TQQQ, SQQQ, SMH, XBI, KWEB, FXI, EWJ, EEM, EFA, VTI, VOO, RSP, SCHD, JEPI, JEPQ, BOTZ, AIQ, URA.

EDGAR-CORPUS (`eloukas/edgar-corpus`, Apache-2.0) was not downloaded. The Hugging Face snapshot is about 40 GB. The adapter reads a local JSON or JSONL file when one is provided. This run did not pass one.

Stooq was not used. No Kaggle set was used.

## Graph load

Loaded into a database that is not the nightly graph. FNSPID and GDELT are above the 250,000 row grain limit, so the graph stores one daily mean per `source_class`, ticker, and session date. The release parquet stays at article level. EDGAR stays at row grain so index rows with a null score remain. Co-mention edges use evidence `external_gkg`.

| Load | Input rows | Reports | Sentiment edges | Tickers | Grain |
| --- | --- | --- | --- | --- | --- |
| FNSPID and GDELT | 1,246,697 | 62,286 | 62,286 | 277 | daily |
| EDGAR | 32,086 | 32,086 | 885 | 215 | row |
| GDELT co-mentions | 116,119 |  |  |  | edges |

That load, including 578,584 Yahoo price bars, took 11.5 seconds (log timestamps 2026-12-13 20:10:56 to 20:11:08 UTC).

Prices came from the Yahoo chart API with `allow_stooq` false. Requested range: 2015-01-01 through 2024-01-10, so the backtest can see the next open after 2023-12-31. 281 symbols returned bars. Twelve did not: ATVI, SGEN, and SQ returned HTTP 404. BITF, EA, ETHA, EXAS, FI, IBIT, RDDT, ROKU, and WBD returned HTTP 400 for that range.

Reload from the release files:

```bash
python -m augraph external load --db external.lbdb \
  --parquet external-fnspid-1.parquet external-gdelt-1.parquet \
  --comention external-gdelt-1-comentions.parquet
python -m augraph external load --db external.lbdb --no-fresh --grain row \
  --parquet external-edgar-1.parquet
```

`python -m augraph run --include-external` stays off unless that flag is passed. The nightly workflow does not pass it.

## Backtest

`backtest/RESULTS.md` is the external-history run. Heading: External history backtest. Random seeds: 300. Runtime: 5.1 seconds.

The file states that the run is separate from the Agents Unite ledger backtest and that the figures are not live ledger accuracy. Panel: 2015-01-02 to 2024-01-09, 2,270 sessions, 290 symbols, 63,171 scored rows. Holdout: 2023-07-09 through 2024-01-09. Of 14 strategies, 0 meet the consistent-edge rule, 2 are weak or unstable, and 12 show no edge. The highest holdout Sharpe after 10 bps per side is Bullish decile, long only, at 0.42. Buy and hold SPY on the same holdout days has Sharpe 1.36.

The live nightly backtest is unchanged and does not read these rows.

## Viewer

`viewer/data/external/catalog.json` is the monthly mean used by the checkbox. 1,168,862 bytes, 282 tickers, 108 months. `default_on` is false. The checkbox is off until someone turns it on. The label says the series is not Agents Unite ledger claims. Deploy to GitHub Pages copies `viewer/*` and does not remove `data/external/`.

## Release files

| File | Rows | Bytes | SHA-256 |
| --- | --- | --- | --- |
| `external-fnspid-1.parquet` | 105,067 | 8,312,169 | `1a1b4539f2fe53577823eb270706ec28c5b0a919deeb848d8f549cb8399c4a4d` |
| `external-gdelt-1.parquet` | 1,141,630 | 123,194,151 | `e6d102cd35ab4c0a6c1d4983b8a46b728cf0561f3e52686978ee04340708b198` |
| `external-gdelt-1-comentions.parquet` | 116,119 | 219,932 | `bab3b609c2a6c86707035752fc23ccfd7f402843b021c30c87bac04c4a6d620c` |
| `external-edgar-1.parquet` | 32,086 | 2,147,399 | `6282c40820cf422b7cc97dfe0d893721db03e3c45c0948d2e54e0473db2155d6` |

Tags: `external-fnspid-1`, `external-gdelt-1` (sentiment and co-mention assets), `external-edgar-1`. Download URLs are in `manifest.json`.
