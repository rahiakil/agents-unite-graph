# Agents Unite graph report

Generated 2026-11-27 17:11 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | 689c5feb49b0 |
| batch/2026-10-22-5cd8be5d | open_branch | yes |  | 55261f5d747f |
| batch/2026-10-23-5cd8be5d | open_branch | yes |  | 5f9a50deb32c |
| batch/2026-10-26-5cd8be5d | open_branch | yes |  | 09714a074dd5 |
| batch/2026-10-27-5cd8be5d | open_branch | yes |  | ac3ab160fb27 |
| batch/2026-10-28-5cd8be5d | open_branch | yes |  | 049de35b5d5d |
| batch/2026-10-29-5cd8be5d | open_branch | yes |  | 6059e3d4de54 |
| batch/2026-10-30-5cd8be5d | open_branch | yes |  | 1fe1835d1acd |
| batch/2026-11-02-5cd8be5d | open_branch | yes |  | 20e8c6e2e31f |
| batch/2026-11-03-5cd8be5d | open_branch | yes |  | 2940d8932fa0 |
| batch/2026-11-04-5cd8be5d | open_branch | yes |  | 5eaf3a404e36 |
| batch/2026-11-05-5cd8be5d | open_branch | yes |  | fec2eae6d18d |
| batch/2026-11-06-5cd8be5d | open_branch | yes |  | 22a404918cf2 |
| batch/2026-11-09-5cd8be5d | open_branch | yes |  | 11e320f0999a |
| batch/2026-11-10-5cd8be5d | open_branch | yes |  | 68948ac84e5e |
| batch/2026-11-11-5cd8be5d | open_branch | yes |  | 35edfc8945c9 |
| batch/2026-11-12-5cd8be5d | open_branch | yes |  | 5804df1511ee |
| batch/2026-11-13-5cd8be5d | open_branch | yes |  | 7ca1d09188f3 |
| batch/2026-11-16-5cd8be5d | open_branch | yes |  | 9ab64ede159e |
| batch/2026-11-17-5cd8be5d | open_branch | yes |  | 36a20393591a |
| batch/2026-11-18-5cd8be5d | open_branch | yes |  | f2118d1157bf |
| batch/2026-11-19-5cd8be5d | open_branch | yes |  | cb39ec5e5d78 |
| batch/2026-11-20-5cd8be5d | open_branch | yes |  | aac7852156b6 |
| batch/2026-11-25-5cd8be5d | open_branch | yes |  | b4998a58696e |

Price window requested: 2025-11-17 to 2026-11-28. Yahoo chart bars loaded for 116 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **2026-07-11**.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 2331 |
| Batch cohort (open batch/ ref) | 25 |
| Main cohort | 2306 |
| Provisional (not on main) | 25 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 2324 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 428 | 2330 |

## Batch sentiment

Rows are usable scores from the focus session. Provisional means the file is on an open batch ref and is not on main.

| Comparison | Pearson r | N |
| --- | --- | --- |
| Score vs same-session return (diagnostic) |  | 0 |
| Score vs next-session return |  | 0 |
| Score vs 5-session return |  | 0 |

Next-session and 5-session returns are missing when those later closes are not in the price history yet. A single post-close batch cannot be scored for forecast skill until the following sessions print.

![Sentiment distribution](charts/sentiment_hist.png)

![Score against the same-session return](charts/session_diagnostic.png)

### By sector

| sector | tickers | avg_score | avg_session_return | avg_fwd_1d |
| --- | --- | --- | --- | --- |
| Health Care | 1 | +0.00 |  |  |
| Communication Services | 1 | +0.00 |  |  |
| Information Technology | 2 | +0.38 |  |  |

![Average score by sector](charts/sector_sentiment.png)

### Lowest and highest scores

| ticker | name | sector | contributor | score | lexicon_score | provisional | source_kind | source_ref | session_return | fwd_1d | fwd_5d | cohort |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AMD | Advanced Micro Devices | Information Technology | rahiakil | +0.00 |  | False | main | main |  |  |  | main |
| GOOGL | Alphabet Inc. (Class A) | Communication Services | rahiakil | +0.00 |  | False | main | main |  |  |  | main |
| ISRG | Intuitive Surgical | Health Care | rahiakil | +0.00 |  | True | open_branch | batch/2026-10-22-5cd8be5d |  |  |  | batch |
| NVDA | Nvidia | Information Technology | rahiakil | +0.75 |  | False | main | main |  |  |  | main |

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

No theme hits on the focus session.

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Health Care | Information Technology | Earnings | 2026-11-05 | 2026-10-30 | 180 |
| Information Technology | Health Care | Earnings | 2026-10-30 | 2026-11-02 | 180 |
| Information Technology | Industrials | Earnings | 2026-10-30 | 2026-10-30 | 180 |
| Health Care | Information Technology | Earnings | 2026-11-02 | 2026-10-30 | 180 |
| Information Technology | Health Care | Earnings | 2026-10-30 | 2026-11-05 | 180 |
| Information Technology | Financials | Earnings | 2026-10-30 | 2026-10-30 | 180 |
| Financials | Information Technology | Earnings | 2026-10-23 | 2026-10-30 | 180 |
| Industrials | Information Technology | Earnings | 2026-10-23 | 2026-10-30 | 180 |
| Industrials | Information Technology | Earnings | 2026-10-30 | 2026-10-30 | 180 |
| Financials | Information Technology | Earnings | 2026-10-30 | 2026-10-30 | 180 |
| Information Technology | Health Care | Earnings | 2026-10-30 | 2026-11-03 | 162 |
| Information Technology | Financials | Earnings | 2026-10-30 | 2026-11-02 | 162 |
| Information Technology | Health Care | Earnings | 2026-10-30 | 2026-11-06 | 162 |
| Information Technology | Health Care | Earnings | 2026-10-30 | 2026-10-30 | 162 |
| Health Care | Information Technology | Earnings | 2026-11-06 | 2026-10-30 | 162 |
| Information Technology | Health Care | Earnings | 2026-10-30 | 2026-10-28 | 162 |
| Health Care | Information Technology | Earnings | 2026-11-03 | 2026-10-30 | 162 |
| Health Care | Information Technology | Earnings | 2026-10-28 | 2026-10-30 | 162 |
| Health Care | Information Technology | Earnings | 2026-10-30 | 2026-10-30 | 162 |
| Financials | Information Technology | Earnings | 2026-11-02 | 2026-10-30 | 162 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

12 co-mention edge(s) on the focus session. The first 25:

| left | right | evidence | directed | detail |
| --- | --- | --- | --- | --- |
| AMD | GOOGL | shared_url | False | https://stocktwits.com/ |
| AMD | LYV | text | True | Stocktwits - Stock Market Live Quotes, Social Community Discussions... |
| AMD | NDAQ | text | True | Advanced Micro Devices, Inc. Common Stock (AMD)... / Nasdaq |
| AMD | NWS | text | True | MarketWatch: Stock Market News - Financial News - MarketWatch |
| AMD | NWSA | text | True | MarketWatch: Stock Market News - Financial News - MarketWatch |
| GOOGL | GOOG | text | True | Alphabet Inc. (GOOGL) Stock Price, News, Quote... - Yahoo Finance |
| GOOGL | LYV | text | True | Stocktwits - Stock Market Live Quotes, Social Community Discussions... |
| GOOGL | NWS | text | True | Alphabet Inc. (GOOGL) Stock Price, News, Quote... - Yahoo Finance |
| GOOGL | NWSA | text | True | Alphabet Inc. (GOOGL) Stock Price, News, Quote... - Yahoo Finance |
| NVDA | NWS | text | True | NVDA: NVIDIA Corp Latest Stock Price, Analysis, News and ... - Stocktwits |
| NVDA | NWSA | text | True | NVDA: NVIDIA Corp Latest Stock Price, Analysis, News and ... - Stocktwits |
| NVDA | RDDT | text | True | Daily Chat Thread and Discussion : r/NVDA_Stock - Reddit |

## Return correlation and lead/lag

Window `60d_ending_2026-11-27` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.24. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.

SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.

### Highest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| SPY | VOO | +1.00 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| AMAT | LRCX | +0.96 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| HD | LOW | +0.96 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| MA | V | +0.96 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| QQQ | SPY | +0.96 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| QQQ | VOO | +0.96 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| GS | MS | +0.94 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| CVX | XOM | +0.94 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| COP | EOG | +0.94 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| COP | OXY | +0.92 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| EOG | OXY | +0.91 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| COP | CVX | +0.91 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| COP | XOM | +0.91 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| AMD | ANET | +0.88 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| LRCX | MU | +0.87 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| DUK | LRCX | -0.46 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| DUK | MU | -0.47 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| DUK | ETN | -0.47 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| AMZN | CVX | -0.47 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| ETN | PEP | -0.48 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| INTC | MO | -0.48 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| INTC | KO | -0.48 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| COST | INTC | -0.48 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| CMCSA | INTC | -0.49 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |
| COST | ETN | -0.51 | 60 | 60d_ending_2026-11-27 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 28 | AMAT, AMD, ANET, AVGO, CAT, CEG, CSCO, EFA, EQIX, ETN, FCX, GE, GS, HON, INTC, LRCX, MS, MU, NVDA, ON, ORCL, PLTR, QCOM, QQQ, SPY, TSLA, TXN, VOO |
| C02 | 14 | DUK, HD, KMB, LOW, MCD, NEE, NKE, PG, SBUX, SO, SPG, TGT, UNP, UPS |
| C03 | 11 | ADBE, ADSK, BKNG, DIS, INTU, MA, NFLX, SPGI, SPOT, UBER, V |
| C04 | 11 | AXP, BAC, BLK, C, GM, JPM, NEM, PNC, PYPL, SCHW, WFC |
| C05 | 9 | ABBV, BMY, GILD, JNJ, LLY, MRK, PFE, VRTX, XLV |
| C06 | 7 | BRK.B, COST, KO, MO, PEP, PM, WMT |
| C07 | 5 | COP, CVX, EOG, OXY, XOM |
| C08 | 5 | AMZN, COIN, GOOGL, MSFT, RBLX |
| C09 | 3 | CMCSA, T, VZ |
| C10 | 2 | LMT, RTX |
| C11 | 2 | DE, LIN |
| C12 | 2 | DHR, TMO |
| C13 | 2 | DXCM, ISRG |
| C14 | 2 | CRM, IBM |
| C15 | 1 | SLB |
| C16 | 1 | TJX |
| C17 | 1 | TTWO |
| C18 | 1 | UNH |
| C19 | 1 | AMT |
| C20 | 1 | META |
| C21 | 1 | ENPH |
| C22 | 1 | PLD |
| C23 | 1 | AAPL |
| C24 | 1 | NOW |
| C25 | 1 | BA |
| C26 | 1 | MAR |
| C27 | 1 | PANW |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| MSFT | TSLA | 1 | -0.53 | 59 | 60d_ending_2026-11-27 |
| LLY | DXCM | 5 | -0.53 | 55 | 60d_ending_2026-11-27 |
| MRK | DXCM | 5 | -0.51 | 55 | 60d_ending_2026-11-27 |
| VZ | JNJ | 2 | +0.51 | 58 | 60d_ending_2026-11-27 |
| INTU | AMAT | 1 | -0.50 | 59 | 60d_ending_2026-11-27 |
| LMT | GOOGL | 5 | -0.49 | 55 | 60d_ending_2026-11-27 |
| BAC | TMO | 1 | -0.48 | 59 | 60d_ending_2026-11-27 |
| INTU | QQQ | 1 | -0.48 | 59 | 60d_ending_2026-11-27 |
| AVGO | HON | 2 | -0.48 | 58 | 60d_ending_2026-11-27 |
| SLB | INTC | 5 | -0.47 | 55 | 60d_ending_2026-11-27 |
| INTU | LRCX | 1 | -0.47 | 59 | 60d_ending_2026-11-27 |
| SLB | QCOM | 5 | -0.47 | 55 | 60d_ending_2026-11-27 |
| IBM | MO | 1 | +0.47 | 59 | 60d_ending_2026-11-27 |
| BA | NOW | 2 | +0.47 | 58 | 60d_ending_2026-11-27 |
| SO | RTX | 2 | +0.47 | 58 | 60d_ending_2026-11-27 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

2307 score(s) have a forward return.

| ticker | contributor | day | cohort | provisional | score | fwd_1d | fwd_1d_date | fwd_5d | fwd_5d_date |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DUK | rahiakil | 2026-06-15 | batch | True | +0.00 | +0.62% | 2026-06-16 | -0.18% | 2026-06-23 |
| DE | rahiakil | 2026-06-16 | batch | True | +0.00 | +0.54% | 2026-06-17 | +2.64% | 2026-06-24 |
| DXCM | rahiakil | 2026-06-18 | batch | True | +0.00 | -4.69% | 2026-06-22 | -3.22% | 2026-06-26 |
| C | rahiakil | 2026-06-22 | batch | True | +0.00 | -0.48% | 2026-06-23 | -2.18% | 2026-06-29 |
| PNC | rahiakil | 2026-06-23 | batch | True | +0.00 | +0.52% | 2026-06-24 | +3.16% | 2026-06-30 |
| SPG | rahiakil | 2026-06-25 | batch | True | +0.00 | +0.62% | 2026-06-26 | +0.25% | 2026-07-02 |
| LIN | rahiakil | 2026-06-26 | batch | True | +0.00 | -1.65% | 2026-06-29 | +4.02% | 2026-07-06 |
| QQQ | rahiakil | 2026-06-29 | batch | True | +0.00 | +1.70% | 2026-06-30 | -2.02% | 2026-07-07 |
| ON | rahiakil | 2026-06-30 | batch | True | +0.00 | +0.10% | 2026-07-01 | -0.79% | 2026-07-08 |
| ADSK | rahiakil | 2026-07-02 | batch | True | +0.00 | +0.03% | 2026-07-06 | +0.47% | 2026-07-10 |
| RBLX | rahiakil | 2026-07-06 | batch | True | +0.00 | -0.56% | 2026-07-07 | -3.51% | 2026-07-13 |
| PLD | rahiakil | 2026-07-07 | batch | True | +0.00 | -1.82% | 2026-07-08 | -0.78% | 2026-07-14 |
| TTWO | rahiakil | 2026-07-10 | batch | True | +0.00 | +0.37% | 2026-07-13 | -2.68% | 2026-07-17 |
| AAPL | rahiakil-grokbot | 2026-10-22 | main | False | -0.40 | -0.14% | 2026-10-23 | +0.20% | 2026-10-29 |
| ABBV | rahiakil-grokbot | 2026-10-22 | main | False | +0.20 | +0.16% | 2026-10-23 | +1.96% | 2026-10-29 |
| ADBE | rahiakil-grokbot | 2026-10-22 | main | False | +0.40 | -2.49% | 2026-10-23 | -8.29% | 2026-10-29 |
| AMAT | rahiakil-grokbot | 2026-10-22 | main | False | -0.40 | +0.44% | 2026-10-23 | +12.27% | 2026-10-29 |
| AMD | rahiakil-grokbot | 2026-10-22 | main | False | +0.00 | +1.74% | 2026-10-23 | +11.52% | 2026-10-29 |
| AMT | rahiakil-grokbot | 2026-10-22 | main | False | -0.30 | +4.08% | 2026-10-23 | +2.37% | 2026-10-29 |
| AMZN | rahiakil-grokbot | 2026-10-22 | main | False | +0.30 | -0.95% | 2026-10-23 | -2.63% | 2026-10-29 |
| ANET | rahiakil-grokbot | 2026-10-22 | main | False | -0.30 | +0.76% | 2026-10-23 | +7.69% | 2026-10-29 |
| AVGO | rahiakil-grokbot | 2026-10-22 | main | False | -0.20 | -0.48% | 2026-10-23 | +6.73% | 2026-10-29 |
| AXP | rahiakil-grokbot | 2026-10-22 | main | False | +0.00 | -3.68% | 2026-10-23 | -0.45% | 2026-10-29 |
| BA | rahiakil-grokbot | 2026-10-22 | main | False | +0.20 | +0.43% | 2026-10-23 | -7.94% | 2026-10-29 |
| BAC | rahiakil-grokbot | 2026-10-22 | main | False | -0.20 | -1.02% | 2026-10-23 | +0.12% | 2026-10-29 |
| BKNG | rahiakil-grokbot | 2026-10-22 | main | False | -0.40 | -3.27% | 2026-10-23 | -6.62% | 2026-10-29 |
| BLK | rahiakil-grokbot | 2026-10-22 | main | False | -0.10 | -1.67% | 2026-10-23 | +3.42% | 2026-10-29 |
| BMY | rahiakil-grokbot | 2026-10-22 | main | False | +0.50 | -2.41% | 2026-10-23 | -2.56% | 2026-10-29 |
| BRK.B | rahiakil-grokbot | 2026-10-22 | main | False | +0.70 | -0.87% | 2026-10-23 | -0.92% | 2026-10-29 |
| C | rahiakil-grokbot | 2026-10-22 | main | False | +0.20 | -1.54% | 2026-10-23 | +2.65% | 2026-10-29 |

![Score against the next session](charts/forward_1d.png)

| contributor | cohort | provisional | calls | sign_aligned_1d | avg_fwd_1d | avg_score | hit_rate_1d |
| --- | --- | --- | --- | --- | --- | --- | --- |
| au-elena-fund | main | False | 1 | 0 | -0.90% | +0.60 | +0.00% |
| au-leo-quant | main | False | 1 | 1 | +0.74% | +0.85 | +100.00% |
| rahiakil-grokbot | main | False | 1663 | 784 | -0.17% | +0.15 | +47.14% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

| ticker | sector | contributor | day | score | session_return | fwd_1d | fwd_5d | provisional |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CSCO | Information Technology | rahiakil | 2026-06-07 | +0.72 |  |  |  | False |
| AMD | Information Technology | rahiakil | 2026-07-11 | +0.00 |  |  |  | False |
| GOOGL | Communication Services | rahiakil | 2026-07-11 | +0.00 |  |  |  | False |
| NVDA | Information Technology | rahiakil | 2026-07-11 | +0.75 |  |  |  | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-10-22 | -0.40 | +1.23% | -0.14% | +0.20% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-10-22 | +0.20 | +0.14% | +0.16% | +1.96% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-10-22 | +0.40 | +6.07% | -2.49% | -8.29% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-10-22 | -0.40 | -8.16% | +0.44% | +12.27% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-10-22 | +0.00 | -8.10% | +1.74% | +11.52% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-10-22 | -0.30 | +2.21% | +4.08% | +2.37% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-10-22 | +0.30 | -4.57% | -0.95% | -2.63% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-10-22 | -0.30 | -7.19% | +0.76% | +7.69% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-10-22 | -0.20 | -4.31% | -0.48% | +6.73% | False |
| AXP | Financials | rahiakil-grokbot | 2026-10-22 | +0.00 | +0.48% | -3.68% | -0.45% | False |
| BA | Industrials | rahiakil-grokbot | 2026-10-22 | +0.20 | -2.46% | +0.43% | -7.94% | False |
| BAC | Financials | rahiakil-grokbot | 2026-10-22 | -0.20 | +0.59% | -1.02% | +0.12% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-10-22 | -0.40 | +1.72% | -3.27% | -6.62% | False |
| BLK | Financials | rahiakil-grokbot | 2026-10-22 | -0.10 | -1.07% | -1.67% | +3.42% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-10-22 | +0.50 | +3.08% | -2.41% | -2.56% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-10-22 | +0.70 | +1.48% | -0.87% | -0.92% | False |
| C | Financials | rahiakil-grokbot | 2026-10-22 | +0.20 | -1.08% | -1.54% | +2.65% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-10-22 | +0.60 | -4.89% | -2.42% | -7.83% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-10-22 | +0.70 | -5.74% | -0.69% | +3.67% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-10-22 | +0.20 | +3.44% | -0.66% | -2.50% | False |
| COIN | Financials | rahiakil-grokbot | 2026-10-22 | +0.30 | -4.51% | -2.74% | -5.03% | False |
| COP | Energy | rahiakil-grokbot | 2026-10-22 | -0.10 | -0.03% | +3.55% | +3.02% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-10-22 | +0.40 | +1.99% | -1.46% | -2.17% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-10-22 | +0.50 | +3.52% | -0.69% | -7.75% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-10-22 | +0.30 | -2.21% | +1.53% | +3.53% | False |
| CVX | Energy | rahiakil-grokbot | 2026-10-22 | +0.50 | -0.04% | +2.88% | +2.11% | False |
| DE | Industrials | rahiakil-grokbot | 2026-10-22 | +0.00 | +1.11% | +0.39% | +2.54% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-10-22 | +0.10 | -1.76% | +0.33% | +3.15% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-10-22 | +0.20 | +1.16% | -0.54% | -1.96% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-10-22 | -0.20 | +3.92% | -0.33% | +0.40% | False |
| EOG | Energy | rahiakil-grokbot | 2026-10-22 | +0.50 | +0.05% | +3.21% | +2.70% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-10-22 | +0.80 | -4.26% | +0.25% | +8.82% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-10-22 | +0.30 | -6.33% | -0.78% | +6.70% | False |
| FCX | Materials | rahiakil-grokbot | 2026-10-22 | +0.00 | -6.26% | +0.91% | +2.40% | False |
| GE | Industrials | rahiakil-grokbot | 2026-10-22 | -0.50 | -0.79% | -2.69% | +6.65% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-10-22 | -0.20 | +2.36% | -0.73% | +5.36% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-10-22 | -0.50 | +1.45% | -1.67% | +11.02% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-10-22 | -0.20 | -3.15% | -1.24% | -12.46% | False |
| GS | Financials | rahiakil-grokbot | 2026-10-22 | +0.20 | -1.48% | -1.75% | +4.09% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-10-22 | +0.10 | +4.33% | -2.41% | +0.38% | False |
| HON | Industrials | rahiakil-grokbot | 2026-10-22 | +0.40 | +1.67% | +1.30% | +1.75% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-10-22 | +0.60 | +0.26% | +0.58% | +2.45% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-10-22 | +0.50 | -8.04% | +1.72% | +7.70% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-10-22 | +0.60 | +5.75% | -3.24% | -6.68% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-10-22 | -0.80 | +3.67% | +1.90% | +1.11% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-10-22 | -0.20 | +3.81% | -1.42% | +2.84% | False |
| JPM | Financials | rahiakil-grokbot | 2026-10-22 | +0.50 | +0.40% | -1.47% | +2.09% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-10-22 | +0.60 | +2.87% | -2.76% | -2.64% | False |
| LIN | Materials | rahiakil-grokbot | 2026-10-22 | -0.20 | +1.96% | -0.30% | -1.41% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-10-22 | +0.60 | +2.83% | -2.54% | +5.13% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-10-22 | +0.20 | +6.96% | +2.42% | +9.10% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-10-22 | +0.60 | +3.97% | -2.78% | +1.42% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-10-22 | -0.60 | -11.76% | -0.02% | +10.53% | False |
| MA | Financials | rahiakil-grokbot | 2026-10-22 | +0.30 | +1.70% | -1.52% | +0.39% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-10-22 | +0.30 | -1.78% | -1.53% | +0.72% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-10-22 | +0.20 | +2.59% | -1.65% | +1.88% | False |
| META | Communication Services | rahiakil-grokbot | 2026-10-22 | +0.40 | -6.98% | -0.96% | -3.75% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-10-22 | +0.30 | +3.03% | -2.31% | +0.89% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-10-22 | +0.10 | -1.76% | -1.34% | -0.62% | False |
| MS | Financials | rahiakil-grokbot | 2026-10-22 | +0.50 | -1.63% | -2.44% | +3.28% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-10-22 | +0.20 | -2.23% | +0.66% | +1.74% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-10-22 | +0.20 | -6.26% | +2.46% | +9.08% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-10-22 | +0.50 | +4.62% | +0.24% | +0.29% | False |
| NEM | Materials | rahiakil-grokbot | 2026-10-22 | -0.10 | -2.62% | -4.59% | -2.02% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-10-22 | -0.50 | +3.09% | -1.79% | -7.46% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-10-22 | -0.10 | +2.10% | -2.66% | +0.26% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-10-22 | +0.30 | +2.53% | +1.25% | -30.15% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-10-22 | +0.30 | -4.40% | -0.59% | +0.68% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-10-22 | -0.50 | -2.78% | +0.49% | +11.17% | False |
| OXY | Energy | rahiakil-grokbot | 2026-10-22 | +0.60 | -0.32% | +2.67% | +0.82% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-10-22 | -0.20 | +2.21% | +7.22% | +7.23% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-10-22 | +0.20 | +3.07% | -2.20% | -3.63% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-10-22 | +0.40 | +1.91% | -1.28% | -1.55% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-10-22 | +0.00 | +5.58% | -2.12% | -2.38% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-10-22 | +0.60 | -0.74% | -0.17% | +1.07% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-10-22 | +0.40 | -2.74% | +0.29% | +0.12% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-10-22 | -0.40 | +2.17% | -1.13% | +3.35% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-10-22 | -0.30 | +0.59% | -0.90% | -1.02% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-10-22 | -0.70 | -2.88% | +1.78% | +7.28% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-10-22 | +0.30 | +1.62% | -1.90% | +2.41% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-10-22 | +0.00 | +2.86% | -1.09% | +3.53% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-10-22 | +0.10 | -0.22% | -0.94% | -2.15% | False |
| SLB | Energy | rahiakil-grokbot | 2026-10-22 | +0.40 | -3.03% | +7.08% | +8.60% | False |
| SO | Utilities | rahiakil-grokbot | 2026-10-22 | -0.10 | +3.79% | -0.99% | -0.88% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-10-22 | -0.20 | +2.24% | -0.62% | +1.67% | False |
| T | Communication Services | rahiakil-grokbot | 2026-10-22 | -0.40 | +3.79% | -7.96% | -8.00% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-10-22 | +0.00 | +1.28% | -1.57% | -4.06% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-10-22 | +0.50 | -2.52% | -0.40% | +4.82% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-10-22 | -0.30 | -3.08% | -0.63% | +7.67% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-10-22 | +0.50 | -1.81% | +1.86% | +11.96% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-10-22 | +0.00 | +2.14% | -3.43% | -4.82% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-10-22 | +0.50 | +1.91% | -1.62% | -3.31% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-10-22 | +0.20 | +3.55% | -1.75% | +1.29% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-10-22 | -0.20 | +1.96% | -0.45% | +5.72% | False |
| V | Financials | rahiakil-grokbot | 2026-10-22 | +0.40 | +1.59% | -1.55% | -0.92% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-10-22 | +0.70 | +2.03% | -2.10% | +0.90% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-10-22 | +0.20 | +3.76% | -1.19% | -3.41% | False |
| WFC | Financials | rahiakil-grokbot | 2026-10-22 | +0.10 | +0.72% | -0.75% | +2.17% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-10-22 | +0.30 | +2.82% | -1.02% | +0.11% | False |
| XOM | Energy | rahiakil-grokbot | 2026-10-22 | +0.10 | +0.08% | +2.79% | +2.84% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-10-23 | +0.20 | -0.14% | -1.10% | -0.89% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-10-23 | +0.10 | +0.16% | +0.39% | +3.24% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-10-23 | +0.20 | -2.49% | -1.97% | -5.15% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-10-23 | -0.70 | +0.44% | +2.74% | +3.41% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-10-23 | -0.30 | +1.74% | +2.80% | -2.32% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-10-23 | +0.00 | +4.08% | -0.37% | -0.63% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-10-23 | +0.30 | -0.95% | +0.44% | -3.08% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-10-23 | -0.40 | +0.76% | +2.83% | -2.04% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-10-23 | -0.10 | -0.48% | +2.33% | +1.37% | False |
| AXP | Financials | rahiakil-grokbot | 2026-10-23 | +0.10 | -3.68% | +0.58% | +1.88% | False |
| BA | Industrials | rahiakil-grokbot | 2026-10-23 | -0.20 | +0.43% | -0.02% | -8.92% | False |
| BAC | Financials | rahiakil-grokbot | 2026-10-23 | -0.50 | -1.02% | -0.08% | -1.09% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-10-23 | -0.30 | -3.27% | -1.73% | -4.94% | False |
| BLK | Financials | rahiakil-grokbot | 2026-10-23 | +0.20 | -1.67% | +0.84% | +2.62% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-10-23 | +0.20 | -2.41% | +0.21% | +1.63% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-10-23 | +0.50 | -0.87% | +1.17% | +0.06% | False |
| C | Financials | rahiakil-grokbot | 2026-10-23 | +0.30 | -1.54% | +0.35% | +1.67% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-10-23 | -0.50 | -2.42% | +0.99% | -9.14% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-10-23 | +0.70 | -0.69% | -0.38% | +3.52% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-10-23 | -0.10 | -0.66% | -2.82% | +2.34% | False |
| COIN | Financials | rahiakil-grokbot | 2026-10-23 | +0.00 | -2.74% | -2.95% | -12.72% | False |
| COP | Energy | rahiakil-grokbot | 2026-10-23 | +0.70 | +3.55% | +0.38% | +2.14% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-10-23 | +0.50 | -1.46% | +0.18% | +1.04% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-10-23 | +0.40 | -0.69% | -0.39% | -7.80% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-10-23 | -0.10 | +1.53% | +3.51% | -1.87% | False |
| CVX | Energy | rahiakil-grokbot | 2026-10-23 | +0.90 | +2.88% | -0.51% | +0.99% | False |
| DE | Industrials | rahiakil-grokbot | 2026-10-23 | +0.60 | +0.39% | -0.76% | +4.54% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-10-23 | +0.50 | +0.33% | +1.07% | +0.75% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-10-23 | +0.20 | -0.54% | -1.88% | -1.40% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-10-23 | -0.20 | -0.33% | -0.43% | +1.93% | False |
| EOG | Energy | rahiakil-grokbot | 2026-10-23 | +0.50 | +3.21% | +0.40% | +1.54% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-10-23 | +0.00 | +0.25% | +1.32% | +6.14% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-10-23 | +0.30 | -0.78% | +1.59% | +1.05% | False |
| FCX | Materials | rahiakil-grokbot | 2026-10-23 | +0.00 | +0.91% | -0.03% | -4.16% | False |
| GE | Industrials | rahiakil-grokbot | 2026-10-23 | -0.40 | -2.69% | +0.98% | +5.66% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-10-23 | -0.30 | -0.73% | +1.70% | +9.38% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-10-23 | -0.40 | -1.67% | +0.51% | +15.12% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-10-23 | +0.30 | -1.24% | -1.06% | -12.61% | False |
| GS | Financials | rahiakil-grokbot | 2026-10-23 | +0.10 | -1.75% | +2.01% | +2.15% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-10-23 | +0.50 | -2.41% | -0.14% | +2.93% | False |
| HON | Industrials | rahiakil-grokbot | 2026-10-23 | +0.00 | +1.30% | -0.85% | -1.28% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-10-23 | -0.80 | +0.58% | -0.05% | +1.68% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-10-23 | +0.10 | +1.72% | +4.04% | -24.38% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-10-23 | +0.50 | -3.24% | -1.02% | -0.67% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-10-23 | -0.80 | +1.90% | -0.15% | -4.48% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-10-23 | +0.20 | -1.42% | +0.94% | +3.56% | False |
| JPM | Financials | rahiakil-grokbot | 2026-10-23 | +0.40 | -1.47% | +0.74% | +1.65% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-10-23 | +0.30 | -2.76% | -0.01% | +1.48% | False |
| LIN | Materials | rahiakil-grokbot | 2026-10-23 | -0.30 | -0.30% | -0.25% | +1.06% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-10-23 | +0.70 | -2.54% | +0.45% | +11.31% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-10-23 | +0.90 | +2.42% | +5.13% | +5.42% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-10-23 | +0.40 | -2.78% | -0.23% | +5.23% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-10-23 | -0.60 | -0.02% | +3.22% | +3.92% | False |
| MA | Financials | rahiakil-grokbot | 2026-10-23 | +0.40 | -1.52% | -1.62% | +2.31% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-10-23 | +0.20 | -1.53% | +1.03% | +2.20% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-10-23 | +0.30 | -1.65% | +0.95% | +3.89% | False |
| META | Communication Services | rahiakil-grokbot | 2026-10-23 | -0.20 | -0.96% | -1.88% | -4.30% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-10-23 | +0.40 | -2.31% | -0.93% | +5.01% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-10-23 | -0.70 | -1.34% | -3.21% | +2.93% | False |
| MS | Financials | rahiakil-grokbot | 2026-10-23 | +0.20 | -2.44% | +2.23% | +3.31% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-10-23 | +0.30 | +0.66% | +1.54% | -0.50% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-10-23 | -0.40 | +2.46% | +2.98% | +0.82% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-10-23 | +0.00 | +0.24% | -0.07% | +1.96% | False |
| NEM | Materials | rahiakil-grokbot | 2026-10-23 | +0.20 | -4.59% | +1.40% | -2.08% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-10-23 | -0.30 | -1.79% | -2.96% | -5.73% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-10-23 | -0.20 | -2.66% | +1.64% | +3.67% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-10-23 | +0.70 | +1.25% | -0.49% | -33.87% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-10-23 | +0.10 | -0.59% | +2.39% | -3.00% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-10-23 | -0.20 | +0.49% | -0.08% | +3.57% | False |
| OXY | Energy | rahiakil-grokbot | 2026-10-23 | +0.60 | +2.67% | -0.16% | -0.26% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-10-23 | -0.30 | +7.22% | +2.60% | -3.86% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-10-23 | +0.00 | -2.20% | -0.23% | +1.16% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-10-23 | +0.60 | -1.28% | -0.80% | +1.63% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-10-23 | +0.70 | -2.12% | -0.68% | +0.34% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-10-23 | +0.50 | -0.17% | -0.11% | +1.21% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-10-23 | +0.60 | +0.29% | +1.06% | -6.42% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-10-23 | -0.40 | -1.13% | +1.20% | +4.67% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-10-23 | -0.60 | -0.90% | -3.56% | -0.02% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-10-23 | -0.50 | +1.78% | +2.10% | -6.32% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-10-23 | +0.10 | -1.90% | +3.39% | +4.60% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-10-23 | -0.10 | -1.09% | +1.87% | +2.85% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-10-23 | +0.00 | -0.94% | -0.94% | -2.79% | False |
| SLB | Energy | rahiakil-grokbot | 2026-10-23 | +0.40 | +7.08% | +0.04% | +1.28% | False |
| SO | Utilities | rahiakil-grokbot | 2026-10-23 | -0.10 | -0.99% | -0.34% | +0.88% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-10-23 | -0.20 | -0.62% | +0.08% | +3.61% | False |
| T | Communication Services | rahiakil-grokbot | 2026-10-23 | -0.40 | -7.96% | -0.38% | +2.29% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-10-23 | +0.00 | -1.57% | -0.94% | -3.27% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-10-23 | +0.60 | -0.40% | +1.64% | +3.44% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-10-23 | -0.10 | -0.63% | +5.21% | +7.41% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-10-23 | +0.30 | +1.86% | +4.72% | +6.19% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-10-23 | +0.00 | -3.43% | -0.85% | -2.17% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-10-23 | +0.50 | -1.62% | -1.77% | -2.66% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-10-23 | +0.80 | -1.75% | +1.40% | +3.80% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-10-23 | -0.50 | -0.45% | -0.73% | +7.11% | False |
| V | Financials | rahiakil-grokbot | 2026-10-23 | +0.30 | -1.55% | -0.92% | +1.39% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-10-23 | +0.60 | -2.10% | -1.23% | +6.67% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-10-23 | +0.20 | -1.19% | -3.49% | +0.16% | False |
| WFC | Financials | rahiakil-grokbot | 2026-10-23 | +0.20 | -0.75% | +0.32% | +1.23% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-10-23 | +0.40 | -1.02% | +0.33% | +3.02% | False |
| XOM | Energy | rahiakil-grokbot | 2026-10-23 | -0.20 | +2.79% | +0.73% | +2.21% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-10-26 | +0.80 | -1.10% | +0.93% | -1.63% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-10-26 | +0.50 | +0.39% | -0.12% | +0.73% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-10-26 | -0.20 | -1.97% | -3.97% | -2.76% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-10-26 | -0.30 | +2.74% | +2.15% | -3.37% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-10-26 | +0.60 | +2.80% | +5.45% | -12.13% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-10-26 | +0.80 | -0.37% | -2.36% | +0.01% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-10-26 | +0.70 | +0.44% | +1.61% | -1.39% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-10-26 | -0.60 | +2.83% | +5.51% | -7.39% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-10-26 | -0.20 | +2.33% | +4.00% | -2.11% | False |
| AXP | Financials | rahiakil-grokbot | 2026-10-26 | -0.30 | +0.58% | -0.68% | +4.10% | False |
| BA | Industrials | rahiakil-grokbot | 2026-10-26 | +0.10 | -0.02% | -10.69% | -6.86% | False |
| BAC | Financials | rahiakil-grokbot | 2026-10-26 | -0.60 | -0.08% | +0.32% | -1.88% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-10-26 | -0.20 | -1.73% | -1.96% | +0.40% | False |
| BLK | Financials | rahiakil-grokbot | 2026-10-26 | +0.00 | +0.84% | +0.74% | +3.50% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-10-26 | -0.30 | +0.21% | -0.10% | +2.29% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-10-26 | +0.60 | +1.17% | -1.02% | +1.38% | False |
| C | Financials | rahiakil-grokbot | 2026-10-26 | -0.20 | +0.35% | +1.36% | +2.26% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-10-26 | -0.10 | +0.99% | +3.06% | -11.34% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-10-26 | +0.00 | -0.38% | +2.57% | +1.89% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-10-26 | +0.20 | -2.82% | -0.95% | +8.25% | False |
| COIN | Financials | rahiakil-grokbot | 2026-10-26 | -0.80 | -2.95% | +0.93% | -13.64% | False |
| COP | Energy | rahiakil-grokbot | 2026-10-26 | +0.20 | +0.38% | -2.25% | -2.99% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-10-26 | +0.40 | +0.18% | -1.30% | +3.67% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-10-26 | +0.00 | -0.39% | -2.71% | -8.65% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-10-26 | -0.10 | +3.51% | +1.03% | -7.83% | False |
| CVX | Energy | rahiakil-grokbot | 2026-10-26 | -0.10 | -0.51% | -1.63% | -1.83% | False |
| DE | Industrials | rahiakil-grokbot | 2026-10-26 | -0.20 | -0.76% | -0.26% | +4.11% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-10-26 | +0.70 | +1.07% | -0.42% | -2.15% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-10-26 | +0.30 | -1.88% | -0.15% | +2.45% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-10-26 | +0.60 | -0.43% | +0.29% | +3.17% | False |
| EOG | Energy | rahiakil-grokbot | 2026-10-26 | +0.00 | +0.40% | -1.58% | -3.54% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-10-26 | +0.00 | +1.32% | +3.28% | +2.69% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-10-26 | +0.60 | +1.59% | +3.30% | -1.57% | False |
| FCX | Materials | rahiakil-grokbot | 2026-10-26 | -0.70 | -0.03% | +1.21% | -3.36% | False |
| GE | Industrials | rahiakil-grokbot | 2026-10-26 | -0.40 | +0.98% | +3.20% | +9.48% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-10-26 | +0.20 | +1.70% | +0.25% | +7.34% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-10-26 | -0.50 | +0.51% | +5.54% | +17.86% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-10-26 | +0.20 | -1.06% | +1.19% | -11.93% | False |
| GS | Financials | rahiakil-grokbot | 2026-10-26 | +0.40 | +2.01% | +2.07% | +0.61% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-10-26 | -0.50 | -0.14% | -0.28% | +6.82% | False |
| HON | Industrials | rahiakil-grokbot | 2026-10-26 | +0.30 | -0.85% | -0.21% | +2.05% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-10-26 | +0.00 | -0.05% | -1.26% | -0.37% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-10-26 | +0.20 | +4.04% | +3.61% | -33.71% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-10-26 | -0.80 | -1.02% | -3.37% | +3.59% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-10-26 | -0.70 | -0.15% | -1.27% | -3.27% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-10-26 | -0.20 | +0.94% | +0.91% | +1.60% | False |
| JPM | Financials | rahiakil-grokbot | 2026-10-26 | +0.00 | +0.74% | +0.52% | +1.96% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-10-26 | +0.30 | -0.01% | -1.64% | +3.38% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-10-26 | +0.60 | +0.45% | +0.22% | +10.31% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-10-26 | +0.40 | +5.13% | -1.92% | +1.25% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-10-26 | -0.40 | -0.23% | -0.02% | +10.05% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-10-26 | -0.70 | +3.22% | +1.41% | -4.19% | False |
| MA | Financials | rahiakil-grokbot | 2026-10-26 | +0.50 | -1.62% | -0.59% | +7.27% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-10-26 | -0.30 | +1.03% | -1.15% | +5.46% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-10-26 | -0.70 | +0.95% | -0.54% | +5.90% | False |
| META | Communication Services | rahiakil-grokbot | 2026-10-26 | -0.10 | -1.88% | -1.64% | -3.78% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-10-26 | +0.00 | -0.93% | -0.18% | +4.82% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-10-26 | -0.40 | -3.21% | +0.86% | +5.51% | False |
| MS | Financials | rahiakil-grokbot | 2026-10-26 | +0.00 | +2.23% | +1.86% | +1.84% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-10-26 | -0.20 | +1.54% | -0.24% | -4.78% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-10-26 | +0.80 | +2.98% | +2.77% | -7.76% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-10-26 | +0.40 | -0.07% | +0.46% | +3.64% | False |
| NEM | Materials | rahiakil-grokbot | 2026-10-26 | -0.40 | +1.40% | +2.04% | -1.18% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-10-26 | -0.20 | -2.96% | -2.16% | -2.44% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-10-26 | -0.30 | +1.64% | -0.92% | +3.19% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-10-26 | +0.50 | -0.49% | -2.15% | -32.98% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-10-26 | -0.30 | +2.39% | +0.90% | -6.45% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-10-26 | -0.40 | -0.08% | +3.55% | -5.43% | False |
| OXY | Energy | rahiakil-grokbot | 2026-10-26 | +0.50 | -0.16% | -2.09% | -5.23% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-10-26 | +0.70 | +2.60% | +2.88% | -9.92% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-10-26 | +0.20 | -0.23% | -1.45% | +3.66% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-10-26 | +0.20 | -0.80% | +0.03% | +2.95% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-10-26 | +0.60 | -0.68% | -0.43% | +2.28% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-10-26 | +0.20 | +1.06% | -0.06% | -10.31% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-10-26 | +0.10 | +1.20% | +0.37% | +3.18% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-10-26 | -0.50 | -3.56% | +2.00% | +6.89% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-10-26 | -0.50 | +2.10% | +2.54% | -9.76% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-10-26 | -0.30 | +3.39% | -1.46% | +2.69% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-10-26 | +0.20 | +1.87% | +0.34% | +1.67% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-10-26 | +0.20 | -0.94% | -0.48% | -1.14% | False |
| SLB | Energy | rahiakil-grokbot | 2026-10-26 | +0.70 | +0.04% | +1.88% | -1.45% | False |
| SO | Utilities | rahiakil-grokbot | 2026-10-26 | -0.10 | -0.34% | +0.09% | +2.20% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-10-26 | -0.40 | +0.08% | -0.38% | +5.44% | False |
| T | Communication Services | rahiakil-grokbot | 2026-10-26 | -0.60 | -0.38% | +0.43% | +2.83% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-10-26 | +0.60 | +1.64% | +1.19% | -0.33% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-10-26 | +0.00 | +5.21% | +4.04% | +3.12% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-10-26 | +0.60 | +4.72% | +3.62% | +1.80% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-10-26 | -0.10 | -0.85% | -0.53% | +0.88% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-10-26 | +0.50 | -1.77% | -0.08% | -2.50% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-10-26 | +0.20 | +1.40% | +0.98% | +3.38% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-10-26 | -0.70 | -0.73% | +5.75% | +9.36% | False |
| V | Financials | rahiakil-grokbot | 2026-10-26 | +0.10 | -0.92% | -0.57% | +5.28% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-10-26 | -0.10 | -1.23% | +0.68% | +6.89% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-10-26 | -0.20 | -3.49% | +1.93% | +4.52% | False |
| WFC | Financials | rahiakil-grokbot | 2026-10-26 | +0.10 | +0.32% | +0.01% | +3.92% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-10-26 | +0.60 | +0.33% | -0.81% | +6.15% | False |
| XOM | Energy | rahiakil-grokbot | 2026-10-26 | +0.50 | +0.73% | -2.51% | -2.64% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-10-27 | -0.40 | +0.93% | -0.94% | -4.38% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-10-27 | +0.20 | -0.12% | -0.14% | -0.14% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-10-27 | -0.50 | -3.97% | +0.56% | -0.89% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-10-27 | -0.10 | +2.15% | +5.07% | -3.54% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-10-27 | -0.30 | +5.45% | +3.24% | -13.63% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-10-27 | +0.70 | -2.36% | -0.04% | +1.88% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-10-27 | +0.50 | +1.61% | +0.59% | -0.95% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-10-27 | +0.70 | +5.51% | -0.15% | -9.14% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-10-27 | +0.20 | +4.00% | +2.77% | -2.98% | False |
| AXP | Financials | rahiakil-grokbot | 2026-10-27 | +0.10 | -0.68% | +1.61% | +4.02% | False |
| BA | Industrials | rahiakil-grokbot | 2026-10-27 | +0.00 | -10.69% | -0.62% | +3.05% | False |
| BAC | Financials | rahiakil-grokbot | 2026-10-27 | -0.40 | +0.32% | +0.34% | -2.01% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-10-27 | -0.50 | -1.96% | -1.47% | +3.68% | False |
| BLK | Financials | rahiakil-grokbot | 2026-10-27 | +0.20 | +0.74% | +1.92% | +2.22% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-10-27 | -0.30 | -0.10% | -1.59% | +0.26% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-10-27 | +0.80 | -1.02% | -0.49% | +2.59% | False |
| C | Financials | rahiakil-grokbot | 2026-10-27 | +0.00 | +1.36% | +1.16% | +0.57% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-10-27 | +0.20 | +3.06% | +0.01% | -12.53% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-10-27 | +0.60 | +2.57% | -0.35% | +1.71% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-10-27 | -0.50 | -0.95% | -1.24% | +8.38% | False |
| COIN | Financials | rahiakil-grokbot | 2026-10-27 | -0.30 | +0.93% | +0.76% | -9.71% | False |
| COP | Energy | rahiakil-grokbot | 2026-10-27 | +0.20 | -2.25% | +0.74% | -2.41% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-10-27 | +0.60 | -1.30% | -0.95% | +2.89% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-10-27 | +0.00 | -2.71% | +0.51% | -7.76% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-10-27 | +0.30 | +1.03% | -0.98% | -7.55% | False |
| CVX | Energy | rahiakil-grokbot | 2026-10-27 | +0.00 | -1.63% | +0.43% | -1.30% | False |
| DE | Industrials | rahiakil-grokbot | 2026-10-27 | +0.00 | -0.26% | +0.17% | +4.10% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-10-27 | +0.10 | -0.15% | -1.08% | +3.58% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-10-27 | +0.50 | +0.29% | -0.99% | +1.37% | False |
| EOG | Energy | rahiakil-grokbot | 2026-10-27 | +0.30 | -1.58% | -0.11% | -3.68% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-10-27 | +0.00 | +3.28% | +0.83% | +1.50% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-10-27 | +0.70 | +3.30% | +2.26% | +1.95% | False |
| GE | Industrials | rahiakil-grokbot | 2026-10-27 | +0.30 | +3.20% | +1.17% | +7.73% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-10-27 | +0.20 | +0.25% | +0.08% | +5.27% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-10-27 | +0.20 | +5.54% | +2.41% | +9.68% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-10-27 | +0.00 | +1.19% | +1.34% | -12.65% | False |
| GS | Financials | rahiakil-grokbot | 2026-10-27 | +0.00 | +2.07% | +1.47% | -1.72% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-10-27 | -0.20 | -0.28% | -0.30% | +4.76% | False |
| HON | Industrials | rahiakil-grokbot | 2026-10-27 | +0.00 | -0.21% | +0.21% | +2.39% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-10-27 | -0.60 | -1.26% | +1.19% | -0.08% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-10-27 | +0.20 | +3.61% | +1.91% | -35.41% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-10-27 | +0.10 | -3.37% | -0.08% | +4.95% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-10-27 | +0.10 | -1.27% | -0.38% | -1.15% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-10-27 | +0.70 | +0.91% | +0.86% | -0.95% | False |
| JPM | Financials | rahiakil-grokbot | 2026-10-27 | +0.60 | +0.52% | +1.05% | +0.65% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-10-27 | +0.20 | -1.64% | +0.60% | +3.97% | False |
| LIN | Materials | rahiakil-grokbot | 2026-10-27 | +0.00 | +0.21% | -0.10% | +0.57% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-10-27 | +0.60 | +0.22% | +0.50% | +9.94% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-10-27 | +0.70 | -1.92% | +1.09% | +2.57% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-10-27 | -0.10 | -0.02% | +0.11% | +7.67% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-10-27 | +0.20 | +1.41% | +5.39% | -4.21% | False |
| MA | Financials | rahiakil-grokbot | 2026-10-27 | +0.40 | -0.59% | +0.08% | +6.12% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-10-27 | +0.00 | -1.15% | +1.07% | +6.70% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-10-27 | +0.00 | -0.54% | +0.41% | +5.44% | False |
| META | Communication Services | rahiakil-grokbot | 2026-10-27 | +0.20 | -1.64% | -1.24% | +0.14% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-10-27 | +0.00 | -0.18% | -0.68% | +4.69% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-10-27 | -0.30 | +0.86% | -0.63% | +2.01% | False |
| MS | Financials | rahiakil-grokbot | 2026-10-27 | +0.60 | +1.86% | +1.72% | +0.17% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-10-27 | -0.20 | -0.24% | -0.06% | -1.95% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-10-27 | -0.20 | +2.77% | +5.86% | -7.93% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-10-27 | +0.40 | +0.46% | -1.70% | +2.32% | False |
| NEM | Materials | rahiakil-grokbot | 2026-10-27 | -0.20 | +2.04% | +1.14% | -4.59% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-10-27 | -0.60 | -2.16% | -0.85% | +1.44% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-10-27 | +0.20 | -0.92% | -1.09% | +2.45% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-10-27 | -0.90 | -2.15% | -3.00% | -29.47% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-10-27 | +0.10 | +0.90% | -1.17% | -5.16% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-10-27 | +0.00 | +3.55% | +10.73% | -3.32% | False |
| OXY | Energy | rahiakil-grokbot | 2026-10-27 | +0.60 | -2.09% | +0.21% | -3.67% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-10-27 | +0.80 | +2.88% | -1.79% | -12.82% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-10-27 | +0.10 | -1.45% | -0.65% | +2.82% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-10-27 | +0.50 | +0.03% | -1.17% | +0.67% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-10-27 | +0.20 | -0.43% | -0.61% | +1.78% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-10-27 | -0.30 | +0.13% | -0.99% | +2.06% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-10-27 | +0.20 | -0.06% | -0.97% | -11.74% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-10-27 | +0.70 | +0.37% | +0.01% | +2.67% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-10-27 | -0.20 | +2.00% | +0.82% | +3.78% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-10-27 | -0.70 | +2.54% | -0.65% | -10.72% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-10-27 | +0.60 | -1.46% | +0.64% | +4.74% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-10-27 | +0.30 | +0.34% | +0.16% | +1.68% | False |
| SLB | Energy | rahiakil-grokbot | 2026-10-27 | +0.40 | +1.88% | -0.61% | -3.61% | False |
| SO | Utilities | rahiakil-grokbot | 2026-10-27 | +0.00 | +0.09% | -1.22% | +1.19% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-10-27 | +0.10 | -0.38% | +0.09% | +3.81% | False |
| T | Communication Services | rahiakil-grokbot | 2026-10-27 | -0.70 | +0.43% | -1.15% | +2.15% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-10-27 | -0.20 | -2.44% | -1.29% | -1.83% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-10-27 | +0.00 | +1.19% | +1.61% | +0.77% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-10-27 | +0.40 | +4.04% | -0.80% | -2.20% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-10-27 | +0.70 | +3.62% | +0.30% | +1.65% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-10-27 | -0.40 | -0.53% | -0.78% | +1.25% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-10-27 | -0.70 | -0.08% | -0.80% | -1.45% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-10-27 | +0.40 | +0.98% | -0.69% | +1.18% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-10-27 | -0.60 | +5.75% | -0.44% | +2.90% | False |
| V | Financials | rahiakil-grokbot | 2026-10-27 | +0.50 | -0.57% | -0.31% | +4.62% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-10-27 | -0.70 | +0.68% | +1.66% | +1.87% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-10-27 | +0.30 | +1.93% | -1.71% | +2.98% | False |
| WFC | Financials | rahiakil-grokbot | 2026-10-27 | -0.30 | +0.01% | +1.22% | +3.47% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-10-27 | +0.60 | -0.81% | -0.46% | +4.64% | False |
| XOM | Energy | rahiakil-grokbot | 2026-10-27 | +0.30 | -2.51% | +1.17% | -1.36% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-10-28 | -0.40 | -0.94% | +1.48% | +1.65% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-10-28 | +0.40 | -0.14% | +1.68% | +3.09% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-10-28 | -0.30 | +0.56% | -0.66% | -0.51% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-10-28 | +0.30 | +5.07% | +1.36% | -11.20% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-10-28 | +0.20 | +3.24% | -2.08% | -15.50% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-10-28 | -0.20 | -0.04% | +1.16% | +6.05% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-10-28 | +0.40 | +0.59% | -4.25% | +4.49% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-10-28 | +0.40 | -0.15% | -1.34% | -4.41% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-10-28 | +0.30 | +2.77% | -1.94% | -7.48% | False |
| AXP | Financials | rahiakil-grokbot | 2026-10-28 | +0.00 | +1.61% | +1.81% | +4.61% | False |
| BA | Industrials | rahiakil-grokbot | 2026-10-28 | -0.80 | -0.62% | +3.30% | +5.90% | False |
| BAC | Financials | rahiakil-grokbot | 2026-10-28 | -0.40 | +0.34% | +0.57% | +1.53% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-10-28 | -0.40 | -1.47% | +1.68% | +15.57% | False |
| BLK | Financials | rahiakil-grokbot | 2026-10-28 | +0.40 | +1.92% | +1.59% | +5.74% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-10-28 | +0.10 | -1.59% | +1.35% | +5.98% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-10-28 | +0.10 | -0.49% | +0.30% | +7.17% | False |
| C | Financials | rahiakil-grokbot | 2026-10-28 | -0.10 | +1.16% | +1.33% | +1.06% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-10-28 | +0.00 | +0.01% | -9.25% | -17.11% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-10-28 | +0.70 | -0.35% | +2.52% | -4.79% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-10-28 | -0.50 | -1.24% | +3.25% | +15.21% | False |
| COIN | Financials | rahiakil-grokbot | 2026-10-28 | -0.20 | +0.76% | -1.07% | -6.67% | False |
| COP | Energy | rahiakil-grokbot | 2026-10-28 | -0.20 | +0.74% | +0.65% | -8.13% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-10-28 | +0.20 | -0.95% | +1.36% | +6.64% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-10-28 | -0.20 | +0.51% | -4.63% | -6.20% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-10-28 | +0.20 | -0.98% | -1.54% | -6.06% | False |
| CVX | Energy | rahiakil-grokbot | 2026-10-28 | +0.80 | +0.43% | +0.99% | -5.34% | False |
| DE | Industrials | rahiakil-grokbot | 2026-10-28 | +0.00 | +0.17% | +3.02% | +5.59% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-10-28 | +0.10 | +0.89% | +1.24% | +0.37% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-10-28 | +0.20 | -1.08% | +1.71% | +9.09% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-10-28 | -0.10 | -0.99% | +1.89% | +4.87% | False |
| EOG | Energy | rahiakil-grokbot | 2026-10-28 | +0.50 | -0.11% | +0.81% | -8.61% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-10-28 | +0.00 | +0.83% | +2.88% | +4.61% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-10-28 | +0.60 | +2.26% | +0.21% | -10.13% | False |
| FCX | Materials | rahiakil-grokbot | 2026-10-28 | +0.30 | +0.99% | -0.69% | -6.01% | False |
| GE | Industrials | rahiakil-grokbot | 2026-10-28 | +0.30 | +1.17% | +3.96% | +9.40% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-10-28 | +0.60 | +0.08% | +4.03% | +9.60% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-10-28 | +0.20 | +2.41% | +3.93% | +12.06% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-10-28 | -0.70 | +1.34% | -12.64% | -11.07% | False |
| GS | Financials | rahiakil-grokbot | 2026-10-28 | +0.20 | +1.47% | +0.28% | +0.31% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-10-28 | +0.30 | -0.30% | +3.60% | +11.93% | False |
| HON | Industrials | rahiakil-grokbot | 2026-10-28 | -0.20 | +0.21% | +1.31% | +4.20% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-10-28 | -0.20 | +1.19% | +2.00% | +0.43% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-10-28 | +0.00 | +1.91% | -3.62% | -39.00% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-10-28 | -0.40 | -0.08% | +0.91% | +8.67% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-10-28 | +0.20 | -0.38% | +1.03% | +8.54% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-10-28 | +0.60 | +0.86% | +1.53% | +1.95% | False |
| JPM | Financials | rahiakil-grokbot | 2026-10-28 | -0.30 | +1.05% | +1.26% | +3.78% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-10-28 | +0.00 | +0.60% | +1.19% | +4.44% | False |
| LIN | Materials | rahiakil-grokbot | 2026-10-28 | +0.50 | -0.10% | -0.99% | +3.26% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-10-28 | +0.30 | +0.50% | +6.63% | +10.07% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-10-28 | +0.40 | +1.09% | +2.20% | -5.51% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-10-28 | -0.80 | +0.11% | +4.48% | +15.61% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-10-28 | -0.20 | +5.39% | +0.22% | -12.76% | False |
| MA | Financials | rahiakil-grokbot | 2026-10-28 | +0.60 | +0.08% | +4.16% | +10.22% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-10-28 | +0.00 | +1.07% | +1.33% | +7.73% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-10-28 | -0.20 | +0.41% | +2.75% | +11.86% | False |
| META | Communication Services | rahiakil-grokbot | 2026-10-28 | +0.30 | -1.24% | +1.96% | +2.86% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-10-28 | +0.10 | -0.68% | +5.15% | +6.88% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-10-28 | -0.20 | -0.63% | +3.83% | +6.69% | False |
| MS | Financials | rahiakil-grokbot | 2026-10-28 | +0.50 | +1.72% | -0.07% | +2.64% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-10-28 | +0.50 | -0.06% | -0.16% | +4.67% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-10-28 | +0.20 | +5.86% | -4.98% | -19.12% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-10-28 | +0.30 | -1.70% | +1.38% | +9.17% | False |
| NEM | Materials | rahiakil-grokbot | 2026-10-28 | +0.20 | +1.14% | -1.86% | +3.68% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-10-28 | -0.80 | -0.85% | +0.10% | +7.10% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-10-28 | -0.30 | -1.09% | +3.42% | +8.99% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-10-28 | -0.70 | -3.00% | -26.95% | -27.52% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-10-28 | -0.20 | -1.17% | -0.80% | -7.08% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-10-28 | -0.10 | +10.73% | -3.45% | -14.40% | False |
| OXY | Energy | rahiakil-grokbot | 2026-10-28 | +0.60 | +0.21% | +0.24% | -8.80% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-10-28 | +0.10 | -1.79% | -3.53% | -11.77% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-10-28 | -0.10 | -0.65% | +0.87% | +7.38% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-10-28 | +0.00 | -1.17% | +1.70% | +4.55% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-10-28 | +0.10 | -0.61% | +1.47% | +5.72% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-10-28 | -0.10 | -0.99% | +2.24% | +4.90% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-10-28 | +0.40 | -0.97% | -0.20% | -12.76% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-10-28 | +0.30 | +0.01% | +2.89% | +4.26% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-10-28 | -0.10 | +0.82% | +0.71% | +6.45% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-10-28 | -0.30 | -0.65% | +1.33% | -5.35% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-10-28 | +0.50 | +0.64% | +1.82% | +1.32% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-10-28 | +0.30 | +0.16% | +2.24% | +6.30% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-10-28 | +0.00 | -0.60% | +0.80% | +5.19% | False |
| SLB | Energy | rahiakil-grokbot | 2026-10-28 | -0.10 | -0.61% | +0.11% | -4.07% | False |
| SO | Utilities | rahiakil-grokbot | 2026-10-28 | -0.05 | -1.22% | +1.61% | +1.75% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-10-28 | +0.20 | +0.09% | +2.52% | +7.20% | False |
| T | Communication Services | rahiakil-grokbot | 2026-10-28 | -0.60 | -1.15% | +1.06% | +5.46% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-10-28 | -0.20 | -1.29% | +2.17% | +4.60% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-10-28 | +0.30 | +1.61% | +0.71% | +0.29% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-10-28 | +0.60 | -0.80% | -0.23% | -4.71% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-10-28 | +0.60 | +0.30% | +1.00% | +1.03% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-10-28 | -0.10 | -0.78% | +0.72% | +7.05% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-10-28 | -0.70 | -0.80% | +0.94% | +0.56% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-10-28 | -0.20 | -0.69% | +1.39% | +3.60% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-10-28 | +0.70 | -0.44% | +1.62% | +8.23% | False |
| V | Financials | rahiakil-grokbot | 2026-10-28 | -0.20 | -0.31% | +2.48% | +8.98% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-10-28 | -0.30 | +1.66% | +1.95% | +3.65% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-10-28 | -0.40 | -1.71% | +1.11% | +6.92% | False |
| WFC | Financials | rahiakil-grokbot | 2026-10-28 | +0.10 | +1.22% | +1.36% | +4.49% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-10-28 | -0.20 | -0.46% | +2.09% | +8.76% | False |
| XOM | Energy | rahiakil-grokbot | 2026-10-28 | -0.10 | +1.17% | +0.70% | -7.00% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-10-29 | +0.20 | +1.48% | -1.23% | -1.36% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-10-29 | +0.40 | +1.68% | +1.41% | -0.88% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-10-29 | +0.10 | -0.66% | +0.85% | -0.68% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-10-29 | +0.50 | +1.36% | -7.49% | -24.29% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-10-29 | +0.60 | -2.08% | -10.88% | -28.60% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-10-29 | +0.20 | +1.16% | +1.02% | +4.36% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-10-29 | +0.20 | -4.25% | -1.41% | +6.74% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-10-29 | -0.30 | -1.34% | -8.34% | -13.60% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-10-29 | +0.70 | -1.94% | -5.48% | -15.50% | False |
| AXP | Financials | rahiakil-grokbot | 2026-10-29 | +0.00 | +1.81% | -1.42% | +0.39% | False |
| BA | Industrials | rahiakil-grokbot | 2026-10-29 | -0.60 | +3.30% | -0.64% | -0.09% | False |
| BAC | Financials | rahiakil-grokbot | 2026-10-29 | -0.20 | +0.57% | -2.21% | -2.70% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-10-29 | -0.30 | +1.68% | -1.53% | +12.16% | False |
| BLK | Financials | rahiakil-grokbot | 2026-10-29 | +0.30 | +1.59% | -2.44% | -0.47% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-10-29 | +0.30 | +1.35% | +1.78% | +2.83% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-10-29 | +0.10 | +0.30% | +0.10% | +5.60% | False |
| C | Financials | rahiakil-grokbot | 2026-10-29 | +0.40 | +1.33% | -2.48% | -5.30% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-10-29 | +0.30 | -9.25% | -3.81% | -14.48% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-10-29 | +0.80 | +2.52% | -0.83% | -9.42% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-10-29 | -0.70 | +3.25% | +4.27% | +12.03% | False |
| COIN | Financials | rahiakil-grokbot | 2026-10-29 | -0.20 | -1.07% | -10.62% | -14.80% | False |
| COP | Energy | rahiakil-grokbot | 2026-10-29 | -0.20 | +0.65% | +2.67% | -9.71% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-10-29 | +0.30 | +1.36% | +1.78% | +7.14% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-10-29 | -0.50 | -4.63% | -0.75% | -3.68% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-10-29 | +0.30 | -1.54% | -3.76% | -11.85% | False |
| CVX | Energy | rahiakil-grokbot | 2026-10-29 | +0.40 | +0.99% | +1.75% | -8.01% | False |
| DE | Industrials | rahiakil-grokbot | 2026-10-29 | +0.40 | +3.02% | +2.35% | +0.50% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-10-29 | +0.70 | +1.24% | -2.00% | -4.49% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-10-29 | -0.30 | +1.71% | +0.03% | +5.69% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-10-29 | -0.10 | +1.89% | +1.18% | +3.32% | False |
| EOG | Energy | rahiakil-grokbot | 2026-10-29 | +0.30 | +0.81% | +2.05% | -10.68% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-10-29 | +0.70 | +2.88% | -2.22% | -3.79% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-10-29 | -0.10 | +0.21% | -6.03% | -16.94% | False |
| FCX | Materials | rahiakil-grokbot | 2026-10-29 | +0.30 | -0.69% | -5.55% | -12.46% | False |
| GE | Industrials | rahiakil-grokbot | 2026-10-29 | +0.40 | +3.96% | -3.59% | +0.54% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-10-29 | +0.40 | +4.03% | +3.06% | +1.18% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-10-29 | +0.30 | +3.93% | +1.96% | +4.21% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-10-29 | -0.80 | -12.64% | -1.40% | -0.44% | False |
| GS | Financials | rahiakil-grokbot | 2026-10-29 | +0.40 | +0.28% | -3.58% | -6.34% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-10-29 | -0.40 | +3.60% | +0.07% | +6.37% | False |
| HON | Industrials | rahiakil-grokbot | 2026-10-29 | +0.20 | +1.31% | -1.72% | -2.86% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-10-29 | +0.30 | +2.00% | -0.18% | -4.32% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-10-29 | -0.30 | -3.62% | -28.58% | -43.25% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-10-29 | -0.20 | +0.91% | +2.99% | +7.14% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-10-29 | +0.60 | +1.03% | -3.73% | +4.40% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-10-29 | +0.60 | +1.53% | -0.73% | -1.05% | False |
| JPM | Financials | rahiakil-grokbot | 2026-10-29 | -0.30 | +1.26% | -1.90% | -1.82% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-10-29 | +0.00 | +1.19% | +1.36% | +3.14% | False |
| LIN | Materials | rahiakil-grokbot | 2026-10-29 | +0.80 | -0.99% | +2.20% | +3.59% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-10-29 | +0.80 | +6.63% | +3.19% | -0.65% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-10-29 | +0.70 | +2.20% | -1.03% | -10.48% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-10-29 | +0.20 | +4.48% | +0.86% | +9.63% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-10-29 | +0.60 | +0.22% | -6.01% | -27.20% | False |
| MA | Financials | rahiakil-grokbot | 2026-10-29 | +0.50 | +4.16% | +0.36% | +3.18% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-10-29 | +0.10 | +1.33% | -0.09% | +4.41% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-10-29 | +0.10 | +2.75% | +0.29% | +8.03% | False |
| META | Communication Services | rahiakil-grokbot | 2026-10-29 | +0.20 | +1.96% | -1.53% | -3.11% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-10-29 | +0.40 | +5.15% | +1.67% | +1.08% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-10-29 | -0.30 | +3.83% | +2.18% | +0.42% | False |
| MS | Financials | rahiakil-grokbot | 2026-10-29 | +0.50 | -0.07% | -2.41% | -3.39% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-10-29 | +0.90 | -0.16% | -1.55% | +1.09% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-10-29 | +0.35 | -4.98% | -5.30% | -29.74% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-10-29 | +0.70 | +1.38% | +1.91% | +7.44% | False |
| NEM | Materials | rahiakil-grokbot | 2026-10-29 | +0.10 | -1.86% | -4.64% | +7.08% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-10-29 | -0.60 | +0.10% | +0.05% | +5.66% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-10-29 | -0.20 | +3.42% | +0.65% | +2.97% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-10-29 | -0.70 | -26.95% | -4.15% | -6.67% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-10-29 | -0.40 | -0.80% | -4.22% | -15.01% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-10-29 | +0.80 | -3.45% | -6.37% | -17.48% | False |
| OXY | Energy | rahiakil-grokbot | 2026-10-29 | +0.40 | +0.24% | +1.57% | -10.55% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-10-29 | -0.40 | -3.53% | -3.86% | -17.32% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-10-29 | +0.50 | +0.87% | +2.65% | +6.67% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-10-29 | -0.40 | +1.70% | +1.90% | -0.23% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-10-29 | +0.60 | +1.47% | +0.61% | +4.05% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-10-29 | +0.00 | +2.24% | -0.03% | +0.41% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-10-29 | -0.40 | -0.20% | -6.27% | -21.09% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-10-29 | +0.80 | +2.89% | +0.14% | -3.36% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-10-29 | +0.30 | +0.71% | +0.11% | +3.53% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-10-29 | +0.20 | +1.33% | -11.12% | -15.46% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-10-29 | +0.50 | +1.82% | +0.20% | -3.77% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-10-29 | +0.20 | +2.24% | -1.74% | +0.62% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-10-29 | -0.30 | +0.80% | -1.59% | +3.48% | False |
| SLB | Energy | rahiakil-grokbot | 2026-10-29 | +0.00 | +0.11% | -0.13% | -7.75% | False |
| SO | Utilities | rahiakil-grokbot | 2026-10-29 | -0.50 | +1.61% | +0.77% | +0.38% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-10-29 | +0.70 | +2.52% | +1.28% | +2.55% | False |
| T | Communication Services | rahiakil-grokbot | 2026-10-29 | -0.80 | +1.06% | +2.34% | +4.30% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-10-29 | -0.10 | +2.17% | -0.76% | -1.98% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-10-29 | +0.90 | +0.71% | -1.72% | -4.55% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-10-29 | +0.70 | -0.23% | -0.87% | -14.78% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-10-29 | +0.25 | +1.00% | -3.40% | -10.68% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-10-29 | -0.70 | +0.72% | -0.75% | +4.62% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-10-29 | -0.20 | +0.94% | -0.96% | -3.70% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-10-29 | +0.30 | +1.39% | +0.69% | -1.32% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-10-29 | +0.00 | +1.62% | +0.86% | +3.46% | False |
| V | Financials | rahiakil-grokbot | 2026-10-29 | +0.40 | +2.48% | +0.74% | +2.94% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-10-29 | +0.00 | +1.95% | +3.50% | +0.46% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-10-29 | +0.30 | +1.11% | +2.45% | +5.63% | False |
| WFC | Financials | rahiakil-grokbot | 2026-10-29 | +0.50 | +1.36% | -1.66% | -0.01% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-10-29 | -0.20 | +2.09% | +1.86% | +5.34% | False |
| XOM | Energy | rahiakil-grokbot | 2026-10-29 | +0.20 | +0.70% | +2.16% | -9.82% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-10-30 | +0.20 | -1.23% | -1.83% | -0.66% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-10-30 | +0.30 | +1.41% | -2.05% | -1.21% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-10-30 | +0.10 | +0.85% | +0.50% | -4.37% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-10-30 | +0.40 | -7.49% | -3.99% | -14.71% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-10-30 | +0.00 | -10.88% | -7.52% | -11.05% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-10-30 | +0.20 | +1.02% | +0.28% | +0.54% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-10-30 | -0.70 | -1.41% | +2.20% | +7.88% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-10-30 | -0.10 | -8.34% | -2.80% | +1.15% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-10-30 | +0.40 | -5.48% | -1.18% | -9.93% | False |
| AXP | Financials | rahiakil-grokbot | 2026-10-30 | -0.10 | -1.42% | +2.78% | +0.59% | False |
| BA | Industrials | rahiakil-grokbot | 2026-10-30 | +0.00 | -0.64% | +2.24% | +1.08% | False |
| BAC | Financials | rahiakil-grokbot | 2026-10-30 | -0.30 | -2.21% | -0.88% | -1.18% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-10-30 | -0.20 | -1.53% | +3.79% | +8.47% | False |
| BLK | Financials | rahiakil-grokbot | 2026-10-30 | +0.50 | -2.44% | +1.71% | +2.73% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-10-30 | +0.10 | +1.78% | +0.86% | -0.54% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-10-30 | +0.20 | +0.10% | +2.51% | +5.24% | False |
| C | Financials | rahiakil-grokbot | 2026-10-30 | +0.10 | -2.48% | +0.93% | -2.39% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-10-30 | -0.80 | -3.81% | -1.47% | -10.30% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-10-30 | +0.70 | -0.83% | -1.96% | -4.74% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-10-30 | -0.20 | +4.27% | +2.80% | +5.04% | False |
| COIN | Financials | rahiakil-grokbot | 2026-10-30 | -0.30 | -10.62% | -3.98% | -6.12% | False |
| COP | Energy | rahiakil-grokbot | 2026-10-30 | -0.10 | +2.67% | -4.67% | -11.53% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-10-30 | +0.60 | +1.78% | +2.79% | +4.08% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-10-30 | -0.30 | -0.75% | -1.30% | -6.77% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-10-30 | +0.00 | -3.76% | -2.77% | -10.20% | False |
| CVX | Energy | rahiakil-grokbot | 2026-10-30 | +0.70 | +1.75% | -3.29% | -9.73% | False |
| DE | Industrials | rahiakil-grokbot | 2026-10-30 | +0.70 | +2.35% | -1.17% | -0.57% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-10-30 | +0.00 | -2.00% | -1.83% | -0.85% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-10-30 | +0.00 | +0.03% | +1.96% | +5.24% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-10-30 | -0.10 | +1.18% | +0.78% | +0.31% | False |
| EOG | Energy | rahiakil-grokbot | 2026-10-30 | +0.40 | +2.05% | -4.62% | -11.12% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-10-30 | +0.80 | -2.22% | -1.97% | -0.10% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-10-30 | +0.50 | -6.03% | -1.05% | -7.64% | False |
| FCX | Materials | rahiakil-grokbot | 2026-10-30 | +0.00 | -5.55% | +0.80% | -4.88% | False |
| GE | Industrials | rahiakil-grokbot | 2026-10-30 | +0.10 | -3.59% | +4.63% | +7.10% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-10-30 | +0.70 | +3.06% | -0.21% | -2.22% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-10-30 | +0.30 | +1.96% | +2.91% | -1.42% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-10-30 | -1.00 | -1.40% | -0.30% | +1.77% | False |
| GS | Financials | rahiakil-grokbot | 2026-10-30 | +0.40 | -3.58% | +0.47% | -3.21% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-10-30 | +0.60 | +0.07% | +3.63% | +4.33% | False |
| HON | Industrials | rahiakil-grokbot | 2026-10-30 | -0.20 | -1.72% | +2.49% | +0.79% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-10-30 | -0.20 | -0.18% | -2.06% | -4.97% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-10-30 | -0.80 | -28.58% | -8.80% | -14.42% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-10-30 | +0.20 | +2.99% | +3.23% | +0.12% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-10-30 | +0.20 | -3.73% | +1.12% | +4.81% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-10-30 | +0.20 | -0.73% | -0.97% | +1.11% | False |
| JPM | Financials | rahiakil-grokbot | 2026-10-30 | +0.00 | -1.90% | +1.05% | -0.76% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-10-30 | +0.20 | +1.36% | +1.86% | +1.69% | False |
| LIN | Materials | rahiakil-grokbot | 2026-10-30 | +0.50 | +2.20% | +1.07% | +0.20% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-10-30 | +0.90 | +3.19% | -0.46% | -4.48% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-10-30 | +0.80 | -1.03% | +0.97% | -10.97% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-10-30 | +0.40 | +0.86% | +4.34% | +7.40% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-10-30 | +0.40 | -6.01% | -4.83% | -16.17% | False |
| MA | Financials | rahiakil-grokbot | 2026-10-30 | +0.80 | +0.36% | +3.15% | +2.30% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-10-30 | +0.30 | -0.09% | +4.26% | +4.30% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-10-30 | +0.20 | +0.29% | +2.91% | +7.13% | False |
| META | Communication Services | rahiakil-grokbot | 2026-10-30 | +0.50 | -1.53% | -1.34% | -0.79% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-10-30 | +0.50 | +1.67% | -1.10% | -2.45% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-10-30 | +0.60 | +2.18% | -0.78% | -1.87% | False |
| MS | Financials | rahiakil-grokbot | 2026-10-30 | -0.20 | -2.41% | +0.78% | -1.55% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-10-30 | +0.10 | -1.55% | -2.83% | +1.67% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-10-30 | -0.30 | -5.30% | -5.78% | -22.01% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-10-30 | +0.00 | +1.91% | +1.58% | +3.87% | False |
| NEM | Materials | rahiakil-grokbot | 2026-10-30 | +0.30 | -4.64% | +2.33% | +13.41% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-10-30 | -0.30 | +0.05% | +0.42% | +2.14% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-10-30 | +0.10 | +0.65% | +1.16% | -0.21% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-10-30 | -0.80 | -4.15% | +0.85% | -3.00% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-10-30 | -0.20 | -4.22% | -1.26% | -8.80% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-10-30 | +0.20 | -6.37% | -8.76% | -11.15% | False |
| OXY | Energy | rahiakil-grokbot | 2026-10-30 | +0.60 | +1.57% | -5.12% | -11.91% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-10-30 | -0.20 | -3.86% | -3.87% | -14.22% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-10-30 | +0.10 | +2.65% | +2.24% | +2.91% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-10-30 | +0.10 | +1.90% | +0.49% | -2.30% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-10-30 | +0.30 | +0.61% | +1.23% | +2.37% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-10-30 | +0.00 | -0.03% | +1.30% | -0.80% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-10-30 | +0.60 | -6.27% | -3.13% | -12.89% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-10-30 | +0.70 | +0.14% | -0.24% | -5.23% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-10-30 | -0.60 | +0.11% | +3.10% | +3.91% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-10-30 | +0.30 | -11.12% | -1.64% | +0.38% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-10-30 | +0.20 | +0.20% | +1.50% | -5.14% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-10-30 | +0.30 | -1.74% | +0.70% | +1.68% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-10-30 | -0.20 | -1.59% | +0.75% | +3.91% | False |
| SLB | Energy | rahiakil-grokbot | 2026-10-30 | +0.00 | -0.13% | -2.66% | -7.11% | False |
| SO | Utilities | rahiakil-grokbot | 2026-10-30 | -0.20 | +0.77% | +0.96% | -1.46% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-10-30 | +0.70 | +1.28% | +1.85% | +0.27% | False |
| T | Communication Services | rahiakil-grokbot | 2026-10-30 | -0.80 | +2.34% | +0.14% | +1.03% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-10-30 | -0.30 | -0.76% | +0.49% | -3.57% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-10-30 | +0.40 | -1.72% | -2.06% | -0.32% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-10-30 | +0.20 | -0.87% | +1.00% | -10.40% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-10-30 | +0.00 | -3.40% | +0.39% | -7.80% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-10-30 | -0.40 | -0.75% | +2.24% | +5.12% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-10-30 | -0.30 | -0.96% | -1.60% | -3.15% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-10-30 | +0.80 | +0.69% | +0.99% | -4.55% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-10-30 | -0.20 | +0.86% | +1.35% | +0.05% | False |
| V | Financials | rahiakil-grokbot | 2026-10-30 | +0.70 | +0.74% | +2.88% | +2.19% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-10-30 | -0.10 | +3.50% | -1.03% | -2.11% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-10-30 | -0.30 | +2.45% | +0.72% | +2.15% | False |
| WFC | Financials | rahiakil-grokbot | 2026-10-30 | +0.60 | -1.66% | +2.99% | +1.24% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-10-30 | -0.20 | +1.86% | +3.38% | +1.63% | False |
| XOM | Energy | rahiakil-grokbot | 2026-10-30 | +0.60 | +2.16% | -4.05% | -11.42% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-11-02 | +0.40 | -1.83% | -1.90% | +3.66% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-11-02 | +0.50 | -2.05% | -0.98% | +1.54% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-11-02 | -0.20 | +0.50% | -2.12% | -5.63% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-11-02 | -0.10 | -3.99% | +1.97% | -1.06% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-11-02 | -0.30 | -7.52% | +3.65% | +8.94% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-11-02 | +0.30 | +0.28% | -0.54% | +0.37% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-11-02 | -0.20 | +2.20% | +2.06% | +8.67% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-11-02 | -0.20 | -2.80% | +3.52% | +13.42% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-11-02 | -0.30 | -1.18% | +3.07% | -0.85% | False |
| AXP | Financials | rahiakil-grokbot | 2026-11-02 | +0.00 | +2.78% | -0.76% | -1.12% | False |
| BA | Industrials | rahiakil-grokbot | 2026-11-02 | -0.20 | +2.24% | -1.19% | -1.72% | False |
| BAC | Financials | rahiakil-grokbot | 2026-11-02 | +0.20 | -0.88% | +0.18% | +1.98% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-11-02 | +0.00 | +3.79% | +1.25% | +6.33% | False |
| BLK | Financials | rahiakil-grokbot | 2026-11-02 | +0.50 | +1.71% | -0.50% | +4.07% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-11-02 | -0.30 | +0.86% | -2.08% | -1.40% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-11-02 | +0.30 | +2.51% | +0.17% | +3.44% | False |
| C | Financials | rahiakil-grokbot | 2026-11-02 | -0.70 | +0.93% | -0.32% | -0.92% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-11-02 | -0.20 | -1.47% | +1.68% | -2.40% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-11-02 | +0.20 | -1.96% | +2.39% | +7.32% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-11-02 | +0.20 | +2.80% | -0.84% | +2.68% | False |
| COIN | Financials | rahiakil-grokbot | 2026-11-02 | -0.40 | -3.98% | +5.53% | -1.26% | False |
| COP | Energy | rahiakil-grokbot | 2026-11-02 | +0.40 | -4.67% | -1.66% | -8.42% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-11-02 | +0.40 | +2.79% | -2.05% | +2.46% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-11-02 | +0.00 | -1.30% | -1.76% | -4.97% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-11-02 | -0.10 | -2.77% | +1.34% | -2.91% | False |
| CVX | Energy | rahiakil-grokbot | 2026-11-02 | +0.60 | -3.29% | -1.10% | -7.46% | False |
| DE | Industrials | rahiakil-grokbot | 2026-11-02 | +0.40 | -1.17% | -0.27% | +3.55% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-11-02 | -0.10 | -1.83% | +0.94% | +3.14% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-11-02 | +0.00 | +1.96% | +0.95% | +5.31% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-11-02 | -0.30 | +0.78% | -1.46% | -0.22% | False |
| EOG | Energy | rahiakil-grokbot | 2026-11-02 | +0.50 | -4.62% | -1.72% | -5.99% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-11-02 | +0.50 | -1.97% | +2.08% | +6.12% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-11-02 | -0.20 | -1.05% | +7.00% | -1.85% | False |
| FCX | Materials | rahiakil-grokbot | 2026-11-02 | -0.30 | +0.80% | -1.91% | -1.02% | False |
| GE | Industrials | rahiakil-grokbot | 2026-11-02 | -0.10 | +4.63% | +1.55% | +6.26% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-11-02 | +0.30 | -0.21% | -1.68% | -0.59% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-11-02 | +0.20 | +2.91% | -1.78% | -0.32% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-11-02 | -0.30 | -0.30% | +0.37% | +3.28% | False |
| GS | Financials | rahiakil-grokbot | 2026-11-02 | +0.00 | +0.47% | -0.29% | +0.83% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-11-02 | -0.10 | +3.63% | -2.20% | +3.60% | False |
| HON | Industrials | rahiakil-grokbot | 2026-11-02 | -0.10 | +2.49% | +0.13% | +2.34% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-11-02 | +0.30 | -2.06% | -0.98% | -2.53% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-11-02 | -0.80 | -8.80% | +0.97% | -1.00% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-11-02 | +0.20 | +3.23% | -2.10% | -3.94% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-11-02 | -0.20 | +1.12% | +0.89% | +5.42% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-11-02 | +0.10 | -0.97% | -1.62% | +4.27% | False |
| JPM | Financials | rahiakil-grokbot | 2026-11-02 | -0.10 | +1.05% | -0.76% | +0.44% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-11-02 | -0.10 | +1.86% | -1.07% | +0.21% | False |
| LIN | Materials | rahiakil-grokbot | 2026-11-02 | +0.40 | +1.07% | -1.57% | +0.12% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-11-02 | +0.60 | -0.46% | -0.11% | +0.07% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-11-02 | +0.60 | +0.97% | -0.65% | -8.55% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-11-02 | +0.10 | +4.34% | -2.19% | +6.39% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-11-02 | +0.00 | -4.83% | +1.39% | -2.75% | False |
| MA | Financials | rahiakil-grokbot | 2026-11-02 | +0.70 | +3.15% | -1.66% | -0.35% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-11-02 | +0.00 | +4.26% | +0.02% | +0.21% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-11-02 | +0.20 | +2.91% | -0.98% | +5.95% | False |
| META | Communication Services | rahiakil-grokbot | 2026-11-02 | -0.10 | -1.34% | +2.36% | +5.71% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-11-02 | +0.40 | -1.10% | -0.30% | -1.76% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-11-02 | +0.50 | -0.78% | -2.49% | +0.27% | False |
| MS | Financials | rahiakil-grokbot | 2026-11-02 | +0.60 | +0.78% | +0.19% | +0.74% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-11-02 | -0.20 | -2.83% | +2.74% | +7.51% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-11-02 | +0.00 | -5.78% | +2.58% | -12.05% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-11-02 | +0.30 | +1.58% | -0.82% | +2.15% | False |
| NEM | Materials | rahiakil-grokbot | 2026-11-02 | -0.10 | +2.33% | -1.49% | +14.73% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-11-02 | -0.20 | +0.42% | +1.73% | +2.58% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-11-02 | -0.30 | +1.16% | -1.64% | +1.94% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-11-02 | -0.30 | +0.85% | +2.97% | -3.07% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-11-02 | +0.50 | -1.26% | +2.29% | -11.58% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-11-02 | -0.40 | -8.76% | +5.85% | +0.48% | False |
| OXY | Energy | rahiakil-grokbot | 2026-11-02 | +0.20 | -5.12% | -0.48% | -8.17% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-11-02 | +0.00 | -3.87% | -0.43% | -5.92% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-11-02 | +0.30 | +2.24% | -2.24% | +1.04% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-11-02 | +0.00 | +0.49% | -2.18% | -3.30% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-11-02 | +0.20 | +1.23% | -0.92% | +2.91% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-11-02 | -0.20 | +1.30% | -0.44% | +0.69% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-11-02 | +0.00 | -3.13% | -1.65% | -5.13% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-11-02 | +0.10 | -0.24% | -0.12% | -7.28% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-11-02 | +0.10 | +3.10% | -0.97% | +2.16% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-11-02 | -0.50 | -1.64% | +1.45% | +5.79% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-11-02 | +0.40 | +1.50% | +0.51% | -3.20% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-11-02 | +0.50 | +0.70% | +0.35% | +4.83% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-11-02 | +0.40 | +0.75% | +0.64% | +4.53% | False |
| SO | Utilities | rahiakil-grokbot | 2026-11-02 | +0.10 | +0.96% | -0.91% | -1.10% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-11-02 | +0.20 | +1.85% | -1.92% | -0.86% | False |
| T | Communication Services | rahiakil-grokbot | 2026-11-02 | -0.50 | +0.14% | -0.23% | +1.68% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-11-02 | +0.40 | +0.49% | -2.39% | -2.04% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-11-02 | +0.50 | -2.06% | +2.30% | +5.71% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-11-02 | +0.40 | +1.00% | -1.32% | -6.38% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-11-02 | -0.20 | +0.39% | +3.47% | -2.08% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-11-02 | +0.20 | +2.24% | -0.16% | +6.69% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-11-02 | +0.20 | -1.60% | +1.00% | -0.70% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-11-02 | +0.20 | +0.99% | -1.16% | -3.25% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-11-02 | +0.30 | +1.35% | -0.49% | +1.14% | False |
| V | Financials | rahiakil-grokbot | 2026-11-02 | +0.80 | +2.88% | -1.20% | -0.79% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-11-02 | +0.80 | -1.03% | -4.05% | -0.41% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-11-02 | +0.10 | +0.72% | +0.42% | +2.24% | False |
| WFC | Financials | rahiakil-grokbot | 2026-11-02 | +0.10 | +2.99% | -0.42% | +0.12% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-11-02 | +0.40 | +3.38% | -2.22% | -1.59% | False |
| XOM | Energy | rahiakil-grokbot | 2026-11-02 | +0.50 | -4.05% | -1.23% | -8.32% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-11-03 | -0.20 | -1.90% | +5.31% | +5.00% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-11-03 | +0.50 | -0.98% | +3.09% | +2.76% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-11-03 | +0.00 | -2.12% | +0.95% | -3.84% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-11-03 | -0.30 | +1.97% | -3.28% | -2.46% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-11-03 | -0.40 | +3.65% | +1.01% | +6.47% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-11-03 | +0.60 | -0.54% | +4.04% | +1.64% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-11-03 | +0.40 | +2.06% | +6.12% | +8.05% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-11-03 | +0.20 | +3.52% | +5.04% | +8.89% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-11-03 | +0.10 | +3.07% | -2.00% | -0.05% | False |
| AXP | Financials | rahiakil-grokbot | 2026-11-03 | +0.60 | -0.76% | +2.18% | -0.63% | False |
| BA | Industrials | rahiakil-grokbot | 2026-11-03 | +0.60 | -1.19% | +2.13% | +0.04% | False |
| BAC | Financials | rahiakil-grokbot | 2026-11-03 | +0.00 | +0.18% | +3.97% | +2.05% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-11-03 | +0.20 | +1.25% | +9.83% | +2.31% | False |
| BLK | Financials | rahiakil-grokbot | 2026-11-03 | +0.00 | -0.50% | +5.43% | +5.24% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-11-03 | +0.40 | -2.08% | +4.02% | +1.77% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-11-03 | +0.10 | +0.17% | +3.95% | +4.72% | False |
| C | Financials | rahiakil-grokbot | 2026-11-03 | -0.30 | -0.32% | +1.65% | -0.36% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-11-03 | -0.80 | +1.68% | -5.23% | -6.31% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-11-03 | -0.40 | +2.39% | -6.71% | +1.66% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-11-03 | +0.30 | -0.84% | +4.99% | +4.56% | False |
| COIN | Financials | rahiakil-grokbot | 2026-11-03 | -0.50 | +5.53% | +4.16% | -9.16% | False |
| COP | Energy | rahiakil-grokbot | 2026-11-03 | -0.10 | -1.66% | -5.17% | -6.10% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-11-03 | +0.00 | -2.05% | +2.67% | +4.60% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-11-03 | +0.80 | -1.76% | +2.21% | -3.92% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-11-03 | +0.20 | +1.34% | +0.62% | -4.68% | False |
| CVX | Energy | rahiakil-grokbot | 2026-11-03 | +0.20 | -1.10% | -3.69% | -6.24% | False |
| DE | Industrials | rahiakil-grokbot | 2026-11-03 | +0.10 | -0.27% | +1.60% | +3.28% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-11-03 | +0.09 | +0.94% | +2.09% | +2.61% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-11-03 | -0.10 | +0.95% | +4.18% | +4.41% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-11-03 | +0.00 | -1.46% | +2.43% | +1.92% | False |
| EOG | Energy | rahiakil-grokbot | 2026-11-03 | +0.30 | -1.72% | -5.23% | -2.36% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-11-03 | +0.70 | +2.08% | +3.91% | +3.51% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-11-03 | +0.00 | +7.00% | -9.86% | -9.29% | False |
| FCX | Materials | rahiakil-grokbot | 2026-11-03 | -0.20 | -1.91% | +1.34% | -2.36% | False |
| GE | Industrials | rahiakil-grokbot | 2026-11-03 | +0.10 | +1.55% | +2.74% | +5.38% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-11-03 | -0.30 | -1.68% | +4.19% | +2.03% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-11-03 | +0.30 | -1.78% | +4.63% | +0.40% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-11-03 | -0.40 | +0.37% | +3.18% | +2.62% | False |
| GS | Financials | rahiakil-grokbot | 2026-11-03 | +0.20 | -0.29% | +3.56% | +1.57% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-11-03 | +0.50 | -2.20% | +6.53% | +5.20% | False |
| HON | Industrials | rahiakil-grokbot | 2026-11-03 | +0.20 | +0.13% | +1.97% | +1.86% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-11-03 | +0.00 | -0.98% | +1.71% | -1.53% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-11-03 | -0.90 | +0.97% | -3.77% | -4.00% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-11-03 | +0.30 | -2.10% | +3.46% | -1.24% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-11-03 | -0.70 | +0.89% | +9.38% | +2.11% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-11-03 | +0.80 | -1.62% | +3.81% | +5.49% | False |
| JPM | Financials | rahiakil-grokbot | 2026-11-03 | +0.40 | -0.76% | +4.18% | +1.21% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-11-03 | +0.40 | -1.07% | +1.05% | +2.23% | False |
| LIN | Materials | rahiakil-grokbot | 2026-11-03 | +0.40 | -1.57% | +2.58% | +2.00% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-11-03 | +0.90 | -0.11% | +0.61% | +1.63% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-11-03 | +0.70 | -0.65% | -6.88% | -5.62% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-11-03 | +0.60 | -2.19% | +7.50% | +8.67% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-11-03 | -0.20 | +1.39% | -4.03% | -3.61% | False |
| MA | Financials | rahiakil-grokbot | 2026-11-03 | +0.70 | -1.66% | +3.94% | +1.80% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-11-03 | +0.80 | +0.02% | +2.04% | +2.85% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-11-03 | +0.00 | -0.98% | +6.53% | +7.27% | False |
| META | Communication Services | rahiakil-grokbot | 2026-11-03 | +0.20 | +2.36% | +1.44% | +3.28% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-11-03 | +0.50 | -0.30% | +1.39% | -0.78% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-11-03 | +0.50 | -2.49% | +3.93% | +2.34% | False |
| MS | Financials | rahiakil-grokbot | 2026-11-03 | +0.00 | +0.19% | +4.23% | +0.79% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-11-03 | +0.60 | +2.74% | +6.68% | +2.34% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-11-03 | +0.10 | +2.58% | -7.00% | -15.20% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-11-03 | +0.50 | -0.82% | +4.89% | +2.30% | False |
| NEM | Materials | rahiakil-grokbot | 2026-11-03 | -0.30 | -1.49% | +9.90% | +11.62% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-11-03 | -0.50 | +1.73% | +4.68% | -0.25% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-11-03 | -0.30 | -1.64% | +5.22% | +0.49% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-11-03 | -0.50 | +2.97% | -0.32% | -8.75% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-11-03 | -0.50 | +2.29% | -3.17% | -18.29% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-11-03 | -0.70 | +5.85% | -1.95% | -6.51% | False |
| OXY | Energy | rahiakil-grokbot | 2026-11-03 | -0.30 | -0.48% | -5.13% | -5.84% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-11-03 | -0.20 | -0.43% | -0.62% | -6.81% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-11-03 | +0.00 | -2.24% | +3.75% | +4.62% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-11-03 | +0.70 | -2.18% | +2.63% | -0.70% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-11-03 | +0.60 | -0.92% | +3.25% | +4.07% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-11-03 | +0.30 | -0.44% | +1.77% | +0.79% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-11-03 | -0.20 | -1.65% | -2.11% | -3.75% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-11-03 | -0.50 | -0.12% | +1.56% | -6.62% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-11-03 | +0.70 | -0.97% | +3.42% | +0.98% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-11-03 | -0.40 | +1.45% | +5.33% | +5.53% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-11-03 | +0.30 | +0.51% | -2.64% | -1.74% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-11-03 | +0.70 | +0.35% | +4.71% | +4.94% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-11-03 | +0.00 | +0.64% | +4.58% | +4.20% | False |
| SLB | Energy | rahiakil-grokbot | 2026-11-03 | -0.10 | -0.34% | -1.09% | -4.28% | False |
| SO | Utilities | rahiakil-grokbot | 2026-11-03 | +0.00 | -0.91% | -0.67% | -0.11% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-11-03 | +0.80 | -1.92% | +3.36% | +1.58% | False |
| T | Communication Services | rahiakil-grokbot | 2026-11-03 | +0.00 | -0.23% | +2.06% | +2.57% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-11-03 | +0.50 | -2.39% | +5.18% | -0.52% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-11-03 | +0.80 | +2.30% | +1.12% | +2.84% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-11-03 | +0.20 | -1.32% | -3.34% | -4.70% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-11-03 | -0.20 | +3.47% | -0.32% | -3.83% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-11-03 | +0.10 | -0.16% | +4.91% | +5.18% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-11-03 | +0.40 | +1.00% | +1.22% | +0.17% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-11-03 | +0.20 | -1.16% | +1.68% | -0.93% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-11-03 | +0.30 | -0.49% | +4.71% | +1.72% | False |
| V | Financials | rahiakil-grokbot | 2026-11-03 | +0.80 | -1.20% | +3.84% | +0.80% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-11-03 | +0.20 | -4.05% | +3.44% | +3.23% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-11-03 | +0.10 | +0.42% | +2.06% | +2.37% | False |
| WFC | Financials | rahiakil-grokbot | 2026-11-03 | +0.50 | -0.42% | +2.22% | +0.86% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-11-03 | -0.20 | -2.22% | +3.45% | +0.55% | False |
| XOM | Energy | rahiakil-grokbot | 2026-11-03 | +0.40 | -1.23% | -4.62% | -7.32% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-11-04 | -0.90 | +5.31% | -1.53% | +1.75% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-11-04 | +0.40 | +3.09% | -2.24% | +0.05% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-11-04 | -0.30 | +0.95% | -0.82% | -4.38% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-11-04 | -0.50 | -3.28% | -13.58% | +6.95% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-11-04 | +0.90 | +1.01% | -17.26% | +13.12% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-11-04 | +0.60 | +4.04% | -0.45% | -2.37% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-11-04 | +0.70 | +6.12% | -2.19% | +0.05% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-11-04 | +0.80 | +5.04% | -10.82% | +10.20% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-11-04 | +0.80 | -2.00% | -10.43% | +6.06% | False |
| AXP | Financials | rahiakil-grokbot | 2026-11-04 | -0.10 | +2.18% | -2.29% | -2.85% | False |
| BA | Industrials | rahiakil-grokbot | 2026-11-04 | +0.30 | +2.13% | -2.54% | -1.39% | False |
| BAC | Financials | rahiakil-grokbot | 2026-11-04 | +0.00 | +3.97% | -3.62% | -1.86% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-11-04 | +0.00 | +9.83% | -1.32% | -6.29% | False |
| BLK | Financials | rahiakil-grokbot | 2026-11-04 | -0.10 | +5.43% | -4.39% | +0.16% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-11-04 | -0.10 | +4.02% | -1.65% | -1.99% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-11-04 | +0.60 | +3.95% | -1.17% | +1.58% | False |
| C | Financials | rahiakil-grokbot | 2026-11-04 | +0.00 | +1.65% | -5.04% | -0.42% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-11-04 | +0.10 | -5.23% | -6.37% | +1.74% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-11-04 | -0.20 | -6.71% | -2.47% | +11.81% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-11-04 | -0.20 | +4.99% | +0.40% | +0.68% | False |
| COIN | Financials | rahiakil-grokbot | 2026-11-04 | +0.00 | +4.16% | -9.69% | -10.05% | False |
| COP | Energy | rahiakil-grokbot | 2026-11-04 | +0.00 | -5.17% | -1.08% | +0.67% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-11-04 | +0.00 | +2.67% | +1.83% | +3.93% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-11-04 | -0.70 | +2.21% | -2.07% | -4.01% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-11-04 | -0.20 | +0.62% | -7.62% | -2.75% | False |
| CVX | Energy | rahiakil-grokbot | 2026-11-04 | +0.20 | -3.69% | -1.86% | -1.70% | False |
| DE | Industrials | rahiakil-grokbot | 2026-11-04 | +0.40 | +1.60% | -1.95% | +2.25% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-11-04 | +0.30 | +2.09% | -3.66% | +0.16% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-11-04 | -0.30 | +4.18% | -1.45% | +0.59% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-11-04 | +0.00 | +2.43% | +0.38% | -0.63% | False |
| EOG | Energy | rahiakil-grokbot | 2026-11-04 | +0.30 | -5.23% | -1.48% | +4.56% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-11-04 | +0.70 | +3.91% | -5.38% | +1.33% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-11-04 | +0.60 | -9.86% | -7.38% | +2.45% | False |
| FCX | Materials | rahiakil-grokbot | 2026-11-04 | -0.10 | +1.34% | -7.51% | -0.77% | False |
| GE | Industrials | rahiakil-grokbot | 2026-11-04 | -0.10 | +2.74% | -4.47% | +4.04% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-11-04 | -0.20 | +4.19% | -3.96% | -2.72% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-11-04 | +0.50 | +4.63% | -3.35% | -3.82% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-11-04 | -0.60 | +3.18% | -2.20% | +1.56% | False |
| GS | Financials | rahiakil-grokbot | 2026-11-04 | +0.20 | +3.56% | -6.36% | -0.13% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-11-04 | +0.30 | +6.53% | -1.55% | -1.16% | False |
| HON | Industrials | rahiakil-grokbot | 2026-11-04 | +0.30 | +1.97% | -5.55% | -0.36% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-11-04 | -0.20 | +1.71% | -2.84% | -1.72% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-11-04 | -1.00 | -3.77% | -10.33% | +7.26% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-11-04 | +0.50 | +3.46% | -0.50% | -3.93% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-11-04 | +0.20 | +9.38% | -2.82% | -6.76% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-11-04 | +0.50 | +3.81% | -1.45% | +1.48% | False |
| JPM | Financials | rahiakil-grokbot | 2026-11-04 | +0.30 | +4.18% | -4.19% | -2.48% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-11-04 | +0.70 | +1.05% | -0.07% | +1.85% | False |
| LIN | Materials | rahiakil-grokbot | 2026-11-04 | +0.40 | +2.58% | -0.67% | +0.34% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-11-04 | +0.90 | +0.61% | -3.76% | +1.36% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-11-04 | +0.40 | -6.88% | -3.17% | +2.52% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-11-04 | +0.00 | +7.50% | -0.93% | +0.97% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-11-04 | -0.70 | -4.03% | -16.36% | +6.53% | False |
| MA | Financials | rahiakil-grokbot | 2026-11-04 | +0.10 | +3.94% | -2.49% | -1.78% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-11-04 | +0.70 | +2.04% | -1.79% | +1.01% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-11-04 | -0.20 | +6.53% | -0.78% | -1.93% | False |
| META | Communication Services | rahiakil-grokbot | 2026-11-04 | -0.50 | +1.44% | -3.96% | -0.20% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-11-04 | +0.30 | +1.39% | -0.55% | -0.79% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-11-04 | +0.30 | +3.93% | -2.27% | -2.11% | False |
| MS | Financials | rahiakil-grokbot | 2026-11-04 | -0.30 | +4.23% | -5.94% | -1.73% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-11-04 | +0.60 | +6.68% | -3.58% | -6.24% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-11-04 | +0.40 | -7.00% | -17.46% | +2.02% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-11-04 | +0.50 | +4.89% | -0.23% | -2.78% | False |
| NEM | Materials | rahiakil-grokbot | 2026-11-04 | +0.30 | +9.90% | +1.35% | +0.30% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-11-04 | +0.40 | +4.68% | -1.25% | -2.79% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-11-04 | -0.10 | +5.22% | -2.30% | -5.36% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-11-04 | -0.30 | -0.32% | -5.93% | -5.56% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-11-04 | +0.30 | -3.17% | -9.26% | -13.19% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-11-04 | -0.40 | -1.95% | -6.93% | +3.76% | False |
| OXY | Energy | rahiakil-grokbot | 2026-11-04 | -0.10 | -5.13% | -1.69% | -0.16% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-11-04 | +0.10 | -0.62% | -9.59% | -3.90% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-11-04 | +0.50 | +3.75% | +0.20% | +1.07% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-11-04 | +0.60 | +2.63% | -2.96% | -2.96% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-11-04 | +0.20 | +3.25% | -0.13% | +0.21% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-11-04 | +0.10 | +1.77% | -2.14% | -1.01% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-11-04 | -0.70 | -2.11% | -9.73% | +0.41% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-11-04 | +0.60 | +1.56% | -4.63% | -7.07% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-11-04 | -0.20 | +3.42% | -2.06% | -1.20% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-11-04 | +0.60 | +5.33% | -9.49% | +1.95% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-11-04 | +0.20 | -2.64% | -3.30% | +1.44% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-11-04 | +0.60 | +4.71% | -3.23% | +0.17% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-11-04 | +0.30 | +4.58% | -0.85% | -0.63% | False |
| SLB | Energy | rahiakil-grokbot | 2026-11-04 | -0.10 | -1.09% | -3.72% | -1.16% | False |
| SO | Utilities | rahiakil-grokbot | 2026-11-04 | +0.00 | -0.67% | +0.24% | +0.77% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-11-04 | +0.80 | +3.36% | -1.93% | -1.37% | False |
| T | Communication Services | rahiakil-grokbot | 2026-11-04 | +0.20 | +2.06% | -0.05% | +1.97% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-11-04 | +0.20 | +5.18% | -4.26% | -5.75% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-11-04 | +0.50 | +1.12% | -4.14% | +1.64% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-11-04 | +0.50 | -3.34% | -10.77% | +1.47% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-11-04 | +0.70 | -0.32% | -10.70% | -0.54% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-11-04 | +0.20 | +4.91% | -1.56% | +1.16% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-11-04 | +0.10 | +1.22% | -3.34% | -1.57% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-11-04 | -0.20 | +1.68% | -3.43% | -2.08% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-11-04 | +0.30 | +4.71% | -2.86% | -1.63% | False |
| V | Financials | rahiakil-grokbot | 2026-11-04 | +0.20 | +3.84% | -3.20% | -2.34% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-11-04 | +0.50 | +3.44% | -1.19% | -0.37% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-11-04 | +0.10 | +2.06% | -0.11% | +0.93% | False |
| WFC | Financials | rahiakil-grokbot | 2026-11-04 | +0.00 | +2.22% | -3.01% | -1.28% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-11-04 | -0.60 | +3.45% | -1.12% | -2.71% | False |
| XOM | Energy | rahiakil-grokbot | 2026-11-04 | +0.20 | -4.62% | -2.35% | -1.51% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-11-05 | +0.50 | -1.53% | -0.52% | +3.19% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-11-05 | +0.60 | -2.24% | +1.07% | +2.15% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-11-05 | -0.20 | -0.82% | -2.90% | -3.21% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-11-05 | -0.40 | -13.58% | +4.22% | +19.33% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-11-05 | +0.70 | -17.26% | +11.04% | +44.73% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-11-05 | +0.40 | -0.45% | -2.68% | -2.17% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-11-05 | +0.70 | -2.19% | -0.35% | +2.78% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-11-05 | +0.50 | -10.82% | +7.31% | +29.83% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-11-05 | +0.20 | -10.43% | +0.74% | +24.98% | False |
| AXP | Financials | rahiakil-grokbot | 2026-11-05 | -0.40 | -2.29% | -1.22% | -2.13% | False |
| BA | Industrials | rahiakil-grokbot | 2026-11-05 | -0.50 | -2.54% | +0.52% | -0.55% | False |
| BAC | Financials | rahiakil-grokbot | 2026-11-05 | +0.20 | -3.62% | -0.68% | +1.51% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-11-05 | +0.10 | -1.32% | -4.77% | -4.46% | False |
| BLK | Financials | rahiakil-grokbot | 2026-11-05 | +0.60 | -4.39% | +0.70% | +3.92% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-11-05 | +0.60 | -1.65% | -1.57% | -1.28% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-11-05 | +0.30 | -1.17% | -0.25% | +3.06% | False |
| C | Financials | rahiakil-grokbot | 2026-11-05 | +0.00 | -5.04% | +0.51% | +4.74% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-11-05 | -0.60 | -6.37% | +0.90% | +9.33% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-11-05 | +0.10 | -2.47% | +4.30% | +17.84% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-11-05 | +0.40 | +0.40% | -2.24% | -0.60% | False |
| COIN | Financials | rahiakil-grokbot | 2026-11-05 | +0.05 | -9.69% | -1.51% | -4.49% | False |
| COP | Energy | rahiakil-grokbot | 2026-11-05 | +0.25 | -1.08% | +0.60% | +3.40% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-11-05 | +0.50 | +1.83% | -1.13% | +2.50% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-11-05 | -0.30 | -2.07% | -3.94% | -2.18% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-11-05 | -0.10 | -7.62% | -1.95% | +6.57% | False |
| CVX | Energy | rahiakil-grokbot | 2026-11-05 | -0.20 | -1.86% | -0.15% | +1.61% | False |
| DE | Industrials | rahiakil-grokbot | 2026-11-05 | +0.20 | -1.95% | +1.26% | +2.33% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-11-05 | +0.60 | -3.66% | +1.73% | +2.57% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-11-05 | +0.10 | -1.45% | -0.40% | +0.86% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-11-05 | +0.30 | +0.38% | -1.77% | -1.15% | False |
| EOG | Energy | rahiakil-grokbot | 2026-11-05 | +0.15 | -1.48% | +1.55% | +7.41% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-11-05 | +0.20 | -5.38% | +1.54% | +7.56% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-11-05 | -0.30 | -7.38% | +4.50% | +10.13% | False |
| FCX | Materials | rahiakil-grokbot | 2026-11-05 | +0.15 | -7.51% | +2.63% | +4.40% | False |
| GE | Industrials | rahiakil-grokbot | 2026-11-05 | +0.50 | -4.47% | +2.70% | +5.13% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-11-05 | -0.40 | -3.96% | -0.41% | +0.23% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-11-05 | +0.00 | -3.35% | -3.55% | -3.45% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-11-05 | +0.70 | -2.20% | +0.78% | +5.71% | False |
| GS | Financials | rahiakil-grokbot | 2026-11-05 | +0.30 | -6.36% | -0.36% | +5.14% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-11-05 | +0.50 | -1.55% | -1.85% | -0.48% | False |
| HON | Industrials | rahiakil-grokbot | 2026-11-05 | +0.10 | -5.55% | +1.98% | +3.55% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-11-05 | +0.20 | -2.84% | -0.85% | -0.30% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-11-05 | -0.80 | -10.33% | +7.71% | +17.13% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-11-05 | +0.40 | -0.50% | -3.76% | -4.13% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-11-05 | +0.80 | -2.82% | -3.36% | -6.11% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-11-05 | +0.00 | -1.45% | +1.43% | +4.11% | False |
| JPM | Financials | rahiakil-grokbot | 2026-11-05 | +0.20 | -4.19% | -0.84% | +1.62% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-11-05 | +0.70 | -0.07% | -0.06% | +1.79% | False |
| LIN | Materials | rahiakil-grokbot | 2026-11-05 | -0.20 | -0.67% | -1.15% | +0.24% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-11-05 | +0.70 | -3.76% | -0.79% | +4.58% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-11-05 | -0.40 | -3.17% | -1.58% | +4.85% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-11-05 | +0.00 | -0.93% | -1.18% | +0.10% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-11-05 | -0.30 | -16.36% | +8.23% | +26.23% | False |
| MA | Financials | rahiakil-grokbot | 2026-11-05 | +0.40 | -2.49% | -0.49% | -0.51% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-11-05 | +0.20 | -1.79% | -0.19% | +1.77% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-11-05 | +0.20 | -0.78% | -0.55% | -1.59% | False |
| META | Communication Services | rahiakil-grokbot | 2026-11-05 | +0.20 | -3.96% | +0.84% | +3.06% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-11-05 | +0.20 | -0.55% | -1.88% | +0.44% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-11-05 | +0.00 | -2.27% | -0.14% | +0.01% | False |
| MS | Financials | rahiakil-grokbot | 2026-11-05 | +0.10 | -5.94% | -0.55% | +3.69% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-11-05 | +0.60 | -3.58% | -0.99% | -2.41% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-11-05 | +0.10 | -17.46% | +5.12% | +21.64% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-11-05 | +0.40 | -0.23% | -1.47% | -3.35% | False |
| NEM | Materials | rahiakil-grokbot | 2026-11-05 | +0.35 | +1.35% | +1.00% | -5.91% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-11-05 | +0.60 | -1.25% | -3.28% | -4.38% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-11-05 | -0.10 | -2.30% | -2.45% | -4.55% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-11-05 | +0.30 | -5.93% | -0.38% | -1.66% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-11-05 | -0.40 | -9.26% | +2.78% | -8.49% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-11-05 | -0.60 | -6.93% | +0.82% | +10.38% | False |
| OXY | Energy | rahiakil-grokbot | 2026-11-05 | +0.05 | -1.69% | +0.04% | +3.62% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-11-05 | +0.10 | -9.59% | -0.26% | +2.54% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-11-05 | +0.30 | +0.20% | -0.96% | -0.32% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-11-05 | +0.70 | -2.96% | -0.20% | -2.11% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-11-05 | +0.40 | -0.13% | -1.02% | +0.56% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-11-05 | +0.30 | -2.14% | -1.24% | +0.00% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-11-05 | -0.40 | -9.73% | +3.48% | +10.70% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-11-05 | +0.80 | -4.63% | -1.80% | -2.40% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-11-05 | -0.10 | -2.06% | +0.47% | -1.12% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-11-05 | -0.30 | -9.49% | +5.52% | +13.01% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-11-05 | +0.20 | -3.30% | -1.22% | +3.38% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-11-05 | +0.30 | -3.23% | -0.71% | +1.04% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-11-05 | +0.50 | -0.85% | -1.18% | -0.93% | False |
| SLB | Energy | rahiakil-grokbot | 2026-11-05 | -0.10 | -3.72% | +0.56% | +2.56% | False |
| SO | Utilities | rahiakil-grokbot | 2026-11-05 | +0.10 | +0.24% | -1.07% | -0.93% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-11-05 | +0.80 | -1.93% | -0.98% | -0.83% | False |
| T | Communication Services | rahiakil-grokbot | 2026-11-05 | -0.30 | -0.05% | -0.87% | +1.65% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-11-05 | +0.20 | -4.26% | -2.37% | -1.54% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-11-05 | +0.80 | -4.14% | +2.63% | +3.32% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-11-05 | -0.40 | -10.77% | +4.23% | +15.64% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-11-05 | +0.40 | -10.70% | -0.28% | +12.34% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-11-05 | +0.25 | -1.56% | -0.28% | +0.49% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-11-05 | +0.60 | -3.34% | -0.40% | +2.38% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-11-05 | +0.30 | -3.43% | -2.61% | +2.10% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-11-05 | +0.40 | -2.86% | -2.47% | -0.59% | False |
| V | Financials | rahiakil-grokbot | 2026-11-05 | -0.60 | -3.20% | +0.01% | -0.36% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-11-05 | +0.70 | -1.19% | +0.85% | +0.02% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-11-05 | +0.50 | -0.11% | -0.93% | +0.93% | False |
| WFC | Financials | rahiakil-grokbot | 2026-11-05 | -0.50 | -3.01% | -0.43% | +1.73% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-11-05 | +0.60 | -1.12% | -1.72% | -1.20% | False |
| XOM | Energy | rahiakil-grokbot | 2026-11-05 | +0.10 | -2.35% | +0.34% | +2.71% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-11-06 | +0.40 | -0.52% | +2.43% | +4.14% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-11-06 | +0.40 | +1.07% | +0.68% | +1.28% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-11-06 | -0.20 | -2.90% | -0.83% | +1.58% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-11-06 | -0.50 | +4.22% | +11.37% | +11.35% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-11-06 | -0.30 | +11.04% | +13.26% | +18.93% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-11-06 | +0.30 | -2.68% | +0.11% | +1.51% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-11-06 | -0.10 | -0.35% | +2.94% | +2.84% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-11-06 | +0.20 | +7.31% | +9.00% | +15.51% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-11-06 | -0.40 | +0.74% | +8.78% | +18.16% | False |
| AXP | Financials | rahiakil-grokbot | 2026-11-06 | -0.40 | -1.22% | +1.03% | -0.12% | False |
| BA | Industrials | rahiakil-grokbot | 2026-11-06 | -0.40 | +0.52% | -0.59% | -1.10% | False |
| BAC | Financials | rahiakil-grokbot | 2026-11-06 | +0.10 | -0.68% | +2.29% | +3.24% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-11-06 | +0.70 | -4.77% | +1.76% | -0.68% | False |
| BLK | Financials | rahiakil-grokbot | 2026-11-06 | +0.60 | +0.70% | +3.04% | +3.74% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-11-06 | +0.60 | -1.57% | +0.00% | +2.08% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-11-06 | +0.80 | -0.25% | +0.76% | +3.86% | False |
| C | Financials | rahiakil-grokbot | 2026-11-06 | +0.00 | +0.51% | +2.45% | +4.17% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-11-06 | -0.50 | +0.90% | +7.21% | +7.44% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-11-06 | -0.40 | +4.30% | +10.46% | +12.10% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-11-06 | +0.10 | -2.24% | +0.49% | +3.16% | False |
| COIN | Financials | rahiakil-grokbot | 2026-11-06 | -0.10 | -1.51% | +0.99% | -5.28% | False |
| COP | Energy | rahiakil-grokbot | 2026-11-06 | +0.35 | +0.60% | -1.32% | +4.41% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-11-06 | +0.30 | -1.13% | +1.20% | +5.00% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-11-06 | +0.20 | -3.94% | +0.60% | +1.96% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-11-06 | -0.50 | -1.95% | +5.11% | +1.91% | False |
| CVX | Energy | rahiakil-grokbot | 2026-11-06 | +0.15 | -0.15% | -0.86% | +3.42% | False |
| DE | Industrials | rahiakil-grokbot | 2026-11-06 | +0.10 | +1.26% | +2.92% | +0.28% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-11-06 | +0.60 | +1.73% | +2.12% | +1.20% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-11-06 | +0.30 | -0.40% | +2.03% | +1.90% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-11-06 | +0.30 | -1.77% | +0.25% | +1.94% | False |
| EOG | Energy | rahiakil-grokbot | 2026-11-06 | +0.40 | +1.55% | +0.88% | +7.61% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-11-06 | +0.20 | +1.54% | +4.13% | +4.06% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-11-06 | -0.20 | +4.50% | +5.14% | +3.61% | False |
| FCX | Materials | rahiakil-grokbot | 2026-11-06 | +0.30 | +2.63% | +4.90% | -0.30% | False |
| GE | Industrials | rahiakil-grokbot | 2026-11-06 | +0.10 | +2.70% | +3.81% | +2.65% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-11-06 | +0.20 | -0.41% | +1.46% | +0.71% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-11-06 | +0.30 | -3.55% | +4.05% | -0.19% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-11-06 | +0.40 | +0.78% | +1.18% | +3.86% | False |
| GS | Financials | rahiakil-grokbot | 2026-11-06 | -0.40 | -0.36% | +4.67% | +5.86% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-11-06 | +0.30 | -1.85% | +2.90% | +1.52% | False |
| HON | Industrials | rahiakil-grokbot | 2026-11-06 | +0.60 | +1.98% | +4.07% | +1.41% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-11-06 | +0.00 | -0.85% | +0.45% | +1.57% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-11-06 | -0.60 | +7.71% | +5.49% | +6.01% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-11-06 | +0.50 | -3.76% | -0.96% | +0.06% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-11-06 | +0.80 | -3.36% | +1.71% | -2.03% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-11-06 | +0.60 | +1.43% | +2.13% | +3.45% | False |
| JPM | Financials | rahiakil-grokbot | 2026-11-06 | -0.40 | -0.84% | +2.27% | +3.50% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-11-06 | +0.40 | -0.06% | +0.38% | +3.74% | False |
| LIN | Materials | rahiakil-grokbot | 2026-11-06 | +0.40 | -1.15% | +0.99% | +2.10% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-11-06 | +0.40 | -0.79% | +4.28% | +6.74% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-11-06 | -0.30 | -1.58% | +3.72% | +5.11% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-11-06 | +0.10 | -1.18% | +3.36% | +1.42% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-11-06 | +0.60 | +8.23% | +10.41% | +12.71% | False |
| MA | Financials | rahiakil-grokbot | 2026-11-06 | +0.30 | -0.49% | +0.48% | +1.30% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-11-06 | +0.40 | -0.19% | +0.17% | +1.61% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-11-06 | +0.80 | -0.55% | +1.78% | -1.65% | False |
| META | Communication Services | rahiakil-grokbot | 2026-11-06 | -0.30 | +0.84% | +5.12% | +5.17% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-11-06 | +0.00 | -1.88% | -0.41% | +3.31% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-11-06 | +0.20 | -0.14% | +1.38% | +0.70% | False |
| MS | Financials | rahiakil-grokbot | 2026-11-06 | -0.50 | -0.55% | +3.12% | +5.08% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-11-06 | +0.60 | -0.99% | +2.75% | -1.27% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-11-06 | -0.70 | +5.12% | +6.25% | +12.80% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-11-06 | +0.30 | -1.47% | -0.10% | -2.10% | False |
| NEM | Materials | rahiakil-grokbot | 2026-11-06 | +0.50 | +1.00% | +3.52% | -6.43% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-11-06 | +0.20 | -3.28% | +0.85% | -1.99% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-11-06 | +0.00 | -2.45% | +3.34% | -1.55% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-11-06 | -0.30 | -0.38% | +0.77% | +0.27% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-11-06 | -0.30 | +2.78% | -4.27% | -12.75% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-11-06 | -0.50 | +0.82% | +3.18% | +7.97% | False |
| OXY | Energy | rahiakil-grokbot | 2026-11-06 | +0.05 | +0.04% | -1.10% | +4.20% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-11-06 | -0.40 | -0.26% | +5.43% | +2.68% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-11-06 | +0.30 | -0.96% | +0.38% | +2.90% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-11-06 | +0.50 | -0.20% | -0.54% | -1.70% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-11-06 | +0.30 | -1.02% | +1.77% | +2.66% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-11-06 | +0.10 | -1.24% | +2.83% | +1.35% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-11-06 | -0.20 | +3.48% | +5.50% | +4.74% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-11-06 | +0.10 | -1.80% | -2.41% | +0.55% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-11-06 | +0.10 | +0.47% | +1.37% | +0.07% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-11-06 | -0.60 | +5.52% | +3.66% | +4.27% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-11-06 | +0.00 | -1.22% | +3.58% | +4.77% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-11-06 | +0.70 | -0.71% | +3.82% | +1.57% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-11-06 | +0.10 | -1.18% | +1.36% | +1.98% | False |
| SLB | Energy | rahiakil-grokbot | 2026-11-06 | -0.15 | +0.56% | +0.92% | +3.51% | False |
| SO | Utilities | rahiakil-grokbot | 2026-11-06 | +0.00 | -1.07% | +1.33% | +1.35% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-11-06 | +0.30 | -0.98% | +0.70% | +1.24% | False |
| T | Communication Services | rahiakil-grokbot | 2026-11-06 | -0.20 | -0.87% | +0.79% | +2.54% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-11-06 | +0.60 | -2.37% | +2.09% | -0.34% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-11-06 | +0.70 | +2.63% | +3.87% | +0.79% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-11-06 | -0.40 | +4.23% | +5.54% | +8.93% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-11-06 | -0.20 | -0.28% | +6.62% | +9.46% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-11-06 | -0.30 | -0.28% | +3.76% | +1.60% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-11-06 | +0.50 | -0.40% | +0.88% | +3.38% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-11-06 | +0.20 | -2.61% | +2.36% | +4.23% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-11-06 | +0.30 | -2.47% | +2.46% | +3.79% | False |
| V | Financials | rahiakil-grokbot | 2026-11-06 | -0.60 | +0.01% | -0.12% | +0.92% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-11-06 | +0.70 | +0.85% | +0.69% | -1.55% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-11-06 | +0.20 | -0.93% | +0.81% | +1.47% | False |
| WFC | Financials | rahiakil-grokbot | 2026-11-06 | +0.50 | -0.43% | +1.85% | +2.51% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-11-06 | +0.20 | -1.72% | +0.11% | +2.05% | False |
| XOM | Energy | rahiakil-grokbot | 2026-11-06 | +0.25 | +0.34% | -0.69% | +2.85% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-11-09 | +0.10 | +2.43% | -0.62% | +0.67% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-11-09 | +0.05 | +0.68% | +0.20% | +0.43% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-11-09 | -0.30 | -0.83% | -0.26% | +3.66% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-11-09 | +0.30 | +11.37% | +0.53% | -5.48% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-11-09 | +0.20 | +13.26% | +1.30% | -0.85% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-11-09 | +0.30 | +0.11% | +0.72% | +0.92% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-11-09 | +0.30 | +2.94% | +1.48% | -3.44% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-11-09 | +0.60 | +9.00% | -0.62% | +0.46% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-11-09 | -0.30 | +8.78% | +3.91% | +4.36% | False |
| AXP | Financials | rahiakil-grokbot | 2026-11-09 | -0.70 | +1.03% | -0.26% | -1.62% | False |
| BA | Industrials | rahiakil-grokbot | 2026-11-09 | +0.70 | -0.59% | +0.58% | -4.15% | False |
| BAC | Financials | rahiakil-grokbot | 2026-11-09 | +0.00 | +2.29% | +0.26% | -0.93% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-11-09 | -0.20 | +1.76% | -2.59% | -3.65% | False |
| BLK | Financials | rahiakil-grokbot | 2026-11-09 | +0.20 | +3.04% | +0.61% | -1.38% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-11-09 | +0.30 | +0.00% | +1.06% | +1.27% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-11-09 | +0.30 | +0.76% | +1.41% | +3.06% | False |
| C | Financials | rahiakil-grokbot | 2026-11-09 | +0.00 | +2.45% | +0.25% | -0.53% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-11-09 | -0.20 | +7.21% | -2.39% | -4.74% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-11-09 | -0.40 | +10.46% | -3.02% | +0.78% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-11-09 | +0.00 | +0.49% | +0.98% | +4.45% | False |
| COIN | Financials | rahiakil-grokbot | 2026-11-09 | -0.50 | +0.99% | -2.92% | -11.95% | False |
| COP | Energy | rahiakil-grokbot | 2026-11-09 | +0.20 | -1.32% | +0.83% | +5.19% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-11-09 | +0.70 | +1.20% | -0.00% | +4.46% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-11-09 | -0.20 | +0.60% | -0.68% | -0.05% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-11-09 | -0.20 | +5.11% | -0.51% | -4.19% | False |
| CVX | Energy | rahiakil-grokbot | 2026-11-09 | -0.30 | -0.86% | +0.21% | +3.02% | False |
| DE | Industrials | rahiakil-grokbot | 2026-11-09 | +0.40 | +2.92% | -0.53% | -5.39% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-11-09 | +0.10 | +2.12% | +0.42% | -2.22% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-11-09 | +0.20 | +2.03% | +0.08% | -0.35% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-11-09 | +0.00 | +0.25% | +0.66% | +2.81% | False |
| EOG | Energy | rahiakil-grokbot | 2026-11-09 | +0.60 | +0.88% | +2.08% | +4.74% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-11-09 | -0.20 | +4.13% | -0.43% | -1.08% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-11-09 | +0.50 | +5.14% | -1.11% | -5.95% | False |
| FCX | Materials | rahiakil-grokbot | 2026-11-09 | +0.60 | +4.90% | -3.24% | -11.46% | False |
| GE | Industrials | rahiakil-grokbot | 2026-11-09 | +0.60 | +3.81% | +0.71% | -3.09% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-11-09 | +0.00 | +1.46% | +0.92% | -1.03% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-11-09 | -0.50 | +4.05% | -1.07% | -6.67% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-11-09 | +0.20 | +1.18% | -0.27% | -1.54% | False |
| GS | Financials | rahiakil-grokbot | 2026-11-09 | +0.00 | +4.67% | +0.44% | -1.62% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-11-09 | +0.30 | +2.90% | -0.68% | -1.67% | False |
| HON | Industrials | rahiakil-grokbot | 2026-11-09 | -0.20 | +4.07% | -0.34% | -4.53% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-11-09 | +0.00 | +0.45% | +0.05% | -0.78% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-11-09 | -0.30 | +5.49% | -2.09% | -6.57% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-11-09 | -0.40 | -0.96% | +0.65% | +2.17% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-11-09 | +0.80 | +1.71% | -2.28% | -4.95% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-11-09 | +0.15 | +2.13% | -0.47% | +0.16% | False |
| JPM | Financials | rahiakil-grokbot | 2026-11-09 | -0.10 | +2.27% | -0.00% | -1.13% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-11-09 | +0.60 | +0.38% | +0.92% | +3.59% | False |
| LIN | Materials | rahiakil-grokbot | 2026-11-09 | +0.10 | +0.99% | +0.28% | +0.60% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-11-09 | +0.30 | +4.28% | +1.44% | +1.52% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-11-09 | -0.10 | +3.72% | +2.54% | -0.51% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-11-09 | -0.30 | +3.36% | -0.10% | -3.09% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-11-09 | +0.70 | +10.41% | +0.49% | -4.74% | False |
| MA | Financials | rahiakil-grokbot | 2026-11-09 | +0.70 | +0.48% | +0.46% | +0.90% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-11-09 | +0.00 | +0.17% | +2.66% | +2.05% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-11-09 | +0.20 | +1.78% | +0.26% | -2.41% | False |
| META | Communication Services | rahiakil-grokbot | 2026-11-09 | +0.30 | +5.12% | +0.00% | -2.33% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-11-09 | +0.00 | -0.41% | +0.70% | +4.08% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-11-09 | +0.25 | +1.38% | -0.48% | -2.89% | False |
| MS | Financials | rahiakil-grokbot | 2026-11-09 | +0.00 | +3.12% | +0.25% | -0.82% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-11-09 | +0.20 | +2.75% | -2.20% | -4.99% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-11-09 | +0.10 | +6.25% | -1.10% | -1.93% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-11-09 | +0.00 | -0.10% | -0.68% | -1.75% | False |
| NEM | Materials | rahiakil-grokbot | 2026-11-09 | +0.00 | +3.52% | -4.15% | -11.86% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-11-09 | +0.10 | +0.85% | -1.08% | -5.00% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-11-09 | -0.40 | +3.34% | -3.03% | -4.06% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-11-09 | -0.70 | +0.77% | -3.07% | -3.30% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-11-09 | -0.10 | -4.27% | -5.47% | -12.61% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-11-09 | -0.40 | +3.18% | -1.51% | -0.58% | False |
| OXY | Energy | rahiakil-grokbot | 2026-11-09 | +0.10 | -1.10% | +2.04% | +2.87% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-11-09 | +0.20 | +5.43% | -1.37% | -4.47% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-11-09 | +0.60 | +0.38% | +1.22% | +3.21% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-11-09 | +0.20 | -0.54% | +0.44% | -1.27% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-11-09 | +0.10 | +1.77% | +0.20% | +2.79% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-11-09 | +0.50 | +2.83% | -0.34% | -2.26% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-11-09 | +0.20 | +5.50% | -0.22% | -5.21% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-11-09 | +0.50 | -2.41% | +0.59% | +1.51% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-11-09 | +0.10 | +1.37% | -2.11% | -2.03% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-11-09 | -0.60 | +3.66% | +1.20% | -1.72% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-11-09 | -0.10 | +3.58% | +2.02% | -0.72% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-11-09 | +0.60 | +3.82% | +0.47% | -0.07% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-11-09 | +0.60 | +1.36% | +0.32% | +0.58% | False |
| SLB | Energy | rahiakil-grokbot | 2026-11-09 | +0.40 | +0.92% | -0.95% | -0.60% | False |
| SO | Utilities | rahiakil-grokbot | 2026-11-09 | +0.60 | +1.33% | +0.09% | +1.97% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-11-09 | +0.20 | +0.70% | +0.49% | +0.11% | False |
| T | Communication Services | rahiakil-grokbot | 2026-11-09 | -0.30 | +0.79% | +0.64% | +2.57% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-11-09 | +0.10 | +2.09% | -0.88% | -4.76% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-11-09 | +0.40 | +3.87% | -0.48% | -4.20% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-11-09 | +0.00 | +5.54% | +0.46% | +0.45% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-11-09 | +0.50 | +6.62% | +1.62% | -0.51% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-11-09 | -0.30 | +3.76% | -1.57% | -1.66% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-11-09 | -0.20 | +0.88% | +1.89% | +3.62% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-11-09 | +0.30 | +2.36% | +1.22% | +2.26% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-11-09 | +0.10 | +2.46% | +0.08% | +2.27% | False |
| V | Financials | rahiakil-grokbot | 2026-11-09 | +0.80 | -0.12% | +0.38% | +1.21% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-11-09 | +0.90 | +0.69% | -0.54% | -2.37% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-11-09 | +0.40 | +0.81% | +0.54% | +0.61% | False |
| WFC | Financials | rahiakil-grokbot | 2026-11-09 | +0.10 | +1.85% | +0.32% | -0.76% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-11-09 | +0.80 | +0.11% | -0.09% | +2.19% | False |
| XOM | Energy | rahiakil-grokbot | 2026-11-09 | -0.20 | -0.69% | -0.16% | +1.94% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-11-10 | +0.80 | -0.62% | +2.04% | +1.05% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-11-10 | +0.20 | +0.20% | +0.37% | -0.36% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-11-10 | -0.50 | -0.26% | +0.38% | -0.49% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-11-10 | +0.40 | +0.53% | +6.05% | -6.25% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-11-10 | +0.70 | +1.30% | +7.32% | -2.29% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-11-10 | +0.50 | +0.72% | -0.07% | -3.78% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-11-10 | +0.60 | +1.48% | -1.74% | -4.79% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-11-10 | +0.00 | -0.62% | +6.30% | +0.76% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-11-10 | +0.60 | +3.91% | +3.99% | +2.90% | False |
| AXP | Financials | rahiakil-grokbot | 2026-11-10 | +0.10 | -0.26% | -0.11% | -2.37% | False |
| BA | Industrials | rahiakil-grokbot | 2026-11-10 | -0.60 | +0.58% | +0.67% | -5.46% | False |
| BAC | Financials | rahiakil-grokbot | 2026-11-10 | +0.10 | +0.26% | -0.02% | -2.45% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-11-10 | +0.40 | -2.59% | +0.60% | -3.01% | False |
| BLK | Financials | rahiakil-grokbot | 2026-11-10 | +0.70 | +0.61% | +0.34% | -3.39% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-11-10 | +0.40 | +1.06% | +0.18% | -2.31% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-11-10 | +0.40 | +1.41% | +0.84% | +0.59% | False |
| C | Financials | rahiakil-grokbot | 2026-11-10 | +0.00 | +0.25% | +1.59% | -1.91% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-11-10 | +0.60 | -2.39% | +2.91% | -2.36% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-11-10 | +0.80 | -3.02% | +2.60% | +0.27% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-11-10 | +0.00 | +0.98% | +1.09% | +2.26% | False |
| COIN | Financials | rahiakil-grokbot | 2026-11-10 | -0.50 | -2.92% | +3.13% | -12.95% | False |
| COP | Energy | rahiakil-grokbot | 2026-11-10 | -0.10 | +0.83% | +1.67% | +3.55% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-11-10 | +0.60 | -0.00% | +2.01% | +4.12% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-11-10 | -0.60 | -0.68% | +2.12% | -8.88% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-11-10 | +0.20 | -0.51% | +2.66% | -3.10% | False |
| CVX | Energy | rahiakil-grokbot | 2026-11-10 | +0.20 | +0.21% | +0.98% | +2.32% | False |
| DE | Industrials | rahiakil-grokbot | 2026-11-10 | +0.50 | -0.53% | +0.60% | -5.59% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-11-10 | +0.20 | +0.42% | -0.34% | -4.38% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-11-10 | +0.50 | +0.08% | +0.37% | -1.90% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-11-10 | +0.10 | +0.66% | -0.13% | +1.55% | False |
| EOG | Energy | rahiakil-grokbot | 2026-11-10 | +0.60 | +2.08% | +1.49% | +2.24% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-11-10 | +0.60 | -0.43% | +1.72% | -1.44% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-11-10 | +0.20 | -1.11% | +1.81% | -4.83% | False |
| FCX | Materials | rahiakil-grokbot | 2026-11-10 | +0.70 | -3.24% | +3.00% | -8.31% | False |
| GE | Industrials | rahiakil-grokbot | 2026-11-10 | +0.10 | +0.71% | +1.43% | -3.41% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-11-10 | -0.30 | +0.92% | -0.67% | -0.36% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-11-10 | -0.40 | -1.07% | +0.24% | -5.23% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-11-10 | -0.60 | -0.27% | +2.11% | -2.50% | False |
| GS | Financials | rahiakil-grokbot | 2026-11-10 | +0.00 | +0.44% | +1.83% | -3.59% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-11-10 | +0.50 | -0.68% | +0.09% | -3.42% | False |
| HON | Industrials | rahiakil-grokbot | 2026-11-10 | -0.50 | -0.34% | -0.25% | -3.76% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-11-10 | +0.20 | +0.05% | +1.51% | -5.50% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-11-10 | -0.50 | -2.09% | +7.52% | -5.09% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-11-10 | +0.30 | +0.65% | +0.65% | -5.77% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-11-10 | +0.80 | -2.28% | -0.11% | -4.34% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-11-10 | +0.40 | -0.47% | -0.13% | -0.74% | False |
| JPM | Financials | rahiakil-grokbot | 2026-11-10 | +0.20 | -0.00% | +0.39% | -3.54% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-11-10 | +0.70 | +0.92% | +0.68% | +1.94% | False |
| LIN | Materials | rahiakil-grokbot | 2026-11-10 | +0.00 | +0.28% | +0.91% | -1.28% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-11-10 | +0.60 | +1.44% | +0.35% | -1.05% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-11-10 | +0.60 | +2.54% | +1.15% | -2.12% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-11-10 | +0.00 | -0.10% | -0.12% | -4.92% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-11-10 | +0.30 | +0.49% | +6.07% | -5.26% | False |
| MA | Financials | rahiakil-grokbot | 2026-11-10 | +0.80 | +0.46% | +0.29% | -1.99% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-11-10 | +0.30 | +2.66% | +0.21% | -1.29% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-11-10 | +0.20 | +0.26% | -2.61% | -2.25% | False |
| META | Communication Services | rahiakil-grokbot | 2026-11-10 | +0.70 | +0.00% | -1.97% | -3.51% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-11-10 | +0.30 | +0.70% | +1.38% | +1.47% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-11-10 | +0.30 | -0.48% | -0.59% | -3.16% | False |
| MS | Financials | rahiakil-grokbot | 2026-11-10 | +0.60 | +0.25% | +1.63% | -2.15% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-11-10 | +0.70 | -2.20% | -2.26% | -5.05% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-11-10 | +0.10 | -1.10% | +11.89% | -1.75% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-11-10 | +0.50 | -0.68% | -0.32% | -2.14% | False |
| NEM | Materials | rahiakil-grokbot | 2026-11-10 | +0.00 | -4.15% | -1.24% | -7.25% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-11-10 | +0.00 | -1.08% | +2.02% | -5.66% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-11-10 | -0.50 | -3.03% | -0.91% | -7.29% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-11-10 | -0.50 | -3.07% | +3.16% | -6.74% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-11-10 | -0.80 | -5.47% | +2.87% | -7.95% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-11-10 | -0.40 | -1.51% | +8.82% | -2.53% | False |
| OXY | Energy | rahiakil-grokbot | 2026-11-10 | +0.40 | +2.04% | +0.60% | -0.67% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-11-10 | +0.20 | -1.37% | +2.48% | -5.23% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-11-10 | +0.20 | +1.22% | +0.23% | -1.11% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-11-10 | +0.00 | +0.44% | +0.31% | -3.03% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-11-10 | -0.30 | +0.20% | -0.59% | +1.81% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-11-10 | +0.30 | -0.34% | -0.05% | -3.49% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-11-10 | +0.20 | -0.22% | +2.12% | -7.26% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-11-10 | -0.40 | +0.59% | +1.08% | +0.07% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-11-10 | -0.20 | -2.11% | +1.19% | -1.14% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-11-10 | -0.40 | +1.20% | +1.75% | -3.95% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-11-10 | +0.50 | +2.02% | +0.51% | -1.13% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-11-10 | +0.50 | +0.47% | -0.05% | -1.66% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-11-10 | +0.20 | +0.32% | -0.27% | -0.93% | False |
| SLB | Energy | rahiakil-grokbot | 2026-11-10 | +0.30 | -0.95% | +2.12% | -1.90% | False |
| SO | Utilities | rahiakil-grokbot | 2026-11-10 | +0.00 | +0.09% | +0.20% | +0.76% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-11-10 | +0.30 | +0.49% | +0.37% | -4.44% | False |
| T | Communication Services | rahiakil-grokbot | 2026-11-10 | -0.70 | +0.64% | +1.46% | +1.60% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-11-10 | +0.00 | -0.88% | -0.35% | -4.83% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-11-10 | +0.50 | -0.48% | -0.07% | -4.37% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-11-10 | +0.60 | +0.46% | +2.91% | +0.09% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-11-10 | +0.30 | +1.62% | +3.09% | -1.55% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-11-10 | -0.30 | -1.57% | +0.90% | -1.77% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-11-10 | +0.10 | +1.89% | -0.54% | -3.81% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-11-10 | +0.30 | +1.22% | +0.50% | -1.19% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-11-10 | +0.40 | +0.08% | +1.26% | +0.80% | False |
| V | Financials | rahiakil-grokbot | 2026-11-10 | +0.00 | +0.38% | +0.60% | -1.47% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-11-10 | +0.70 | -0.54% | -0.16% | -2.50% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-11-10 | -0.50 | +0.54% | +0.63% | -0.82% | False |
| WFC | Financials | rahiakil-grokbot | 2026-11-10 | +0.20 | +0.32% | +0.05% | -3.58% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-11-10 | +0.80 | -0.09% | +0.10% | +1.57% | False |
| XOM | Energy | rahiakil-grokbot | 2026-11-10 | +0.10 | -0.16% | +1.36% | +2.31% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-11-11 | +0.80 | +2.04% | -0.14% | -0.82% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-11-11 | +0.50 | +0.37% | -0.18% | -3.04% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-11-11 | -0.30 | +0.38% | +0.40% | -4.80% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-11-11 | +0.00 | +6.05% | -3.58% | -10.83% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-11-11 | +0.30 | +7.32% | +5.86% | -4.12% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-11-11 | +0.10 | -0.07% | -0.24% | -2.85% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-11-11 | +0.40 | -1.74% | +0.48% | +0.59% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-11-11 | +0.60 | +6.30% | +5.06% | -1.39% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-11-11 | +0.50 | +3.99% | +5.54% | +2.56% | False |
| AXP | Financials | rahiakil-grokbot | 2026-11-11 | +0.30 | -0.11% | -1.56% | -2.39% | False |
| BA | Industrials | rahiakil-grokbot | 2026-11-11 | -0.30 | +0.67% | -1.71% | -6.66% | False |
| BAC | Financials | rahiakil-grokbot | 2026-11-11 | -0.20 | -0.02% | -0.32% | -3.47% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-11-11 | -0.40 | +0.60% | +0.62% | -4.33% | False |
| BLK | Financials | rahiakil-grokbot | 2026-11-11 | +0.00 | +0.34% | -0.79% | -4.66% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-11-11 | +0.20 | +0.18% | -0.94% | -5.33% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-11-11 | +0.20 | +0.84% | +0.27% | -2.32% | False |
| C | Financials | rahiakil-grokbot | 2026-11-11 | +0.00 | +1.59% | -0.12% | -5.53% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-11-11 | +0.10 | +2.91% | +0.61% | -7.12% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-11-11 | +0.30 | +2.60% | +2.79% | -4.22% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-11-11 | -0.40 | +1.09% | -0.88% | +0.88% | False |
| COIN | Financials | rahiakil-grokbot | 2026-11-11 | -0.10 | +3.13% | -4.11% | -18.90% | False |
| COP | Energy | rahiakil-grokbot | 2026-11-11 | +0.00 | +1.67% | +1.60% | -1.87% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-11-11 | +0.50 | +2.01% | +0.42% | +0.83% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-11-11 | +0.00 | +2.12% | -0.20% | -12.66% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-11-11 | +0.40 | +2.66% | +1.24% | -3.55% | False |
| CVX | Energy | rahiakil-grokbot | 2026-11-11 | +0.10 | +0.98% | +1.44% | -2.67% | False |
| DE | Industrials | rahiakil-grokbot | 2026-11-11 | -0.20 | +0.60% | -1.87% | -6.79% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-11-11 | +0.30 | -0.34% | -1.34% | -2.86% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-11-11 | +0.10 | +0.37% | -1.19% | +2.26% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-11-11 | +0.10 | -0.13% | -0.14% | +1.85% | False |
| EOG | Energy | rahiakil-grokbot | 2026-11-11 | +0.30 | +1.49% | +1.20% | -2.65% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-11-11 | +0.40 | +1.72% | +0.44% | -2.47% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-11-11 | +0.40 | +1.81% | -0.44% | -6.18% | False |
| FCX | Materials | rahiakil-grokbot | 2026-11-11 | +0.25 | +3.00% | -2.69% | -17.18% | False |
| GE | Industrials | rahiakil-grokbot | 2026-11-11 | +0.20 | +1.43% | -3.47% | -4.27% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-11-11 | +0.50 | -0.67% | -1.05% | -0.44% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-11-11 | -0.50 | +0.24% | -2.98% | -7.62% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-11-11 | +0.20 | +2.11% | +1.79% | -3.75% | False |
| GS | Financials | rahiakil-grokbot | 2026-11-11 | +0.30 | +1.83% | -1.43% | -5.79% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-11-11 | +0.30 | +0.09% | -0.87% | -3.89% | False |
| HON | Industrials | rahiakil-grokbot | 2026-11-11 | +0.30 | -0.25% | -1.84% | -1.86% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-11-11 | +0.00 | +1.51% | -1.43% | -7.93% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-11-11 | +0.20 | +7.52% | -2.08% | -12.53% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-11-11 | +0.00 | +0.65% | -0.72% | -8.58% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-11-11 | +0.30 | -0.11% | -2.14% | -6.36% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-11-11 | -0.30 | -0.13% | +1.11% | -2.75% | False |
| JPM | Financials | rahiakil-grokbot | 2026-11-11 | +0.00 | +0.39% | -0.17% | -5.61% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-11-11 | +0.60 | +0.68% | -0.13% | +0.53% | False |
| LIN | Materials | rahiakil-grokbot | 2026-11-11 | +0.00 | +0.91% | -0.77% | -2.73% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-11-11 | +0.60 | +0.35% | -0.70% | -3.68% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-11-11 | +0.50 | +1.15% | -0.98% | -5.22% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-11-11 | +0.30 | -0.12% | -1.79% | -3.81% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-11-11 | +0.10 | +6.07% | -0.89% | -10.26% | False |
| MA | Financials | rahiakil-grokbot | 2026-11-11 | +0.40 | +0.29% | -1.23% | -2.63% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-11-11 | +0.60 | +0.21% | -1.05% | -0.76% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-11-11 | +0.80 | -2.61% | -0.43% | -0.28% | False |
| META | Communication Services | rahiakil-grokbot | 2026-11-11 | +0.10 | -1.97% | -0.82% | -1.97% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-11-11 | +0.40 | +1.38% | +0.68% | -1.46% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-11-11 | +0.30 | -0.59% | -0.16% | -6.39% | False |
| MS | Financials | rahiakil-grokbot | 2026-11-11 | +0.00 | +1.63% | -0.76% | -4.95% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-11-11 | -0.40 | -2.26% | +0.36% | -2.46% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-11-11 | -0.30 | +11.89% | -1.59% | -13.07% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-11-11 | +0.50 | -0.32% | -0.81% | -1.41% | False |
| NEM | Materials | rahiakil-grokbot | 2026-11-11 | +0.15 | -1.24% | -4.92% | -11.77% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-11-11 | -0.30 | +2.02% | -2.87% | -7.31% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-11-11 | -0.60 | -0.91% | -1.46% | -5.25% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-11-11 | -0.40 | +3.16% | -2.04% | -11.84% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-11-11 | -0.60 | +2.87% | -4.34% | -13.11% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-11-11 | -0.20 | +8.82% | -0.99% | -11.29% | False |
| OXY | Energy | rahiakil-grokbot | 2026-11-11 | +0.20 | +0.60% | +2.03% | -6.08% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-11-11 | +0.70 | +2.48% | -3.53% | +1.63% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-11-11 | -0.40 | +0.23% | -1.17% | -1.44% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-11-11 | +0.20 | +0.31% | -2.11% | -4.72% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-11-11 | -0.30 | -0.59% | +0.21% | +1.56% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-11-11 | +0.20 | -0.05% | -1.14% | -3.70% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-11-11 | +0.35 | +2.12% | -0.48% | -9.12% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-11-11 | +0.00 | +1.08% | +0.16% | -1.84% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-11-11 | +0.20 | +1.19% | -1.98% | -2.67% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-11-11 | -0.20 | +1.75% | +0.32% | -9.49% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-11-11 | +0.40 | +0.51% | -1.46% | -1.91% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-11-11 | +0.70 | -0.05% | -2.39% | -0.12% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-11-11 | +0.00 | -0.27% | -1.14% | +0.11% | False |
| SLB | Energy | rahiakil-grokbot | 2026-11-11 | +0.00 | +2.12% | -0.10% | -5.00% | False |
| SO | Utilities | rahiakil-grokbot | 2026-11-11 | +0.40 | +0.20% | -1.46% | +1.43% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-11-11 | +0.40 | +0.37% | -1.39% | -6.05% | False |
| T | Communication Services | rahiakil-grokbot | 2026-11-11 | +0.00 | +1.46% | -0.36% | -1.39% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-11-11 | +0.10 | -0.35% | +0.01% | +3.19% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-11-11 | +0.40 | -0.07% | -2.55% | -3.48% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-11-11 | +0.20 | +2.91% | +1.69% | -1.82% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-11-11 | +0.80 | +3.09% | +0.86% | -5.61% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-11-11 | +0.20 | +0.90% | -2.21% | -2.72% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-11-11 | +0.10 | -0.54% | +0.54% | -13.16% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-11-11 | +0.10 | +0.50% | +0.69% | -0.40% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-11-11 | +0.30 | +1.26% | -1.84% | +0.20% | False |
| V | Financials | rahiakil-grokbot | 2026-11-11 | +0.30 | +0.60% | -1.23% | -2.43% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-11-11 | +0.40 | -0.16% | -0.81% | -1.93% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-11-11 | +0.30 | +0.63% | -0.11% | -1.01% | False |
| WFC | Financials | rahiakil-grokbot | 2026-11-11 | +0.00 | +0.05% | -0.05% | -5.69% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-11-11 | +0.20 | +0.10% | +0.41% | +1.34% | False |
| XOM | Energy | rahiakil-grokbot | 2026-11-11 | +0.20 | +1.36% | +1.84% | -3.07% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-11-12 | +0.20 | -0.14% | +0.39% | -1.60% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-11-12 | +0.30 | -0.18% | +0.20% | -3.71% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-11-12 | -0.10 | +0.40% | +1.90% | -7.07% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-11-12 | -0.40 | -3.58% | -2.74% | -10.90% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-11-12 | +0.30 | +5.86% | -8.75% | -16.42% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-11-12 | +0.30 | -0.24% | +0.97% | -4.55% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-11-12 | +0.10 | +0.48% | -0.29% | -3.77% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-11-12 | +0.50 | +5.06% | -4.52% | -8.25% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-11-12 | +0.10 | +5.54% | -4.76% | -4.86% | False |
| AXP | Financials | rahiakil-grokbot | 2026-11-12 | +0.40 | -1.56% | +0.80% | -2.19% | False |
| BA | Industrials | rahiakil-grokbot | 2026-11-12 | -0.30 | -1.71% | -0.03% | -6.44% | False |
| BAC | Financials | rahiakil-grokbot | 2026-11-12 | +0.10 | -0.32% | +1.01% | -3.84% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-11-12 | -0.20 | +0.62% | -1.00% | -8.61% | False |
| BLK | Financials | rahiakil-grokbot | 2026-11-12 | +0.50 | -0.79% | +0.52% | -6.64% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-11-12 | +0.30 | -0.94% | +1.78% | -6.39% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-11-12 | -0.10 | +0.27% | +0.53% | -3.02% | False |
| C | Financials | rahiakil-grokbot | 2026-11-12 | +0.30 | -0.12% | -0.04% | -7.08% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-11-12 | +0.50 | +0.61% | -0.84% | -11.22% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-11-12 | +0.00 | +2.79% | -0.78% | -10.62% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-11-12 | -0.20 | -0.88% | +1.45% | +0.24% | False |
| COIN | Financials | rahiakil-grokbot | 2026-11-12 | -0.20 | -4.11% | -2.31% | -16.68% | False |
| COP | Energy | rahiakil-grokbot | 2026-11-12 | +0.05 | +1.60% | +1.59% | -2.99% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-11-12 | +0.45 | +0.42% | +1.28% | +0.15% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-11-12 | -0.20 | -0.20% | +0.12% | -15.75% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-11-12 | +0.25 | +1.24% | -6.24% | -7.17% | False |
| CVX | Energy | rahiakil-grokbot | 2026-11-12 | +0.15 | +1.44% | +1.64% | -3.76% | False |
| DE | Industrials | rahiakil-grokbot | 2026-11-12 | +0.20 | -1.87% | -0.77% | -7.94% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-11-12 | +0.10 | -1.34% | +0.37% | -1.98% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-11-12 | +0.30 | -1.19% | +0.63% | +1.71% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-11-12 | +0.00 | -0.14% | +1.30% | +1.06% | False |
| EOG | Energy | rahiakil-grokbot | 2026-11-12 | +0.25 | +1.20% | +1.74% | -3.94% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-11-12 | +0.20 | +0.44% | -1.77% | -4.63% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-11-12 | +0.40 | -0.44% | -1.69% | -7.93% | False |
| FCX | Materials | rahiakil-grokbot | 2026-11-12 | +0.25 | -2.69% | -2.00% | -18.74% | False |
| GE | Industrials | rahiakil-grokbot | 2026-11-12 | +0.40 | -3.47% | +0.29% | -3.62% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-11-12 | +0.40 | -1.05% | +0.08% | -0.85% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-11-12 | -0.10 | -2.98% | -0.29% | -5.22% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-11-12 | -0.40 | +1.79% | -0.98% | -8.72% | False |
| GS | Financials | rahiakil-grokbot | 2026-11-12 | +0.50 | -1.43% | +0.32% | -7.23% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-11-12 | -0.30 | -0.87% | +0.12% | -3.33% | False |
| HON | Industrials | rahiakil-grokbot | 2026-11-12 | +0.40 | -1.84% | -0.13% | -2.20% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-11-12 | +0.60 | -1.43% | +1.01% | -8.50% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-11-12 | +0.15 | -2.08% | -2.52% | -8.95% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-11-12 | +0.00 | -0.72% | +0.45% | -8.86% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-11-12 | +0.60 | -2.14% | +0.84% | -7.42% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-11-12 | +0.10 | +1.11% | +0.79% | -5.78% | False |
| JPM | Financials | rahiakil-grokbot | 2026-11-12 | +0.30 | -0.17% | +0.98% | -6.59% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-11-12 | +0.80 | -0.13% | +1.86% | -1.39% | False |
| LIN | Materials | rahiakil-grokbot | 2026-11-12 | +0.10 | -0.77% | +0.68% | -2.35% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-11-12 | +0.50 | -0.70% | +1.26% | -5.22% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-11-12 | +0.50 | -0.98% | -1.33% | -5.34% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-11-12 | +0.20 | -1.79% | +0.12% | -3.66% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-11-12 | +0.20 | -0.89% | -3.36% | -12.88% | False |
| MA | Financials | rahiakil-grokbot | 2026-11-12 | +0.60 | -1.23% | +1.32% | -4.00% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-11-12 | +0.60 | -1.05% | -0.35% | -2.33% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-11-12 | +0.80 | -0.43% | -0.61% | -0.47% | False |
| META | Communication Services | rahiakil-grokbot | 2026-11-12 | +0.00 | -0.82% | +2.90% | -4.39% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-11-12 | +0.70 | +0.68% | +0.92% | -4.16% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-11-12 | +0.00 | -0.16% | +0.55% | -9.62% | False |
| MS | Financials | rahiakil-grokbot | 2026-11-12 | +0.20 | -0.76% | +0.78% | -7.50% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-11-12 | -0.30 | +0.36% | +0.17% | -4.54% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-11-12 | +0.30 | -1.59% | -2.52% | -13.53% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-11-12 | +0.60 | -0.81% | -0.20% | -1.76% | False |
| NEM | Materials | rahiakil-grokbot | 2026-11-12 | -0.15 | -4.92% | +0.44% | -11.18% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-11-12 | -0.50 | -2.87% | -0.86% | -6.75% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-11-12 | +0.00 | -1.46% | +0.61% | -9.08% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-11-12 | -0.20 | -2.04% | +1.58% | -11.71% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-11-12 | -0.40 | -4.34% | -2.01% | -12.16% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-11-12 | +0.40 | -0.99% | -1.38% | -13.01% | False |
| OXY | Energy | rahiakil-grokbot | 2026-11-12 | +0.10 | +2.03% | +0.60% | -7.86% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-11-12 | -0.30 | -3.53% | -0.13% | +12.11% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-11-12 | +0.10 | -1.17% | +2.24% | -2.29% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-11-12 | +0.20 | -2.11% | +0.21% | -4.47% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-11-12 | +0.00 | +0.21% | +1.05% | -0.11% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-11-12 | +0.40 | -1.14% | +0.09% | -4.04% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-11-12 | +0.35 | -0.48% | -2.09% | -10.43% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-11-12 | +0.00 | +0.16% | +1.17% | -5.20% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-11-12 | +0.30 | -1.98% | +1.68% | -3.31% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-11-12 | +0.40 | +0.32% | -2.64% | -8.54% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-11-12 | +0.70 | -1.46% | +0.11% | -2.48% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-11-12 | +0.70 | -2.39% | -0.18% | -2.03% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-11-12 | +0.30 | -1.14% | +1.73% | +0.79% | False |
| SO | Utilities | rahiakil-grokbot | 2026-11-12 | +0.00 | -1.46% | +1.21% | +1.71% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-11-12 | +0.40 | -1.39% | +1.08% | -5.52% | False |
| T | Communication Services | rahiakil-grokbot | 2026-11-12 | -0.30 | -0.36% | +0.00% | -1.49% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-11-12 | +0.00 | +0.01% | -1.18% | +2.52% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-11-12 | +0.60 | -2.55% | +0.11% | -1.53% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-11-12 | +0.40 | +1.69% | -1.82% | -5.80% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-11-12 | +0.50 | +0.86% | -2.84% | -8.55% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-11-12 | +0.05 | -2.21% | +0.82% | -5.09% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-11-12 | +0.20 | +0.54% | +0.58% | -18.43% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-11-12 | +0.10 | +0.69% | -0.58% | -4.46% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-11-12 | +0.30 | -1.84% | +1.83% | +0.31% | False |
| V | Financials | rahiakil-grokbot | 2026-11-12 | +0.40 | -1.23% | +1.30% | -4.30% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-11-12 | +0.20 | -0.81% | -0.74% | -4.05% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-11-12 | +0.20 | -0.11% | -0.41% | -1.74% | False |
| WFC | Financials | rahiakil-grokbot | 2026-11-12 | +0.00 | -0.05% | +0.34% | -6.01% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-11-12 | -0.05 | +0.41% | +1.51% | -0.12% | False |
| XOM | Energy | rahiakil-grokbot | 2026-11-12 | +0.05 | +1.84% | +0.48% | -5.80% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-11-13 | +0.20 | +0.39% | -0.98% | -3.85% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-11-13 | +0.20 | +0.20% | -0.16% | -2.99% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-11-13 | -0.20 | +1.90% | +1.20% | -10.44% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-11-13 | -0.20 | -2.74% | -5.47% | -18.20% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-11-13 | -0.30 | -8.75% | -5.58% | -20.54% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-11-13 | +0.10 | +0.97% | -0.47% | -3.88% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-11-13 | +0.20 | -0.29% | -3.34% | -7.44% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-11-13 | +0.20 | -4.52% | -5.21% | -15.04% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-11-13 | -0.40 | -4.76% | -3.92% | -12.28% | False |
| AXP | Financials | rahiakil-grokbot | 2026-11-13 | +0.70 | +0.80% | -0.48% | -5.90% | False |
| BA | Industrials | rahiakil-grokbot | 2026-11-13 | +0.00 | -0.03% | -3.66% | -9.10% | False |
| BAC | Financials | rahiakil-grokbot | 2026-11-13 | +0.00 | +1.01% | -1.84% | -7.80% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-11-13 | -0.10 | -1.00% | -1.28% | -9.19% | False |
| BLK | Financials | rahiakil-grokbot | 2026-11-13 | +0.80 | +0.52% | -2.04% | -9.91% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-11-13 | +0.00 | +1.78% | -0.79% | -7.30% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-11-13 | +0.40 | +0.53% | -0.02% | -3.87% | False |
| C | Financials | rahiakil-grokbot | 2026-11-13 | +0.00 | -0.04% | -2.17% | -10.80% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-11-13 | +0.40 | -0.84% | -4.95% | -14.95% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-11-13 | +0.40 | -0.78% | -0.70% | -15.14% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-11-13 | -0.20 | +1.45% | +1.75% | -1.03% | False |
| COIN | Financials | rahiakil-grokbot | 2026-11-13 | -0.40 | -2.31% | -6.12% | -20.12% | False |
| COP | Energy | rahiakil-grokbot | 2026-11-13 | +0.30 | +1.59% | -0.59% | -3.70% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-11-13 | +0.70 | +1.28% | +0.68% | -0.37% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-11-13 | +0.00 | +0.12% | -1.38% | -17.09% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-11-13 | -0.20 | -6.24% | -1.17% | -5.23% | False |
| CVX | Energy | rahiakil-grokbot | 2026-11-13 | +0.20 | +1.64% | -1.25% | -4.45% | False |
| DE | Industrials | rahiakil-grokbot | 2026-11-13 | -0.30 | -0.77% | -2.90% | -9.55% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-11-13 | +0.40 | +0.37% | -1.33% | -5.43% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-11-13 | +0.20 | +0.63% | -0.23% | -0.83% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-11-13 | +0.00 | +1.30% | +1.11% | +0.48% | False |
| EOG | Energy | rahiakil-grokbot | 2026-11-13 | +0.40 | +1.74% | -1.80% | -6.14% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-11-13 | +0.30 | -1.77% | -1.02% | -7.66% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-11-13 | +0.30 | -1.69% | -4.56% | -11.80% | False |
| FCX | Materials | rahiakil-grokbot | 2026-11-13 | +0.20 | -2.00% | -6.84% | -22.37% | False |
| GE | Industrials | rahiakil-grokbot | 2026-11-13 | +0.10 | +0.29% | -2.00% | -6.69% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-11-13 | +0.50 | +0.08% | -0.30% | -0.98% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-11-13 | -0.30 | -0.29% | -2.71% | -8.48% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-11-13 | +0.40 | -0.98% | -4.07% | -10.31% | False |
| GS | Financials | rahiakil-grokbot | 2026-11-13 | +0.20 | +0.32% | -2.73% | -13.73% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-11-13 | +0.30 | +0.12% | -0.34% | -2.77% | False |
| HON | Industrials | rahiakil-grokbot | 2026-11-13 | +0.10 | -0.13% | -2.03% | -4.41% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-11-13 | -0.10 | +1.01% | -1.87% | -9.18% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-11-13 | -0.20 | -2.52% | -7.02% | -14.05% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-11-13 | +0.20 | +0.45% | +1.13% | -20.85% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-11-13 | +0.80 | +0.84% | -1.32% | -10.04% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-11-13 | +0.40 | +0.79% | -1.12% | -5.35% | False |
| JPM | Financials | rahiakil-grokbot | 2026-11-13 | -0.20 | +0.98% | -2.31% | -10.30% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-11-13 | +0.80 | +1.86% | +0.23% | -2.28% | False |
| LIN | Materials | rahiakil-grokbot | 2026-11-13 | +0.10 | +0.68% | -0.49% | -4.42% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-11-13 | +0.60 | +1.26% | -0.82% | -6.68% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-11-13 | +0.60 | -1.33% | -1.82% | -5.12% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-11-13 | -0.20 | +0.12% | -1.23% | -3.03% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-11-13 | +0.10 | -3.36% | -6.68% | -18.88% | False |
| MA | Financials | rahiakil-grokbot | 2026-11-13 | +0.60 | +1.32% | +0.08% | -5.38% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-11-13 | -0.10 | -0.35% | +0.60% | -3.74% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-11-13 | +0.30 | -0.61% | +0.99% | +0.47% | False |
| META | Communication Services | rahiakil-grokbot | 2026-11-13 | +0.10 | +2.90% | -2.38% | -12.60% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-11-13 | +0.50 | +0.92% | +0.33% | -4.79% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-11-13 | +0.50 | +0.55% | -2.23% | -9.50% | False |
| MS | Financials | rahiakil-grokbot | 2026-11-13 | +0.10 | +0.78% | -2.66% | -13.10% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-11-13 | -0.50 | +0.17% | -1.12% | -7.33% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-11-13 | +0.00 | -2.52% | -7.62% | -23.62% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-11-13 | +0.00 | -0.20% | +0.26% | -1.96% | False |
| NEM | Materials | rahiakil-grokbot | 2026-11-13 | -0.10 | +0.44% | -2.50% | -16.32% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-11-13 | +0.30 | -0.86% | -2.25% | -8.72% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-11-13 | -0.40 | +0.61% | +0.71% | -13.35% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-11-13 | -0.30 | +1.58% | -2.82% | -14.32% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-11-13 | -0.30 | -2.01% | -4.12% | -22.92% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-11-13 | +0.10 | -1.38% | -4.99% | -19.27% | False |
| OXY | Energy | rahiakil-grokbot | 2026-11-13 | +0.20 | +0.60% | -2.37% | -8.26% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-11-13 | +0.00 | -0.13% | -1.91% | +6.54% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-11-13 | +0.10 | +2.24% | +0.68% | -3.37% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-11-13 | -0.10 | +0.21% | -0.10% | -5.16% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-11-13 | +0.60 | +1.05% | +1.90% | -0.25% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-11-13 | +0.20 | +0.09% | -0.83% | -4.80% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-11-13 | -0.30 | -2.09% | -4.52% | -14.58% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-11-13 | -0.30 | +1.17% | -1.47% | -7.47% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-11-13 | -0.20 | +1.68% | -0.76% | -10.10% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-11-13 | +0.20 | -2.64% | -2.29% | -13.06% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-11-13 | +0.70 | +0.11% | -1.86% | -3.87% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-11-13 | +0.20 | -0.18% | +2.14% | -3.11% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-11-13 | +0.60 | +1.73% | -0.04% | -3.03% | False |
| SLB | Energy | rahiakil-grokbot | 2026-11-13 | +0.10 | +1.49% | -3.08% | -11.19% | False |
| SO | Utilities | rahiakil-grokbot | 2026-11-13 | -0.20 | +1.21% | +1.95% | +0.32% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-11-13 | +0.30 | +1.08% | -0.42% | -7.18% | False |
| T | Communication Services | rahiakil-grokbot | 2026-11-13 | +0.00 | +0.00% | +0.81% | +0.59% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-11-13 | +0.10 | -1.18% | -2.44% | +3.91% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-11-13 | +0.70 | +0.11% | -1.27% | -4.38% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-11-13 | +0.50 | -1.82% | -2.69% | -11.38% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-11-13 | +0.00 | -2.84% | -3.09% | -13.13% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-11-13 | +0.20 | +0.82% | +0.43% | -8.93% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-11-13 | +0.10 | +0.58% | +1.12% | -16.59% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-11-13 | +0.20 | -0.58% | +0.42% | -5.01% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-11-13 | +0.10 | +1.83% | +0.96% | -4.10% | False |
| V | Financials | rahiakil-grokbot | 2026-11-13 | +0.80 | +1.30% | +0.16% | -5.61% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-11-13 | +0.60 | -0.74% | -0.15% | -4.38% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-11-13 | +0.30 | -0.41% | -0.04% | +0.26% | False |
| WFC | Financials | rahiakil-grokbot | 2026-11-13 | +0.00 | +0.34% | -1.41% | -8.63% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-11-13 | +0.00 | +1.51% | +0.25% | -0.11% | False |
| XOM | Energy | rahiakil-grokbot | 2026-11-13 | +0.40 | +0.48% | -1.56% | -5.62% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-11-16 | +0.40 | -0.98% | -0.25% | -1.05% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-11-16 | +0.10 | -0.16% | -0.59% | -2.07% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-11-16 | +0.30 | +1.20% | -4.25% | -8.95% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-11-16 | +0.00 | -5.47% | -0.29% | -0.82% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-11-16 | -0.10 | -5.58% | -0.17% | -10.08% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-11-16 | +0.20 | -0.47% | -3.96% | -5.99% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-11-16 | -0.10 | -3.34% | +0.05% | -0.92% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-11-16 | +0.40 | -5.21% | -0.32% | -4.66% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-11-16 | -0.20 | -3.92% | +2.46% | -5.95% | False |
| AXP | Financials | rahiakil-grokbot | 2026-11-16 | +0.50 | -0.48% | -1.02% | -3.81% | False |
| BA | Industrials | rahiakil-grokbot | 2026-11-16 | -0.10 | -3.66% | -0.79% | -1.71% | False |
| BAC | Financials | rahiakil-grokbot | 2026-11-16 | -0.50 | -1.84% | -1.28% | -3.87% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-11-16 | +0.20 | -1.28% | -1.95% | -7.99% | False |
| BLK | Financials | rahiakil-grokbot | 2026-11-16 | +0.70 | -2.04% | -1.44% | -4.46% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-11-16 | +0.60 | -0.79% | -2.51% | -4.91% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-11-16 | +0.20 | -0.02% | -1.03% | -3.46% | False |
| C | Financials | rahiakil-grokbot | 2026-11-16 | +0.00 | -2.17% | -1.14% | -5.75% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-11-16 | +0.00 | -4.95% | +0.05% | -4.11% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-11-16 | +0.80 | -0.70% | -3.51% | -9.39% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-11-16 | +0.10 | +1.75% | -1.13% | -3.44% | False |
| COIN | Financials | rahiakil-grokbot | 2026-11-16 | -0.60 | -6.12% | -4.02% | -9.23% | False |
| COP | Energy | rahiakil-grokbot | 2026-11-16 | +0.00 | -0.59% | -0.74% | -5.93% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-11-16 | +0.50 | +0.68% | -0.33% | -1.42% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-11-16 | +0.20 | -1.38% | -9.45% | -13.67% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-11-16 | -0.10 | -1.17% | +0.62% | +2.41% | False |
| CVX | Energy | rahiakil-grokbot | 2026-11-16 | +0.20 | -1.25% | -0.47% | -4.26% | False |
| DE | Industrials | rahiakil-grokbot | 2026-11-16 | +0.40 | -2.90% | -0.73% | -3.20% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-11-16 | +0.30 | -1.33% | -1.80% | -1.85% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-11-16 | +0.50 | -0.23% | -1.48% | +1.32% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-11-16 | +0.10 | +1.11% | -0.57% | -0.86% | False |
| EOG | Energy | rahiakil-grokbot | 2026-11-16 | +0.50 | -1.80% | -0.36% | -6.52% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-11-16 | +0.30 | -1.02% | -0.79% | -3.71% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-11-16 | -0.50 | -4.56% | +0.07% | -0.16% | False |
| FCX | Materials | rahiakil-grokbot | 2026-11-16 | +0.70 | -6.84% | +0.20% | -9.93% | False |
| GE | Industrials | rahiakil-grokbot | 2026-11-16 | -0.40 | -2.00% | +0.38% | -1.21% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-11-16 | +0.10 | -0.30% | +1.60% | +1.80% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-11-16 | -0.10 | -2.71% | +0.45% | -2.43% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-11-16 | +0.20 | -4.07% | -1.24% | -0.57% | False |
| GS | Financials | rahiakil-grokbot | 2026-11-16 | +0.00 | -2.73% | -1.57% | -7.62% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-11-16 | +0.40 | -0.34% | -2.45% | -0.42% | False |
| HON | Industrials | rahiakil-grokbot | 2026-11-16 | -0.30 | -2.03% | +0.46% | +1.84% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-11-16 | +0.20 | -1.87% | -4.71% | -3.92% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-11-16 | -0.60 | -7.02% | -0.54% | +7.55% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-11-16 | +0.30 | +1.13% | -7.17% | -20.29% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-11-16 | +0.80 | -1.32% | -1.65% | -4.92% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-11-16 | +0.50 | -1.12% | -1.36% | -4.42% | False |
| JPM | Financials | rahiakil-grokbot | 2026-11-16 | +0.00 | -2.31% | -2.44% | -6.37% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-11-16 | +0.40 | +0.23% | -0.69% | -3.62% | False |
| LIN | Materials | rahiakil-grokbot | 2026-11-16 | +0.10 | -0.49% | -1.60% | -1.23% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-11-16 | +0.50 | -0.82% | -1.13% | -4.68% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-11-16 | +0.50 | -1.82% | +0.88% | -2.31% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-11-16 | +0.00 | -1.23% | -1.99% | +0.54% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-11-16 | +0.10 | -6.68% | -0.07% | -0.51% | False |
| MA | Financials | rahiakil-grokbot | 2026-11-16 | +0.50 | +0.08% | -2.41% | -3.96% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-11-16 | +0.40 | +0.60% | -0.70% | -2.20% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-11-16 | +0.10 | +0.99% | +0.42% | +0.62% | False |
| META | Communication Services | rahiakil-grokbot | 2026-11-16 | -0.30 | -2.38% | -1.20% | -4.60% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-11-16 | +0.20 | +0.33% | -1.83% | -6.46% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-11-16 | +0.00 | -2.23% | -0.75% | -6.22% | False |
| MS | Financials | rahiakil-grokbot | 2026-11-16 | +0.10 | -2.66% | -1.10% | -6.99% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-11-16 | -0.30 | -1.12% | -2.27% | -4.74% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-11-16 | -0.50 | -7.62% | -0.92% | -1.57% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-11-16 | -0.40 | +0.26% | -1.08% | -1.61% | False |
| NEM | Materials | rahiakil-grokbot | 2026-11-16 | -0.20 | -2.50% | +0.86% | -8.68% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-11-16 | -0.40 | -2.25% | -1.76% | -4.36% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-11-16 | -0.20 | +0.71% | -6.30% | -11.76% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-11-16 | -0.20 | -2.82% | -6.51% | -7.70% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-11-16 | -0.50 | -4.12% | -0.44% | +5.71% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-11-16 | -0.40 | -4.99% | -3.43% | -4.54% | False |
| OXY | Energy | rahiakil-grokbot | 2026-11-16 | -0.20 | -2.37% | -1.46% | -8.12% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-11-16 | +0.00 | -1.91% | -2.15% | +11.81% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-11-16 | +0.10 | +0.68% | -3.01% | -4.25% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-11-16 | +0.00 | -0.10% | -1.35% | -5.06% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-11-16 | -0.60 | +1.90% | -0.75% | -1.98% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-11-16 | +0.00 | -0.83% | -1.60% | -1.93% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-11-16 | -0.50 | -4.52% | -2.39% | -0.64% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-11-16 | +0.30 | -1.47% | -0.85% | -6.91% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-11-16 | -0.40 | -0.76% | -1.22% | -6.10% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-11-16 | -0.40 | -2.29% | -1.10% | -1.86% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-11-16 | +0.70 | -1.86% | +1.60% | +0.32% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-11-16 | +0.30 | +2.14% | -1.13% | -2.17% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-11-16 | +0.00 | -0.04% | -1.18% | -0.61% | False |
| SLB | Energy | rahiakil-grokbot | 2026-11-16 | +0.10 | -3.08% | -2.26% | -7.83% | False |
| SO | Utilities | rahiakil-grokbot | 2026-11-16 | -0.30 | +1.95% | -1.10% | -1.62% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-11-16 | +0.60 | -0.42% | -4.08% | -4.16% | False |
| T | Communication Services | rahiakil-grokbot | 2026-11-16 | +0.30 | +0.81% | -0.31% | -0.27% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-11-16 | -0.30 | -2.44% | -0.95% | +6.22% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-11-16 | +0.00 | -1.27% | -0.66% | -0.47% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-11-16 | -0.20 | -2.69% | +0.10% | +1.51% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-11-16 | +0.10 | -3.09% | +0.56% | -1.03% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-11-16 | -0.10 | +0.43% | -1.69% | -8.46% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-11-16 | +0.20 | +1.12% | -5.42% | -18.43% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-11-16 | +0.60 | +0.42% | -2.20% | -4.88% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-11-16 | +0.10 | +0.96% | -1.35% | -2.96% | False |
| V | Financials | rahiakil-grokbot | 2026-11-16 | +0.60 | +0.16% | -2.27% | -4.00% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-11-16 | +0.30 | -0.15% | -0.67% | +0.14% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-11-16 | -0.20 | -0.04% | -0.88% | +0.24% | False |
| WFC | Financials | rahiakil-grokbot | 2026-11-16 | -0.40 | -1.41% | -2.53% | -5.70% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-11-16 | +0.20 | +0.25% | -0.69% | +0.91% | False |
| XOM | Energy | rahiakil-grokbot | 2026-11-16 | +0.30 | -1.56% | +0.20% | -5.97% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-11-17 | +0.30 | -0.25% | +0.15% | +0.61% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-11-17 | +0.40 | -0.59% | -2.33% | +2.55% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-11-17 | -0.20 | -4.25% | -3.97% | -1.47% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-11-17 | -0.60 | -0.29% | +0.88% | -7.15% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-11-17 | +0.30 | -0.17% | +5.31% | -17.91% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-11-17 | +0.70 | -3.96% | +0.90% | -0.19% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-11-17 | +0.20 | +0.05% | +3.82% | -2.17% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-11-17 | +0.10 | -0.32% | +4.03% | -9.58% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-11-17 | +0.40 | +2.46% | +3.64% | -11.86% | False |
| AXP | Financials | rahiakil-grokbot | 2026-11-17 | +0.40 | -1.02% | -0.12% | -2.26% | False |
| BA | Industrials | rahiakil-grokbot | 2026-11-17 | -0.60 | -0.79% | -0.61% | -0.20% | False |
| BAC | Financials | rahiakil-grokbot | 2026-11-17 | +0.20 | -1.28% | -1.07% | -1.78% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-11-17 | +0.40 | -1.95% | -0.76% | -5.06% | False |
| BLK | Financials | rahiakil-grokbot | 2026-11-17 | +0.20 | -1.44% | -0.97% | -2.93% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-11-17 | +0.20 | -2.51% | -2.92% | +1.09% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-11-17 | +0.70 | -1.03% | -2.07% | -1.63% | False |
| C | Financials | rahiakil-grokbot | 2026-11-17 | +0.30 | -1.14% | -2.17% | -5.08% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-11-17 | -0.50 | +0.05% | -2.11% | -5.28% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-11-17 | +0.80 | -3.51% | -1.99% | -8.67% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-11-17 | +0.00 | -1.13% | -0.28% | +0.28% | False |
| COIN | Financials | rahiakil-grokbot | 2026-11-17 | -0.40 | -4.02% | -3.92% | -11.02% | False |
| COP | Energy | rahiakil-grokbot | 2026-11-17 | -0.10 | -0.74% | -3.64% | -3.47% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-11-17 | +0.20 | -0.33% | -1.21% | +1.11% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-11-17 | -0.50 | -9.45% | -2.12% | -0.65% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-11-17 | +0.50 | +0.62% | +2.18% | -1.18% | False |
| CVX | Energy | rahiakil-grokbot | 2026-11-17 | +0.10 | -0.47% | -3.95% | -2.62% | False |
| DE | Industrials | rahiakil-grokbot | 2026-11-17 | +0.20 | -0.73% | -0.69% | -5.46% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-11-17 | +0.30 | -1.80% | +1.24% | +1.47% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-11-17 | +0.60 | -1.48% | +4.63% | +4.76% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-11-17 | +0.00 | -0.57% | +0.16% | +0.86% | False |
| EOG | Energy | rahiakil-grokbot | 2026-11-17 | +0.40 | -0.36% | -3.37% | -5.37% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-11-17 | +0.70 | -0.79% | +0.66% | -4.55% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-11-17 | -0.20 | +0.07% | +0.36% | -5.29% | False |
| FCX | Materials | rahiakil-grokbot | 2026-11-17 | -0.60 | +0.20% | -6.96% | -13.69% | False |
| GE | Industrials | rahiakil-grokbot | 2026-11-17 | +0.30 | +0.38% | +0.52% | -2.56% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-11-17 | +0.10 | +1.60% | -0.75% | +4.72% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-11-17 | +0.00 | +0.45% | -2.28% | -2.06% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-11-17 | +0.10 | -1.24% | +0.80% | -0.41% | False |
| GS | Financials | rahiakil-grokbot | 2026-11-17 | +0.70 | -1.57% | -0.49% | -8.15% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-11-17 | +0.50 | -2.45% | -0.40% | +4.33% | False |
| HON | Industrials | rahiakil-grokbot | 2026-11-17 | +0.10 | +0.46% | +1.71% | +2.68% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-11-17 | -0.80 | -4.71% | -1.11% | +1.96% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-11-17 | -0.40 | -0.54% | -0.91% | -0.67% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-11-17 | -0.60 | -7.17% | -2.35% | -12.90% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-11-17 | +0.80 | -1.65% | -2.23% | +0.91% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-11-17 | +0.30 | -1.36% | -2.15% | -0.31% | False |
| JPM | Financials | rahiakil-grokbot | 2026-11-17 | -0.30 | -2.44% | -1.77% | -3.90% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-11-17 | +0.90 | -0.69% | -0.71% | -1.18% | False |
| LIN | Materials | rahiakil-grokbot | 2026-11-17 | +0.10 | -1.60% | -0.57% | +0.33% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-11-17 | +0.50 | -1.13% | -2.32% | -0.56% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-11-17 | +0.00 | +0.88% | -2.06% | -0.63% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-11-17 | +0.00 | -1.99% | +1.05% | +4.80% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-11-17 | -0.70 | -0.07% | +0.47% | -6.90% | False |
| MA | Financials | rahiakil-grokbot | 2026-11-17 | +0.40 | -2.41% | -0.37% | +0.26% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-11-17 | +0.60 | -0.70% | +0.75% | -1.37% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-11-17 | +0.10 | +0.42% | -0.65% | +1.77% | False |
| META | Communication Services | rahiakil-grokbot | 2026-11-17 | +0.00 | -1.20% | -0.40% | -4.69% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-11-17 | +0.10 | -1.83% | -1.55% | -3.41% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-11-17 | -0.30 | -0.75% | -3.90% | -1.26% | False |
| MS | Financials | rahiakil-grokbot | 2026-11-17 | +0.50 | -1.10% | -1.29% | -8.03% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-11-17 | -0.40 | -2.27% | +0.40% | -1.81% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-11-17 | -0.80 | -0.92% | -1.00% | -11.60% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-11-17 | +0.70 | -1.08% | +0.43% | +0.19% | False |
| NEM | Materials | rahiakil-grokbot | 2026-11-17 | -0.50 | +0.86% | -6.05% | -10.40% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-11-17 | -0.70 | -1.76% | +0.23% | -1.36% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-11-17 | -0.70 | -6.30% | +1.28% | -0.28% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-11-17 | -0.70 | -6.51% | -2.49% | -1.25% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-11-17 | +0.10 | -0.44% | -2.89% | -0.05% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-11-17 | -0.30 | -3.43% | -0.97% | -4.78% | False |
| OXY | Energy | rahiakil-grokbot | 2026-11-17 | -0.20 | -1.46% | -4.88% | -5.56% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-11-17 | +0.20 | -2.15% | +9.90% | +14.13% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-11-17 | -0.60 | -3.01% | -0.11% | +0.46% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-11-17 | +0.20 | -1.35% | -1.44% | -0.04% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-11-17 | +0.70 | -0.75% | -0.83% | +0.44% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-11-17 | +0.60 | -1.60% | -0.27% | +1.40% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-11-17 | -0.30 | -2.39% | +0.07% | +2.95% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-11-17 | +0.60 | -0.85% | -0.85% | -5.37% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-11-17 | +0.00 | -1.22% | -0.38% | -3.34% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-11-17 | -0.70 | -1.10% | -4.12% | -1.03% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-11-17 | +0.70 | +1.60% | -0.28% | -0.97% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-11-17 | +0.50 | -1.13% | +1.51% | -1.03% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-11-17 | +0.10 | -1.18% | +0.78% | +2.25% | False |
| SLB | Energy | rahiakil-grokbot | 2026-11-17 | -0.30 | -2.26% | -1.10% | -4.00% | False |
| SO | Utilities | rahiakil-grokbot | 2026-11-17 | +0.60 | -1.10% | +0.87% | +0.54% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-11-17 | +0.20 | -4.08% | -1.32% | +0.62% | False |
| T | Communication Services | rahiakil-grokbot | 2026-11-17 | +0.00 | -0.31% | -1.53% | +2.65% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-11-17 | -0.40 | -0.95% | +8.05% | +10.79% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-11-17 | +0.00 | -0.66% | +0.87% | +1.29% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-11-17 | +0.00 | +0.10% | +0.95% | +1.20% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-11-17 | +0.00 | +0.56% | -1.16% | -12.65% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-11-17 | -0.20 | -1.69% | -0.07% | -5.97% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-11-17 | -0.40 | -5.42% | -10.21% | -12.27% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-11-17 | +0.10 | -2.20% | +1.30% | -2.09% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-11-17 | +0.30 | -1.35% | +0.65% | +0.47% | False |
| V | Financials | rahiakil-grokbot | 2026-11-17 | -0.60 | -2.27% | -0.37% | +0.00% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-11-17 | +0.60 | -0.67% | +0.42% | +5.56% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-11-17 | +0.40 | -0.88% | +0.44% | +2.68% | False |
| WFC | Financials | rahiakil-grokbot | 2026-11-17 | +0.10 | -2.53% | -2.14% | -1.81% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-11-17 | +0.80 | -0.69% | -0.13% | +3.76% | False |
| XOM | Energy | rahiakil-grokbot | 2026-11-17 | +0.00 | +0.20% | -3.97% | -5.37% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-11-18 | +0.80 | +0.15% | -0.92% | +0.89% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-11-18 | +0.60 | -2.33% | -0.86% | +2.96% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-11-18 | +0.00 | -3.97% | -2.00% | +2.93% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-11-18 | +0.50 | +0.88% | -3.65% | -11.54% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-11-18 | +0.40 | +5.31% | -7.72% | -23.41% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-11-18 | +0.10 | +0.90% | -1.99% | -0.12% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-11-18 | +0.30 | +3.82% | -3.87% | -8.71% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-11-18 | +0.40 | +4.03% | -2.24% | -15.44% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-11-18 | +0.50 | +3.64% | -2.09% | -15.02% | False |
| AXP | Financials | rahiakil-grokbot | 2026-11-18 | +0.40 | -0.12% | -1.36% | -0.95% | False |
| BA | Industrials | rahiakil-grokbot | 2026-11-18 | -0.30 | -0.61% | -1.47% | +0.99% | False |
| BAC | Financials | rahiakil-grokbot | 2026-11-18 | +0.00 | -1.07% | -0.70% | -0.76% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-11-18 | +0.00 | -0.76% | -3.89% | -2.47% | False |
| BLK | Financials | rahiakil-grokbot | 2026-11-18 | +0.00 | -0.97% | -2.86% | -2.34% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-11-18 | +0.30 | -2.92% | -2.05% | +3.36% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-11-18 | +0.60 | -2.07% | -0.45% | +0.82% | False |
| C | Financials | rahiakil-grokbot | 2026-11-18 | +0.10 | -2.17% | -1.76% | -3.42% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-11-18 | -0.40 | -2.11% | -3.83% | -2.70% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-11-18 | +0.00 | -1.99% | -4.08% | -10.45% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-11-18 | +0.00 | -0.28% | -1.51% | +1.94% | False |
| COIN | Financials | rahiakil-grokbot | 2026-11-18 | +0.00 | -3.92% | -1.48% | -6.14% | False |
| COP | Energy | rahiakil-grokbot | 2026-11-18 | -0.20 | -3.64% | +0.44% | +0.46% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-11-18 | +0.60 | -1.21% | -0.25% | +1.89% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-11-18 | -0.50 | -2.12% | -3.72% | +3.58% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-11-18 | +0.10 | +2.18% | -2.55% | -3.07% | False |
| CVX | Energy | rahiakil-grokbot | 2026-11-18 | -0.40 | -3.95% | +0.30% | +2.46% | False |
| DE | Industrials | rahiakil-grokbot | 2026-11-18 | +0.20 | -0.69% | -3.08% | -0.58% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-11-18 | +0.20 | +1.24% | -0.45% | -0.54% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-11-18 | +0.10 | +4.63% | -1.72% | +2.65% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-11-18 | +0.10 | +0.16% | -0.92% | +1.42% | False |
| EOG | Energy | rahiakil-grokbot | 2026-11-18 | +0.70 | -3.37% | -0.13% | -0.92% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-11-18 | +0.80 | +0.66% | -1.78% | -5.62% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-11-18 | +0.00 | +0.36% | -2.30% | -6.07% | False |
| FCX | Materials | rahiakil-grokbot | 2026-11-18 | -0.70 | -6.96% | -4.53% | -5.64% | False |
| GE | Industrials | rahiakil-grokbot | 2026-11-18 | +0.60 | +0.52% | -2.81% | -3.39% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-11-18 | +0.20 | -0.75% | -1.45% | +4.59% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-11-18 | +0.00 | -2.28% | -0.46% | +2.26% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-11-18 | +0.10 | +0.80% | -3.46% | -3.31% | False |
| GS | Financials | rahiakil-grokbot | 2026-11-18 | +0.30 | -0.49% | -2.94% | -8.26% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-11-18 | +0.00 | -0.40% | -0.28% | +7.00% | False |
| HON | Industrials | rahiakil-grokbot | 2026-11-18 | +0.50 | +1.71% | -2.18% | +1.08% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-11-18 | -0.80 | -1.11% | -2.03% | +6.54% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-11-18 | -0.40 | -0.91% | +1.92% | -0.37% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-11-18 | -0.50 | -2.35% | -1.03% | -13.26% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-11-18 | +0.80 | -2.23% | -3.26% | +1.48% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-11-18 | +0.20 | -2.15% | -2.04% | +0.96% | False |
| JPM | Financials | rahiakil-grokbot | 2026-11-18 | -0.20 | -1.77% | -1.20% | -2.27% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-11-18 | +0.20 | -0.71% | -2.04% | -0.51% | False |
| LIN | Materials | rahiakil-grokbot | 2026-11-18 | +0.00 | -0.57% | -0.38% | +2.43% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-11-18 | +0.70 | -2.32% | -2.29% | +0.68% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-11-18 | +0.60 | -2.06% | -1.10% | +3.64% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-11-18 | +0.10 | +1.05% | -1.63% | +5.78% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-11-18 | -0.40 | +0.47% | -3.77% | -12.60% | False |
| MA | Financials | rahiakil-grokbot | 2026-11-18 | +0.40 | -0.37% | -2.62% | +2.58% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-11-18 | +0.10 | +0.75% | -2.62% | -2.21% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-11-18 | -0.20 | -0.65% | -0.61% | +3.46% | False |
| META | Communication Services | rahiakil-grokbot | 2026-11-18 | -0.20 | -0.40% | -3.27% | -1.05% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-11-18 | +0.60 | -1.55% | -2.07% | +0.03% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-11-18 | +0.00 | -3.90% | -3.61% | +1.82% | False |
| MS | Financials | rahiakil-grokbot | 2026-11-18 | +0.50 | -1.29% | -3.42% | -7.52% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-11-18 | +0.30 | +0.40% | -1.78% | -3.43% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-11-18 | +0.20 | -1.00% | -2.10% | -14.75% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-11-18 | +0.00 | +0.43% | -1.17% | +0.74% | False |
| NEM | Materials | rahiakil-grokbot | 2026-11-18 | -0.60 | -6.05% | -4.29% | -2.70% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-11-18 | +0.30 | +0.23% | -2.27% | -0.69% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-11-18 | -0.30 | +1.28% | -5.45% | +0.96% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-11-18 | -0.20 | -2.49% | -1.90% | +1.73% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-11-18 | -0.60 | -2.89% | -3.30% | -1.10% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-11-18 | +0.20 | -0.97% | -2.92% | -8.79% | False |
| OXY | Energy | rahiakil-grokbot | 2026-11-18 | -0.10 | -4.88% | +0.09% | +0.35% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-11-18 | +0.70 | +9.90% | +6.42% | +4.77% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-11-18 | +0.30 | -0.11% | -2.02% | +1.45% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-11-18 | +0.70 | -1.44% | -1.85% | +1.43% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-11-18 | +0.70 | -0.83% | -1.43% | +1.73% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-11-18 | +0.00 | -0.27% | -1.49% | +1.45% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-11-18 | +0.00 | +0.07% | -1.91% | +4.42% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-11-18 | +0.10 | -0.85% | -3.27% | -4.36% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-11-18 | -0.60 | -0.38% | -2.63% | -0.14% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-11-18 | -0.30 | -4.12% | +1.38% | +5.54% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-11-18 | +0.70 | -0.28% | -2.03% | -0.26% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-11-18 | +0.00 | +1.51% | -4.25% | -1.26% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-11-18 | +0.60 | +0.78% | -0.48% | +0.96% | False |
| SLB | Energy | rahiakil-grokbot | 2026-11-18 | -0.30 | -1.10% | -1.05% | +0.23% | False |
| SO | Utilities | rahiakil-grokbot | 2026-11-18 | +0.50 | +0.87% | -1.19% | +0.62% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-11-18 | +0.00 | -1.32% | -0.83% | +3.44% | False |
| T | Communication Services | rahiakil-grokbot | 2026-11-18 | +0.00 | -1.53% | -0.46% | +4.65% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-11-18 | +0.70 | +8.05% | -0.63% | +4.13% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-11-18 | +0.10 | +0.87% | -0.58% | -1.04% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-11-18 | +0.00 | +0.95% | -2.43% | -0.93% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-11-18 | +0.60 | -1.16% | -2.28% | -7.61% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-11-18 | +0.50 | -0.07% | -4.60% | -3.50% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-11-18 | -0.70 | -10.21% | -5.55% | -1.06% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-11-18 | +0.10 | +1.30% | -3.41% | -0.84% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-11-18 | +0.80 | +0.65% | -1.73% | +0.40% | False |
| V | Financials | rahiakil-grokbot | 2026-11-18 | +0.60 | -0.37% | -3.12% | +2.21% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-11-18 | +0.70 | +0.42% | -2.94% | +5.16% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-11-18 | +0.00 | +0.44% | -0.85% | +2.49% | False |
| WFC | Financials | rahiakil-grokbot | 2026-11-18 | +0.50 | -2.14% | -0.38% | +0.02% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-11-18 | +0.80 | -0.13% | -1.04% | +3.60% | False |
| XOM | Energy | rahiakil-grokbot | 2026-11-18 | -0.30 | -3.97% | -1.03% | -1.56% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-11-19 | -0.40 | -0.92% | -1.90% | +2.39% | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-11-19 | +0.60 | -0.86% | +0.94% | +3.12% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-11-19 | -0.30 | -2.00% | -1.79% | +6.08% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-11-19 | +0.40 | -3.65% | -10.71% | -7.11% | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-11-19 | -0.70 | -7.72% | -13.25% | -14.84% | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-11-19 | +0.30 | -1.99% | +1.69% | +2.36% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-11-19 | +0.00 | -3.87% | -4.10% | -1.44% | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-11-19 | +0.50 | -2.24% | -11.59% | -8.55% | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-11-19 | +0.20 | -2.09% | -12.19% | -10.25% | False |
| AXP | Financials | rahiakil-grokbot | 2026-11-19 | +0.40 | -1.36% | -3.02% | +1.79% | False |
| BA | Industrials | rahiakil-grokbot | 2026-11-19 | -0.20 | -1.47% | -2.88% | +4.01% | False |
| BAC | Financials | rahiakil-grokbot | 2026-11-19 | +0.30 | -0.70% | -3.15% | +1.29% | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-11-19 | +0.20 | -3.89% | -1.64% | +1.95% | False |
| BLK | Financials | rahiakil-grokbot | 2026-11-19 | +0.30 | -2.86% | -3.00% | +2.74% | False |
| BMY | Health Care | rahiakil-grokbot | 2026-11-19 | +0.40 | -2.05% | +0.79% | +5.37% | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-11-19 | +0.50 | -0.45% | -0.36% | +1.70% | False |
| C | Financials | rahiakil-grokbot | 2026-11-19 | -0.10 | -1.76% | -4.04% | +0.65% | False |
| CAT | Industrials | rahiakil-grokbot | 2026-11-19 | -0.30 | -3.83% | -5.01% | +4.50% | False |
| CEG | Utilities | rahiakil-grokbot | 2026-11-19 | +0.10 | -4.08% | -5.80% | -6.26% | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-11-19 | +0.10 | -1.51% | +0.16% | +4.83% | False |
| COIN | Financials | rahiakil-grokbot | 2026-11-19 | -0.20 | -1.48% | -6.34% | -1.32% | False |
| COP | Energy | rahiakil-grokbot | 2026-11-19 | +0.30 | +0.44% | +0.84% | +1.83% | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-11-19 | +0.50 | -0.25% | +0.76% | +3.09% | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-11-19 | -0.20 | -3.72% | -1.47% | +7.90% | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-11-19 | -0.10 | -2.55% | -4.29% | +1.89% | False |
| CVX | Energy | rahiakil-grokbot | 2026-11-19 | -0.20 | +0.30% | +0.91% | +3.60% | False |
| DE | Industrials | rahiakil-grokbot | 2026-11-19 | +0.20 | -3.08% | -2.50% | +5.90% | False |
| DHR | Health Care | rahiakil-grokbot | 2026-11-19 | +0.00 | -0.45% | -3.16% | +0.46% | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-11-19 | +0.70 | -1.72% | -1.89% | +5.30% | False |
| DUK | Utilities | rahiakil-grokbot | 2026-11-19 | +0.30 | -0.92% | +0.71% | +2.43% | False |
| EOG | Energy | rahiakil-grokbot | 2026-11-19 | +0.00 | -0.13% | -0.60% | +0.50% | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-11-19 | +0.40 | -1.78% | -4.89% | -3.63% | False |
| ETN | Industrials | rahiakil-grokbot | 2026-11-19 | -0.30 | -2.30% | -5.82% | -1.74% | False |
| FCX | Materials | rahiakil-grokbot | 2026-11-19 | -0.70 | -4.53% | -6.37% | +2.75% | False |
| GE | Industrials | rahiakil-grokbot | 2026-11-19 | +0.50 | -2.81% | -2.90% | +1.45% | False |
| GILD | Health Care | rahiakil-grokbot | 2026-11-19 | +0.30 | -1.45% | -0.06% | +6.33% | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-11-19 | -0.10 | -0.46% | -3.72% | +4.25% | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-11-19 | +0.80 | -3.46% | -2.70% | +0.25% | False |
| GS | Financials | rahiakil-grokbot | 2026-11-19 | +0.10 | -2.94% | -6.71% | -3.96% | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-11-19 | +0.80 | -0.28% | +0.70% | +7.11% | False |
| HON | Industrials | rahiakil-grokbot | 2026-11-19 | +0.20 | -2.18% | -2.39% | +4.43% | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-11-19 | -0.80 | -2.03% | +0.25% | +10.89% | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-11-19 | +0.60 | +1.92% | -7.97% | +0.61% | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-11-19 | +0.00 | -1.03% | -12.77% | -11.51% | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-11-19 | +0.20 | -3.26% | -2.01% | +5.50% | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-11-19 | +0.10 | -2.04% | +1.25% | +3.91% | False |
| JPM | Financials | rahiakil-grokbot | 2026-11-19 | -0.40 | -1.20% | -3.03% | +1.19% | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-11-19 | -0.30 | -2.04% | +0.94% | +1.57% | False |
| LIN | Materials | rahiakil-grokbot | 2026-11-19 | +0.50 | -0.38% | -1.45% | +4.09% | False |
| LLY | Health Care | rahiakil-grokbot | 2026-11-19 | +0.70 | -2.29% | -0.30% | +3.24% | False |
| LMT | Industrials | rahiakil-grokbot | 2026-11-19 | +0.40 | -1.10% | -1.11% | +5.70% | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-11-19 | -0.30 | -1.63% | +0.78% | +7.71% | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-11-19 | +0.10 | -3.77% | -10.02% | -7.24% | False |
| MA | Financials | rahiakil-grokbot | 2026-11-19 | -0.20 | -2.62% | -0.15% | +6.51% | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-11-19 | +0.30 | -2.62% | -1.79% | +1.02% | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-11-19 | +0.40 | -0.61% | +0.33% | +3.82% | False |
| META | Communication Services | rahiakil-grokbot | 2026-11-19 | +0.00 | -3.27% | -5.93% | +5.30% | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-11-19 | -0.20 | -2.07% | +0.25% | +2.83% | False |
| MRK | Health Care | rahiakil-grokbot | 2026-11-19 | -0.50 | -3.61% | +0.69% | +6.50% | False |
| MS | Financials | rahiakil-grokbot | 2026-11-19 | +0.00 | -3.42% | -5.32% | -1.94% | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-11-19 | +0.30 | -1.78% | -2.77% | -1.48% | False |
| MU | Information Technology | rahiakil-grokbot | 2026-11-19 | +0.60 | -2.10% | -13.89% | -7.43% | False |
| NEE | Utilities | rahiakil-grokbot | 2026-11-19 | +0.00 | -1.17% | -0.41% | +1.48% | False |
| NEM | Materials | rahiakil-grokbot | 2026-11-19 | -0.60 | -4.29% | -5.37% | +6.04% | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-11-19 | -0.60 | -2.27% | -2.96% | +3.49% | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-11-19 | -0.60 | -5.45% | -4.11% | +8.78% | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-11-19 | -0.30 | -1.90% | -1.42% | +4.12% | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-11-19 | -0.50 | -3.30% | -14.01% | +1.67% | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-11-19 | -0.60 | -2.92% | -8.48% | -3.51% | False |
| OXY | Energy | rahiakil-grokbot | 2026-11-19 | -0.40 | +0.09% | +0.17% | +1.05% | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-11-19 | +0.70 | +6.42% | -5.09% | -0.53% | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-11-19 | -0.50 | -2.02% | +1.11% | +3.96% | False |
| PFE | Health Care | rahiakil-grokbot | 2026-11-19 | +0.80 | -1.85% | -0.51% | +3.65% | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-11-19 | +0.40 | -1.43% | +0.91% | +3.04% | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-11-19 | +0.20 | -1.49% | -0.70% | +3.07% | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-11-19 | +0.40 | -1.91% | -6.63% | +11.67% | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-11-19 | -0.40 | -3.27% | -1.26% | +0.86% | False |
| PYPL | Financials | rahiakil-grokbot | 2026-11-19 | +0.00 | -2.63% | -5.46% | +4.98% | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-11-19 | +0.20 | +1.38% | -7.45% | +10.42% | False |
| RTX | Industrials | rahiakil-grokbot | 2026-11-19 | +0.10 | -2.03% | -1.32% | +2.55% | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-11-19 | -0.20 | -4.25% | -1.28% | +4.37% | False |
| SCHW | Financials | rahiakil-grokbot | 2026-11-19 | +0.50 | -0.48% | -2.13% | +2.52% | False |
| SLB | Energy | rahiakil-grokbot | 2026-11-19 | -0.50 | -1.05% | -4.20% | +3.60% | False |
| SO | Utilities | rahiakil-grokbot | 2026-11-19 | +0.20 | -1.19% | -0.17% | +1.91% | False |
| SPGI | Financials | rahiakil-grokbot | 2026-11-19 | -0.60 | -0.83% | -0.70% | +4.10% | False |
| T | Communication Services | rahiakil-grokbot | 2026-11-19 | +0.00 | -0.46% | +2.11% | +6.43% | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-11-19 | +0.10 | -0.63% | +0.15% | +2.72% | False |
| TMO | Health Care | rahiakil-grokbot | 2026-11-19 | +0.70 | -0.58% | -2.79% | -0.96% | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-11-19 | +0.60 | -2.43% | -7.64% | +6.52% | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-11-19 | +0.50 | -2.28% | -7.70% | -1.85% | False |
| UBER | Industrials | rahiakil-grokbot | 2026-11-19 | +0.10 | -4.60% | -3.25% | +1.72% | False |
| UNH | Health Care | rahiakil-grokbot | 2026-11-19 | -0.80 | -5.55% | +2.84% | +6.55% | False |
| UNP | Industrials | rahiakil-grokbot | 2026-11-19 | -0.40 | -3.41% | -1.15% | +2.41% | False |
| UPS | Industrials | rahiakil-grokbot | 2026-11-19 | +0.60 | -1.73% | -2.65% | +3.03% | False |
| V | Financials | rahiakil-grokbot | 2026-11-19 | -0.60 | -3.12% | -0.09% | +7.00% | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-11-19 | +0.10 | -2.94% | -1.08% | +2.52% | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-11-19 | -0.30 | -0.85% | +1.62% | +4.89% | False |
| WFC | Financials | rahiakil-grokbot | 2026-11-19 | +0.00 | -0.38% | -2.47% | +2.20% | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-11-19 | +0.60 | -1.04% | +1.52% | +5.19% | False |
| XOM | Energy | rahiakil-grokbot | 2026-11-19 | +0.10 | -1.03% | +0.67% | +1.34% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.15 | -1.90% | +1.90% |  | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-11-20 | +0.25 | +0.94% | +0.79% |  | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.05 | -1.79% | +2.88% |  | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.30 | -10.71% | +14.62% |  | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.20 | -13.25% | +6.85% |  | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-11-20 | +0.05 | +1.69% | -2.66% |  | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-11-20 | +0.00 | -4.10% | +3.47% |  | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.10 | -11.59% | +6.38% |  | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.25 | -12.19% | +3.00% |  | False |
| AXP | Financials | rahiakil-grokbot | 2026-11-20 | +0.10 | -3.02% | +1.72% |  | False |
| BA | Industrials | rahiakil-grokbot | 2026-11-20 | -0.25 | -2.88% | +4.17% |  | False |
| BAC | Financials | rahiakil-grokbot | 2026-11-20 | +0.00 | -3.15% | +2.34% |  | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-11-20 | -0.10 | -1.64% | +0.02% |  | False |
| BLK | Financials | rahiakil-grokbot | 2026-11-20 | -0.10 | -3.00% | +3.88% |  | False |
| BMY | Health Care | rahiakil-grokbot | 2026-11-20 | +0.05 | +0.79% | +1.77% |  | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-11-20 | +0.15 | -0.36% | +0.41% |  | False |
| C | Financials | rahiakil-grokbot | 2026-11-20 | -0.20 | -4.04% | +3.37% |  | False |
| CAT | Industrials | rahiakil-grokbot | 2026-11-20 | -0.20 | -5.01% | +7.17% |  | False |
| CEG | Utilities | rahiakil-grokbot | 2026-11-20 | -0.05 | -5.80% | +6.03% |  | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-11-20 | +0.05 | +0.16% | -0.72% |  | False |
| COIN | Financials | rahiakil-grokbot | 2026-11-20 | -0.45 | -6.34% | +6.68% |  | False |
| COP | Energy | rahiakil-grokbot | 2026-11-20 | +0.20 | +0.84% | -2.89% |  | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-11-20 | +0.30 | +0.76% | -0.38% |  | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.15 | -1.47% | +2.68% |  | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-11-20 | +0.15 | -4.29% | +6.80% |  | False |
| CVX | Energy | rahiakil-grokbot | 2026-11-20 | +0.05 | +0.91% | -1.06% |  | False |
| DE | Industrials | rahiakil-grokbot | 2026-11-20 | +0.00 | -2.50% | +3.90% |  | False |
| DHR | Health Care | rahiakil-grokbot | 2026-11-20 | +0.10 | -3.16% | +2.41% |  | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-11-20 | +0.10 | -1.89% | +1.94% |  | False |
| DUK | Utilities | rahiakil-grokbot | 2026-11-20 | +0.30 | +0.71% | -0.24% |  | False |
| EOG | Energy | rahiakil-grokbot | 2026-11-20 | +0.05 | -0.60% | -2.19% |  | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-11-20 | +0.00 | -4.89% | +3.22% |  | False |
| ETN | Industrials | rahiakil-grokbot | 2026-11-20 | -0.35 | -5.82% | +8.03% |  | False |
| FCX | Materials | rahiakil-grokbot | 2026-11-20 | -0.15 | -6.37% | +8.09% |  | False |
| GE | Industrials | rahiakil-grokbot | 2026-11-20 | -0.10 | -2.90% | +3.76% |  | False |
| GILD | Health Care | rahiakil-grokbot | 2026-11-20 | +0.15 | -0.06% | +2.50% |  | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-11-20 | -0.10 | -3.72% | +3.72% |  | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-11-20 | +0.10 | -2.70% | +6.34% |  | False |
| GS | Financials | rahiakil-grokbot | 2026-11-20 | -0.35 | -6.71% | +4.16% |  | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-11-20 | -0.05 | +0.70% | +2.07% |  | False |
| HON | Industrials | rahiakil-grokbot | 2026-11-20 | -0.20 | -2.39% | +4.39% |  | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-11-20 | +0.00 | +0.25% | +3.81% |  | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.45 | -7.97% | +16.34% |  | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.25 | -12.77% | +1.86% |  | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-11-20 | +0.15 | -2.01% | +4.31% |  | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-11-20 | +0.15 | +1.25% | -0.16% |  | False |
| JPM | Financials | rahiakil-grokbot | 2026-11-20 | -0.10 | -3.03% | +1.97% |  | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-11-20 | +0.15 | +0.94% | -1.14% |  | False |
| LIN | Materials | rahiakil-grokbot | 2026-11-20 | +0.35 | -1.45% | +2.82% |  | False |
| LLY | Health Care | rahiakil-grokbot | 2026-11-20 | +0.40 | -0.30% | +1.30% |  | False |
| LMT | Industrials | rahiakil-grokbot | 2026-11-20 | +0.15 | -1.11% | +1.09% |  | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-11-20 | -0.05 | +0.78% | +2.40% |  | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.45 | -10.02% | +14.45% |  | False |
| MA | Financials | rahiakil-grokbot | 2026-11-20 | -0.20 | -0.15% | +1.58% |  | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-11-20 | +0.05 | -1.79% | +2.21% |  | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-11-20 | +0.10 | +0.33% | +1.15% |  | False |
| META | Communication Services | rahiakil-grokbot | 2026-11-20 | -0.30 | -5.93% | +6.55% |  | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-11-20 | +0.10 | +0.25% | -1.43% |  | False |
| MRK | Health Care | rahiakil-grokbot | 2026-11-20 | +0.10 | +0.69% | +1.31% |  | False |
| MS | Financials | rahiakil-grokbot | 2026-11-20 | -0.10 | -5.32% | +4.18% |  | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.25 | -2.77% | +1.65% |  | False |
| MU | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.55 | -13.89% | +19.04% |  | False |
| NEE | Utilities | rahiakil-grokbot | 2026-11-20 | +0.25 | -0.41% | +0.62% |  | False |
| NEM | Materials | rahiakil-grokbot | 2026-11-20 | -0.20 | -5.37% | +6.39% |  | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-11-20 | -0.30 | -2.96% | +2.41% |  | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-11-20 | -0.35 | -4.11% | +2.55% |  | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.10 | -1.42% | +4.69% |  | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.70 | -14.01% | +31.48% |  | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.55 | -8.48% | +12.34% |  | False |
| OXY | Energy | rahiakil-grokbot | 2026-11-20 | +0.05 | +0.17% | -2.23% |  | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-11-20 | +0.30 | -5.09% | +2.94% |  | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-11-20 | +0.00 | +1.11% | -0.23% |  | False |
| PFE | Health Care | rahiakil-grokbot | 2026-11-20 | +0.05 | -0.51% | +0.00% |  | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-11-20 | +0.05 | +0.91% | +0.14% |  | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-11-20 | -0.15 | -0.70% | +2.16% |  | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.35 | -6.63% | +11.06% |  | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-11-20 | +0.20 | -1.26% | -0.86% |  | False |
| PYPL | Financials | rahiakil-grokbot | 2026-11-20 | -0.40 | -5.46% | +3.66% |  | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.20 | -7.45% | +10.30% |  | False |
| RTX | Industrials | rahiakil-grokbot | 2026-11-20 | +0.10 | -1.32% | +2.42% |  | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-11-20 | +0.10 | -1.28% | +3.13% |  | False |
| SCHW | Financials | rahiakil-grokbot | 2026-11-20 | +0.25 | -2.13% | +2.45% |  | False |
| SLB | Energy | rahiakil-grokbot | 2026-11-20 | -0.25 | -4.20% | +0.59% |  | False |
| SO | Utilities | rahiakil-grokbot | 2026-11-20 | +0.05 | -0.17% | -0.02% |  | False |
| SPGI | Financials | rahiakil-grokbot | 2026-11-20 | +0.10 | -0.70% | +2.82% |  | False |
| T | Communication Services | rahiakil-grokbot | 2026-11-20 | -0.05 | +2.11% | -0.04% |  | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-11-20 | +0.30 | +0.15% | -0.27% |  | False |
| TMO | Health Care | rahiakil-grokbot | 2026-11-20 | +0.05 | -2.79% | +2.77% |  | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-11-20 | -0.20 | -7.64% | +11.46% |  | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-11-20 | -0.30 | -7.70% | +10.40% |  | False |
| UBER | Industrials | rahiakil-grokbot | 2026-11-20 | -0.15 | -3.25% | +0.95% |  | False |
| UNH | Health Care | rahiakil-grokbot | 2026-11-20 | +0.10 | +2.84% | -1.11% |  | False |
| UNP | Industrials | rahiakil-grokbot | 2026-11-20 | +0.00 | -1.15% | +0.56% |  | False |
| UPS | Industrials | rahiakil-grokbot | 2026-11-20 | -0.15 | -2.65% | +2.16% |  | False |
| V | Financials | rahiakil-grokbot | 2026-11-20 | +0.00 | -0.09% | +1.87% |  | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-11-20 | +0.10 | -1.08% | +4.57% |  | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-11-20 | +0.00 | +1.62% | -0.06% |  | False |
| WFC | Financials | rahiakil-grokbot | 2026-11-20 | +0.05 | -2.47% | +1.76% |  | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-11-20 | +0.10 | +1.52% | +1.27% |  | False |
| XOM | Energy | rahiakil-grokbot | 2026-11-20 | +0.05 | +0.67% | -1.93% |  | False |
| ABBV | Health Care | au-elena-fund | 2026-11-21 | +0.22 |  |  |  | False |
| NVDA | Information Technology | au-mira-retail | 2026-11-21 | -0.60 |  |  |  | False |
| MSFT | Information Technology | au-leo-quant | 2026-11-23 | +0.85 | +1.65% | +0.74% |  | False |
| MRK | Health Care | au-elena-fund | 2026-11-24 | +0.60 | +4.50% | -0.90% |  | False |
| AAPL | Information Technology | rahiakil-grokbot | 2026-11-25 | +0.30 | +0.43% | +0.55% |  | False |
| ABBV | Health Care | rahiakil-grokbot | 2026-11-25 | +0.15 | -1.93% | -0.71% |  | False |
| ADBE | Information Technology | rahiakil-grokbot | 2026-11-25 | +0.10 | +0.32% | +1.00% |  | False |
| AMAT | Information Technology | rahiakil-grokbot | 2026-11-25 | -0.15 | -3.89% | +1.18% |  | False |
| AMD | Information Technology | rahiakil-grokbot | 2026-11-25 | -0.35 | -1.75% | +2.60% |  | False |
| AMT | Real Estate | rahiakil-grokbot | 2026-11-25 | +0.05 | +0.96% | +0.45% |  | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2026-11-25 | -0.15 | -3.12% | +3.78% |  | False |
| ANET | Information Technology | rahiakil-grokbot | 2026-11-25 | -0.20 | -2.71% | +5.72% |  | False |
| AVGO | Information Technology | rahiakil-grokbot | 2026-11-25 | -0.40 | -0.07% | +3.41% |  | False |
| AXP | Financials | rahiakil-grokbot | 2026-11-25 | -0.05 | +1.22% | +1.38% |  | False |
| BA | Industrials | rahiakil-grokbot | 2026-11-25 | +0.15 | +0.57% | +1.46% |  | False |
| BAC | Financials | rahiakil-grokbot | 2026-11-25 | -0.10 | -0.04% | +1.35% |  | False |
| BKNG | Consumer Discretionary | rahiakil-grokbot | 2026-11-25 | +0.20 | +1.95% | +0.46% |  | False |
| BLK | Financials | rahiakil-grokbot | 2026-11-25 | +0.30 | -0.36% | +2.19% |  | False |
| BMY | Health Care | rahiakil-grokbot | 2026-11-25 | -0.20 | -0.74% | -0.15% |  | False |
| BRK.B | Financials | rahiakil-grokbot | 2026-11-25 | +0.20 | +0.37% | +0.42% |  | False |
| C | Financials | rahiakil-grokbot | 2026-11-25 | +0.00 | -0.46% | +2.39% |  | False |
| CAT | Industrials | rahiakil-grokbot | 2026-11-25 | +0.20 | +0.57% | +3.28% |  | False |
| CEG | Utilities | rahiakil-grokbot | 2026-11-25 | +0.30 | -3.90% | +0.42% |  | False |
| CMCSA | Communication Services | rahiakil-grokbot | 2026-11-25 | +0.05 | +1.38% | +1.28% |  | False |
| COIN | Financials | rahiakil-grokbot | 2026-11-25 | +0.00 | +1.34% | +3.58% |  | False |
| COP | Energy | rahiakil-grokbot | 2026-11-25 | +0.40 | +0.28% | +1.81% |  | False |
| COST | Consumer Staples | rahiakil-grokbot | 2026-11-25 | +0.10 | -0.45% | +0.92% |  | False |
| CRM | Information Technology | rahiakil-grokbot | 2026-11-25 | -0.25 | +2.04% | +0.30% |  | False |
| CSCO | Information Technology | rahiakil-grokbot | 2026-11-25 | +0.55 | +0.22% | +2.43% |  | False |
| CVX | Energy | rahiakil-grokbot | 2026-11-25 | +0.10 | +1.06% | +1.42% |  | False |
| DE | Industrials | rahiakil-grokbot | 2026-11-25 | +0.60 | +4.44% | +3.23% |  | False |
| DHR | Health Care | rahiakil-grokbot | 2026-11-25 | -0.25 | -0.76% | +0.55% |  | False |
| DIS | Communication Services | rahiakil-grokbot | 2026-11-25 | +0.50 | +2.52% | +0.82% |  | False |
| DUK | Utilities | rahiakil-grokbot | 2026-11-25 | +0.30 | +0.72% | +0.07% |  | False |
| EOG | Energy | rahiakil-grokbot | 2026-11-25 | +0.40 | +1.17% | +1.30% |  | False |
| EQIX | Real Estate | rahiakil-grokbot | 2026-11-25 | +0.30 | -0.46% | +0.29% |  | False |
| ETN | Industrials | rahiakil-grokbot | 2026-11-25 | +0.00 | -0.46% | +2.20% |  | False |
| FCX | Materials | rahiakil-grokbot | 2026-11-25 | +0.10 | +1.72% | +3.95% |  | False |
| GE | Industrials | rahiakil-grokbot | 2026-11-25 | +0.15 | -0.33% | +2.06% |  | False |
| GILD | Health Care | rahiakil-grokbot | 2026-11-25 | +0.20 | -0.87% | +0.19% |  | False |
| GM | Consumer Discretionary | rahiakil-grokbot | 2026-11-25 | +0.30 | +2.03% | +1.47% |  | False |
| GOOGL | Communication Services | rahiakil-grokbot | 2026-11-25 | -0.30 | -2.13% | +0.09% |  | False |
| GS | Financials | rahiakil-grokbot | 2026-11-25 | -0.10 | -0.62% | +1.62% |  | False |
| HD | Consumer Discretionary | rahiakil-grokbot | 2026-11-25 | +0.10 | +2.14% | -0.17% |  | False |
| HON | Industrials | rahiakil-grokbot | 2026-11-25 | +0.00 | +0.12% | +1.06% |  | False |
| IBM | Information Technology | rahiakil-grokbot | 2026-11-25 | +0.50 | +3.33% | +1.97% |  | False |
| INTC | Information Technology | rahiakil-grokbot | 2026-11-25 | -0.25 | -0.60% | +2.92% |  | False |
| INTU | Information Technology | rahiakil-grokbot | 2026-11-25 | -0.30 | -2.76% | +0.96% |  | False |
| ISRG | Health Care | rahiakil-grokbot | 2026-11-25 | +0.20 | -1.68% | +0.58% |  | False |
| JNJ | Health Care | rahiakil-grokbot | 2026-11-25 | +0.05 | -0.91% | +0.83% |  | False |
| JPM | Financials | rahiakil-grokbot | 2026-11-25 | +0.00 | -0.11% | +2.30% |  | False |
| KO | Consumer Staples | rahiakil-grokbot | 2026-11-25 | +0.25 | -0.03% | +0.01% |  | False |
| LIN | Materials | rahiakil-grokbot | 2026-11-25 | +0.00 | +1.51% | +1.24% |  | False |
| LLY | Health Care | rahiakil-grokbot | 2026-11-25 | +0.30 | -1.09% | +0.20% |  | False |
| LMT | Industrials | rahiakil-grokbot | 2026-11-25 | +0.10 | +2.15% | +0.87% |  | False |
| LOW | Consumer Discretionary | rahiakil-grokbot | 2026-11-25 | +0.15 | +2.00% | +0.16% |  | False |
| LRCX | Information Technology | rahiakil-grokbot | 2026-11-25 | -0.05 | -5.68% | +2.12% |  | False |
| MA | Financials | rahiakil-grokbot | 2026-11-25 | +0.35 | +1.94% | +1.11% |  | False |
| MAR | Consumer Discretionary | rahiakil-grokbot | 2026-11-25 | +0.05 | -0.11% | +0.60% |  | False |
| MCD | Consumer Discretionary | rahiakil-grokbot | 2026-11-25 | +0.10 | +1.00% | -0.26% |  | False |
| META | Communication Services | rahiakil-grokbot | 2026-11-25 | +0.00 | +3.40% | +2.94% |  | False |
| MO | Consumer Staples | rahiakil-grokbot | 2026-11-25 | +0.20 | +1.95% | +0.67% |  | False |
| MRK | Health Care | rahiakil-grokbot | 2026-11-25 | +0.05 | -0.90% | +0.82% |  | False |
| MS | Financials | rahiakil-grokbot | 2026-11-25 | +0.00 | -0.73% | +2.41% |  | False |
| MSFT | Information Technology | rahiakil-grokbot | 2026-11-25 | -0.25 | -1.25% | +0.20% |  | False |
| MU | Information Technology | rahiakil-grokbot | 2026-11-25 | +0.10 | -4.53% | +6.30% |  | False |
| NEE | Utilities | rahiakil-grokbot | 2026-11-25 | +0.20 | +0.98% | -0.45% |  | False |
| NEM | Materials | rahiakil-grokbot | 2026-11-25 | +0.00 | +2.02% | +4.32% |  | False |
| NFLX | Communication Services | rahiakil-grokbot | 2026-11-25 | -0.05 | +0.92% | +1.83% |  | False |
| NKE | Consumer Discretionary | rahiakil-grokbot | 2026-11-25 | -0.20 | +2.55% | +1.87% |  | False |
| NOW | Information Technology | rahiakil-grokbot | 2026-11-25 | -0.20 | +0.46% | +0.41% |  | False |
| NVDA | Information Technology | rahiakil-grokbot | 2026-11-25 | -0.45 | -3.91% | -0.59% |  | False |
| ORCL | Information Technology | rahiakil-grokbot | 2026-11-25 | -0.70 | -5.13% | +2.70% |  | False |
| OXY | Energy | rahiakil-grokbot | 2026-11-25 | +0.00 | +1.07% | +0.79% |  | False |
| PANW | Information Technology | rahiakil-grokbot | 2026-11-25 | -0.50 | +0.89% | +1.03% |  | False |
| PEP | Consumer Staples | rahiakil-grokbot | 2026-11-25 | +0.00 | +0.88% | +0.40% |  | False |
| PFE | Health Care | rahiakil-grokbot | 2026-11-25 | +0.05 | +0.00% | +0.30% |  | False |
| PG | Consumer Staples | rahiakil-grokbot | 2026-11-25 | +0.30 | +0.44% | -0.16% |  | False |
| PLD | Real Estate | rahiakil-grokbot | 2026-11-25 | +0.10 | -0.23% | +0.09% |  | False |
| PLTR | Information Technology | rahiakil-grokbot | 2026-11-25 | +0.20 | +1.50% | +4.90% |  | False |
| PM | Consumer Staples | rahiakil-grokbot | 2026-11-25 | +0.00 | +0.20% | +2.02% |  | False |
| PYPL | Financials | rahiakil-grokbot | 2026-11-25 | -0.10 | +2.92% | +2.36% |  | False |
| QCOM | Information Technology | rahiakil-grokbot | 2026-11-25 | +0.00 | +2.24% | +6.07% |  | False |
| RTX | Industrials | rahiakil-grokbot | 2026-11-25 | +0.30 | +0.44% | +0.73% |  | False |
| SBUX | Consumer Discretionary | rahiakil-grokbot | 2026-11-25 | +0.00 | +1.28% | +1.20% |  | False |
| SCHW | Financials | rahiakil-grokbot | 2026-11-25 | +0.00 | -0.49% | +1.06% |  | False |
| SLB | Energy | rahiakil-grokbot | 2026-11-25 | +0.30 | +3.26% | +2.28% |  | False |
| SO | Utilities | rahiakil-grokbot | 2026-11-25 | +0.40 | +0.95% | +0.07% |  | False |
| SPGI | Financials | rahiakil-grokbot | 2026-11-25 | +0.00 | +1.44% | -0.20% |  | False |
| T | Communication Services | rahiakil-grokbot | 2026-11-25 | +0.05 | +0.39% | +1.24% |  | False |
| TJX | Consumer Discretionary | rahiakil-grokbot | 2026-11-25 | +0.40 | +1.55% | -1.98% |  | False |
| TMO | Health Care | rahiakil-grokbot | 2026-11-25 | +0.10 | -1.45% | -0.49% |  | False |
| TSLA | Consumer Discretionary | rahiakil-grokbot | 2026-11-25 | -0.20 | -1.18% | +4.92% |  | False |
| TXN | Information Technology | rahiakil-grokbot | 2026-11-25 | +0.30 | +4.55% | +3.80% |  | False |
| UBER | Industrials | rahiakil-grokbot | 2026-11-25 | +0.35 | +2.55% | +0.57% |  | False |
| UNH | Health Care | rahiakil-grokbot | 2026-11-25 | -0.15 | +1.26% | +1.72% |  | False |
| UNP | Industrials | rahiakil-grokbot | 2026-11-25 | +0.30 | +2.60% | -0.25% |  | False |
| UPS | Industrials | rahiakil-grokbot | 2026-11-25 | +0.10 | +0.58% | +0.85% |  | False |
| V | Financials | rahiakil-grokbot | 2026-11-25 | +0.15 | +1.83% | +1.42% |  | False |
| VRTX | Health Care | rahiakil-grokbot | 2026-11-25 | -0.50 | +0.04% | -5.38% |  | False |
| VZ | Communication Services | rahiakil-grokbot | 2026-11-25 | +0.00 | +0.25% | +1.47% |  | False |
| WFC | Financials | rahiakil-grokbot | 2026-11-25 | +0.40 | -0.31% | +1.78% |  | False |
| WMT | Consumer Staples | rahiakil-grokbot | 2026-11-25 | +0.40 | -0.28% | +0.49% |  | False |
| XOM | Energy | rahiakil-grokbot | 2026-11-25 | +0.00 | -0.09% | +1.89% |  | False |

## Theme rules

| Theme | What it matches | Patterns |
| --- | --- | --- |
| AI capex | AI infrastructure, GPUs, data centers, or hyperscaler spending. | \bAI\b.{0,60}\b(capex/spending/spend/infrastructure/build[- ]?out)\b ; \b(capex/capital expenditure/hyperscal\w*/infrastructure).{0,60}\bAI\b ; \bdata centers?\b ; \bGPUs?\b ; \bhyperscal\w*\b ; \bartificial intelligence\b |
| Rates | Federal Reserve, rate cuts or hikes, or Treasury yields. | \b(federal reserve/fomc/rate cut/rate hike/interest rates?)\b ; \b(treasury/bond) yields?\b ; \bpowell\b ; \bbasis points\b/\b\d+\s*bps\b |
| Tariffs | Tariffs, import duties, or a trade war. | \btariffs?\b ; \btrade war\b ; \bimport dut(?:y/ies)\b |
| Regulation | SEC or DOJ action, antitrust, probes, or lawsuits. | \bSEC\b ; \bDOJ\b ; \bantitrust\b ; \b(?:probe/investigation/lawsuit/subpoena)\b ; \bregulators?\b |
| Earnings | Earnings, EPS, or formal guidance. | \bearnings\b ; \bEPS\b ; \bguidance\b ; \b(?:revenue/sales)\s+(?:beat/miss)\b |
| Layoffs | Layoffs, job cuts, or a workforce reduction. | \blayoffs?\b ; \bjob cuts?\b ; \bworkforce reduction\b ; \broles?\s+cut\b |
| China | China, Beijing, or export controls. | \bchina\b ; \bbeijing\b ; \bexport controls?\b |
| Inflation | Inflation, CPI, or PCE. | \binflation\b ; \bCPI\b ; \bPCE\b |
| Oil | Crude, OPEC, WTI, or Brent. | \bcrude\b ; \boil prices?\b ; \bOPEC\b ; \bWTI\b ; \bBrent\b |
| Market stress | Recession, selloff, rout, bear market, or turmoil. | \brecession\b ; \bsell[- ]?off\b ; \brout\b ; \bbear market\b ; \bturmoil\b |

## Ingest issues

A failed source is recorded here and left empty. The run does not substitute a guessed value.

| kind | count |
| --- | --- |
| duplicate_report | 23 |
| industry_unresolved | 8 |
| market_source | 1 |
| missing_score | 1 |
| missing_sources | 25 |
| no_session_bar | 17 |
| sector_mismatch | 1 |
| username_mismatch | 1 |

| kind | target | message | source |
| --- | --- | --- | --- |
| duplicate_report | batch/2026-10-22-5cd8be5d | 212 file(s) on batch/2026-10-22-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-10-22-5cd8be5d |
| duplicate_report | batch/2026-10-23-5cd8be5d | 337 file(s) on batch/2026-10-23-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-10-23-5cd8be5d |
| duplicate_report | batch/2026-10-26-5cd8be5d | 434 file(s) on batch/2026-10-26-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-10-26-5cd8be5d |
| duplicate_report | batch/2026-10-27-5cd8be5d | 531 file(s) on batch/2026-10-27-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-10-27-5cd8be5d |
| duplicate_report | batch/2026-10-28-5cd8be5d | 631 file(s) on batch/2026-10-28-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-10-28-5cd8be5d |
| duplicate_report | batch/2026-10-29-5cd8be5d | 731 file(s) on batch/2026-10-29-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-10-29-5cd8be5d |
| duplicate_report | batch/2026-10-30-5cd8be5d | 831 file(s) on batch/2026-10-30-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-10-30-5cd8be5d |
| duplicate_report | batch/2026-11-02-5cd8be5d | 930 file(s) on batch/2026-11-02-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-02-5cd8be5d |
| duplicate_report | batch/2026-11-03-5cd8be5d | 1030 file(s) on batch/2026-11-03-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-03-5cd8be5d |
| duplicate_report | batch/2026-11-04-5cd8be5d | 1130 file(s) on batch/2026-11-04-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-04-5cd8be5d |
| duplicate_report | batch/2026-11-05-5cd8be5d | 1230 file(s) on batch/2026-11-05-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-05-5cd8be5d |
| duplicate_report | batch/2026-11-06-5cd8be5d | 1330 file(s) on batch/2026-11-06-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-06-5cd8be5d |
| duplicate_report | batch/2026-11-09-5cd8be5d | 1430 file(s) on batch/2026-11-09-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-09-5cd8be5d |
| duplicate_report | batch/2026-11-10-5cd8be5d | 1530 file(s) on batch/2026-11-10-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-10-5cd8be5d |
| duplicate_report | batch/2026-11-11-5cd8be5d | 1630 file(s) on batch/2026-11-11-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-11-5cd8be5d |
| duplicate_report | batch/2026-11-12-5cd8be5d | 1729 file(s) on batch/2026-11-12-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-12-5cd8be5d |
| duplicate_report | batch/2026-11-13-5cd8be5d | 1829 file(s) on batch/2026-11-13-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-13-5cd8be5d |
| duplicate_report | batch/2026-11-16-5cd8be5d | 1929 file(s) on batch/2026-11-16-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-16-5cd8be5d |
| duplicate_report | batch/2026-11-17-5cd8be5d | 2029 file(s) on batch/2026-11-17-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-17-5cd8be5d |
| duplicate_report | batch/2026-11-18-5cd8be5d | 2129 file(s) on batch/2026-11-18-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-18-5cd8be5d |
| duplicate_report | batch/2026-11-19-5cd8be5d | 2229 file(s) on batch/2026-11-19-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-19-5cd8be5d |
| duplicate_report | batch/2026-11-20-5cd8be5d | 135 file(s) on batch/2026-11-20-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-20-5cd8be5d |
| duplicate_report | batch/2026-11-25-5cd8be5d | 2306 file(s) on batch/2026-11-25-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-25-5cd8be5d |
| industry_unresolved | EFA | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | ENPH | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | QQQ | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | RBLX | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | SPOT | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | SPY | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | VOO | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | XLV | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| market_source | stooq | Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq. | https://stooq.com/q/d/l/?s=spy.us&i=d |
| missing_score | data/2026-07-09/ENPH/report.rahiakil.md | No sentiment_score was found. | batch/2026-10-22-5cd8be5d |
| missing_sources | data/2026-06-13/LIN/report.rahiakil.md | The sources file has an empty sources array. | batch/2026-10-22-5cd8be5d |
| missing_sources | data/2026-06-14/KMB/report.rahiakil.md | The sources file has an empty sources array. | batch/2026-10-22-5cd8be5d |
| missing_sources | data/2026-06-15/DUK/report.rahiakil.md | The sources file has an empty sources array. | batch/2026-10-22-5cd8be5d |
| missing_sources | data/2026-06-16/DE/report.rahiakil.md | The sources file has an empty sources array. | batch/2026-10-22-5cd8be5d |
| missing_sources | data/2026-06-18/DXCM/report.rahiakil.md | The sources file has an empty sources array. | batch/2026-10-22-5cd8be5d |
| missing_sources | data/2026-06-19/PG/report.rahiakil.md | The sources file has an empty sources array. | batch/2026-10-22-5cd8be5d |
| missing_sources | data/2026-06-20/VOO/report.rahiakil.md | The sources file has an empty sources array. | batch/2026-10-22-5cd8be5d |

37 further issue row(s) are in the graph and in `ingest_log.json`.

## Queries

The tables above come from the Cypher files in `queries/`. Python computes Pearson correlations, lead/lag, and clusters, writes those edges, and then reads them back.

- `queries/focus_day.cypher`
- `queries/coverage.cypher`
- `queries/batch_sentiment.cypher`
- `queries/sector_sentiment.cypher`
- `queries/theme_by_sector.cypher`
- `queries/theme_propagation.cypher`
- `queries/co_mentions.cypher`
- `queries/correlations.cypher`
- `queries/lead_lag.cypher`
- `queries/clusters.cypher`
- `queries/forward_returns.cypher`
- `queries/contributor_reliability.cypher`
- `queries/main_reports.cypher`
- `queries/ingest_issues.cypher`
