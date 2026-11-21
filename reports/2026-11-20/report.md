# Agents Unite graph report

Generated 2026-11-21 19:37 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | aea771cd9a58 |
| batch/2026-11-20-5cd8be5d | open_pr | yes | https://github.com/rahiakil/agents-unite/pull/36 | aac7852156b6 |

Price window requested: 2025-11-17 to 2026-11-22. Yahoo chart bars loaded for 116 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **2026-11-20**.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 135 |
| Batch cohort (open batch/ ref) | 100 |
| Main cohort | 35 |
| Provisional (not on main) | 100 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 128 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 220 | 134 |

## Batch sentiment

Rows are usable scores from the focus session. Provisional means the file is on an open batch ref and is not on main.

| Comparison | Pearson r | N |
| --- | --- | --- |
| Score vs same-session return (diagnostic) | +0.70 | 100 |
| Score vs next-session return |  | 0 |
| Score vs 5-session return |  | 0 |

Next-session and 5-session returns are missing when those later closes are not in the price history yet. A single post-close batch cannot be scored for forecast skill until the following sessions print.

![Sentiment distribution](charts/sentiment_hist.png)

![Score against the same-session return](charts/session_diagnostic.png)

### By sector

| sector | tickers | avg_score | avg_session_return | avg_fwd_1d |
| --- | --- | --- | --- | --- |
| Information Technology | 21 | -0.23 | -7.39% |  |
| Industrials | 11 | -0.10 | -2.82% |  |
| Financials | 15 | -0.08 | -3.06% |  |
| Communication Services | 7 | -0.06 | -1.37% |  |
| Real Estate | 3 | -0.03 | -1.30% |  |
| Consumer Discretionary | 11 | -0.03 | -2.03% |  |
| Materials | 3 | -0.00 | -4.40% |  |
| Energy | 6 | +0.02 | -0.37% |  |
| Consumer Staples | 7 | +0.13 | +0.60% |  |
| Utilities | 4 | +0.14 | -1.42% |  |
| Health Care | 12 | +0.14 | -0.28% |  |

![Average score by sector](charts/sector_sentiment.png)

### Lowest and highest scores

| ticker | name | sector | contributor | score | lexicon_score | provisional | source_kind | source_ref | session_return | fwd_1d | fwd_5d | cohort |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NVDA | Nvidia | Information Technology | rahiakil-grokbot | -0.70 | -0.27 | True | open_pr | batch/2026-11-20-5cd8be5d | -14.01% |  |  | batch |
| MU | Micron Technology | Information Technology | rahiakil-grokbot | -0.55 | -0.06 | True | open_pr | batch/2026-11-20-5cd8be5d | -13.89% |  |  | batch |
| ORCL | Oracle Corporation | Information Technology | rahiakil-grokbot | -0.55 | +0.02 | True | open_pr | batch/2026-11-20-5cd8be5d | -8.48% |  |  | batch |
| COIN | Coinbase | Financials | rahiakil-grokbot | -0.45 | -0.15 | True | open_pr | batch/2026-11-20-5cd8be5d | -6.34% |  |  | batch |
| INTC | Intel | Information Technology | rahiakil-grokbot | -0.45 | -0.04 | True | open_pr | batch/2026-11-20-5cd8be5d | -7.97% |  |  | batch |
| LRCX | Lam Research | Information Technology | rahiakil-grokbot | -0.45 | -0.13 | True | open_pr | batch/2026-11-20-5cd8be5d | -10.02% |  |  | batch |
| PYPL | PayPal | Financials | rahiakil-grokbot | -0.40 | -0.10 | True | open_pr | batch/2026-11-20-5cd8be5d | -5.46% |  |  | batch |
| ETN | Eaton Corporation | Industrials | rahiakil-grokbot | -0.35 | -0.03 | True | open_pr | batch/2026-11-20-5cd8be5d | -5.82% |  |  | batch |
| NEE | NextEra Energy | Utilities | rahiakil-grokbot | +0.25 | +0.23 | True | open_pr | batch/2026-11-20-5cd8be5d | -0.41% |  |  | batch |
| SCHW | Charles Schwab Corporation | Financials | rahiakil-grokbot | +0.25 | +0.18 | True | open_pr | batch/2026-11-20-5cd8be5d | -2.13% |  |  | batch |
| COST | Costco | Consumer Staples | rahiakil-grokbot | +0.30 | +0.18 | True | open_pr | batch/2026-11-20-5cd8be5d | +0.76% |  |  | batch |
| DUK | Duke Energy | Utilities | rahiakil-grokbot | +0.30 | +0.40 | True | open_pr | batch/2026-11-20-5cd8be5d | +0.71% |  |  | batch |
| PANW | Palo Alto Networks | Information Technology | rahiakil-grokbot | +0.30 | +0.13 | True | open_pr | batch/2026-11-20-5cd8be5d | -5.09% |  |  | batch |
| TJX | TJX Companies | Consumer Discretionary | rahiakil-grokbot | +0.30 | +0.20 | True | open_pr | batch/2026-11-20-5cd8be5d | +0.15% |  |  | batch |
| LIN | Linde plc | Materials | rahiakil-grokbot | +0.35 | +0.29 | True | open_pr | batch/2026-11-20-5cd8be5d | -1.45% |  |  | batch |
| LLY | Lilly (Eli) | Health Care | rahiakil-grokbot | +0.40 | -0.02 | True | open_pr | batch/2026-11-20-5cd8be5d | -0.30% |  |  | batch |

### Agent score versus lexicon score

The ledger stores an agent review (`sentiment_score`) and a deterministic lexicon check. The widest gaps on this session:

| ticker | score | lexicon_score | gap |
| --- | --- | --- | --- |
| ORCL | -0.55 | +0.02 | -0.57 |
| MU | -0.55 | -0.06 | -0.49 |
| TSLA | -0.20 | +0.24 | -0.44 |
| CEG | -0.05 | +0.38 | -0.43 |
| NVDA | -0.70 | -0.27 | -0.43 |
| AVGO | -0.25 | +0.17 | -0.42 |
| LLY | +0.40 | -0.02 | +0.42 |
| UPS | -0.15 | +0.26 | -0.41 |

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

| sector | theme | theme_id | tickers | headline_hits |
| --- | --- | --- | --- | --- |
| Information Technology | Market stress | market_stress | 6 | 9 |
| Information Technology | Earnings | earnings | 8 | 8 |
| Consumer Discretionary | Earnings | earnings | 4 | 7 |
| Information Technology | AI capex | ai_capex | 5 | 7 |
| Consumer Staples | Earnings | earnings | 4 | 6 |
| Communication Services | Earnings | earnings | 5 | 5 |
| Energy | Earnings | earnings | 2 | 5 |
| Financials | Regulation | regulation | 3 | 5 |
| Utilities | Regulation | regulation | 2 | 5 |
| Financials | Market stress | market_stress | 3 | 5 |
| Real Estate | Earnings | earnings | 2 | 4 |
| Energy | Oil | oil | 3 | 4 |
| Industrials | Earnings | earnings | 1 | 4 |
| Health Care | China | china | 3 | 3 |
| Utilities | Earnings | earnings | 3 | 3 |
| Health Care | Earnings | earnings | 2 | 3 |
| Information Technology | Layoffs | layoffs | 1 | 2 |
| Real Estate | AI capex | ai_capex | 1 | 2 |
| Communication Services | AI capex | ai_capex | 2 | 2 |
| Information Technology | China | china | 1 | 1 |
| Utilities | AI capex | ai_capex | 1 | 1 |
| Communication Services | Regulation | regulation | 1 | 1 |
| Consumer Discretionary | Market stress | market_stress | 1 | 1 |
| Materials | Market stress | market_stress | 1 | 1 |
| Financials | China | china | 1 | 1 |
| Industrials | Layoffs | layoffs | 1 | 1 |
| Financials | Earnings | earnings | 1 | 1 |
| Consumer Staples | Tariffs | tariffs | 1 | 1 |
| Consumer Discretionary | Tariffs | tariffs | 1 | 1 |
| Health Care | Market stress | market_stress | 1 | 1 |
| Health Care | Regulation | regulation | 1 | 1 |

![Theme hits by sector](charts/theme_by_sector.png)

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Information Technology | Financials | Regulation | 2026-06-07 | 2026-11-20 | 1 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

391 co-mention edge(s) on the focus session. The first 25:

| left | right | evidence | directed | detail |
| --- | --- | --- | --- | --- |
| ABBV | GILD | shared_url | False | https://247wallst.com/investing/2026/11/21/500000-in-abbvie-and-gilead-could-... |
| ABBV | JNJ | shared_url | False | https://x.com/basadomente/status/2123898057679114562 |
| ABBV | MRK | shared_url | False | https://finance.yahoo.com/healthcare/articles/oncology-clinical-trials-global... |
| ABBV | PFE | shared_url | False | https://x.com/basadomente/status/2123898057679114562 |
| AMD | INTC | shared_url | False | https://www.fool.com/investing/2026/11/21/nvidia-just-issued-a-major-warning-... |
| AMZN | GOOGL | shared_url | False | https://www.tikr.com/blog/hank-paulson-has-never-seen-so-much-money-chasing-o... |
| AMZN | MSFT | shared_url | False | https://www.tikr.com/blog/buy-microsoft-and-amazon-at-more-than-70x-2028-free... |
| BAC | LLY | shared_url | False | https://www.tikr.com/blog/eli-lilly-is-near-its-high-bank-of-america-sees-ano... |
| BLK | SPGI | shared_url | False | https://finance.yahoo.com/markets/stocks/articles/p-global-spgi-could-16-0713... |
| BRK.B | GOOGL | shared_url | False | https://news.google.com/rss/articles/CBMib0FVX3lxTE4zOXdiVDZnYTRyelF2akJ2Yjk0... |
| C | EOG | shared_url | False | https://news.google.com/rss/articles/CBMiwAFBVV95cUxQZk9ET0FzMndNNGZ3dDBycWlt... |
| COIN | MCD | shared_url | False | https://news.google.com/rss/articles/CBMijgFBVV95cUxPYXczYkdjZ1B4Vjd5VkRUSUJN... |
| COP | MS | shared_url | False | https://news.google.com/rss/articles/CBMivAFBVV95cUxQQmR5SWE3Mzc4bXpoWHYxejBr... |
| COST | NKE | shared_url | False | https://x.com/iWatchUSleeeep/status/2123299610726732029 |
| COST | SBUX | shared_url | False | https://x.com/O2SuaiJBKFlEux3/status/2123933461098774712 |
| CRM | NOW | shared_url | False | https://www.fool.com/coverage/better-buy/2026/11/20/salesforce-vs-servicenow-... |
| CVX | OXY | shared_url | False | https://x.com/Ultradeep3/status/2123921095279747081 |
| CVX | XOM | shared_url | False | https://www.tikr.com/blog/how-many-shares-of-chevron-shell-or-exxon-pay-1000-... |
| DHR | MSFT | shared_url | False | https://news.google.com/rss/articles/CBMivgFBVV95cUxOQXlFQXNiUWJwOWw1X1Q0c25F... |
| FCX | NEM | shared_url | False | https://news.google.com/rss/articles/CBMiwwJBVV95cUxNTGljMVd4M3lZV2VRZGpzbFBy... |
| GILD | MRK | shared_url | False | https://finance.yahoo.com/healthcare/articles/hiv-clinical-trials-global-stra... |
| GOOGL | MSFT | shared_url | False | https://www.tikr.com/blog/hank-paulson-has-never-seen-so-much-money-chasing-o... |
| JNJ | PFE | shared_url | False | https://x.com/basadomente/status/2123898057679114562 |
| JPM | NKE | shared_url | False | https://x.com/nrqkw71983689/status/2123863163602882689 |
| JPM | WFC | shared_url | False | https://news.google.com/rss/articles/CBMiugFBVV95cUxNLXBwNGhtZTBkcFVIUmx0VlZP... |

## Return correlation and lead/lag

Window `60d_ending_2026-11-20` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.21. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.

SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.

### Highest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| SPY | VOO | +1.00 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| HD | LOW | +0.96 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| MA | V | +0.96 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| AMAT | LRCX | +0.96 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| QQQ | SPY | +0.95 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| QQQ | VOO | +0.95 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| CVX | XOM | +0.94 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| COP | EOG | +0.93 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| GS | MS | +0.93 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| COP | OXY | +0.91 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| COP | CVX | +0.91 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| EOG | OXY | +0.91 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| COP | XOM | +0.90 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| AMD | QQQ | +0.90 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| GS | SPY | +0.88 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| INTC | WMT | -0.46 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| INTC | MO | -0.46 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| ETN | SPOT | -0.46 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| AMZN | XOM | -0.47 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| ETN | PEP | -0.48 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| COST | INTC | -0.48 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| AMZN | CVX | -0.48 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| DUK | MU | -0.49 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| CMCSA | INTC | -0.49 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |
| COST | ETN | -0.50 | 60 | 60d_ending_2026-11-20 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 26 | AMAT, AMD, ANET, AVGO, BLK, CAT, CSCO, EFA, EQIX, ETN, FCX, GS, INTC, LRCX, MS, MU, NVDA, ON, ORCL, PLTR, QCOM, QQQ, SPY, TSLA, TXN, VOO |
| C02 | 18 | COST, DUK, HD, KMB, KO, LOW, MCD, NEE, NKE, PEP, PG, SBUX, SO, SPG, TGT, UNP, UPS, WMT |
| C03 | 13 | ADBE, ADSK, BKNG, BRK.B, CMCSA, DIS, INTU, MA, NFLX, SPGI, SPOT, UBER, V |
| C04 | 10 | ABBV, BMY, GILD, JNJ, LLY, MRK, PFE, UNH, VRTX, XLV |
| C05 | 7 | AXP, BAC, C, JPM, PNC, SCHW, WFC |
| C06 | 5 | COP, CVX, EOG, OXY, XOM |
| C07 | 3 | AMZN, GOOGL, MSFT |
| C08 | 2 | LMT, RTX |
| C09 | 2 | T, VZ |
| C10 | 2 | DXCM, ISRG |
| C11 | 2 | MO, PM |
| C12 | 2 | COIN, RBLX |
| C13 | 2 | GE, HON |
| C14 | 2 | DHR, TMO |
| C15 | 2 | NEM, PYPL |
| C16 | 2 | CRM, NOW |
| C17 | 1 | SLB |
| C18 | 1 | BA |
| C19 | 1 | IBM |
| C20 | 1 | MAR |
| C21 | 1 | TTWO |
| C22 | 1 | DE |
| C23 | 1 | TJX |
| C24 | 1 | LIN |
| C25 | 1 | AMT |
| C26 | 1 | ENPH |
| C27 | 1 | PLD |
| C28 | 1 | CEG |
| C29 | 1 | META |
| C30 | 1 | GM |
| C31 | 1 | AAPL |
| C32 | 1 | PANW |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| SO | RTX | 2 | +0.52 | 58 | 60d_ending_2026-11-20 |
| GOOGL | VOO | 5 | +0.50 | 55 | 60d_ending_2026-11-20 |
| GOOGL | SPY | 5 | +0.50 | 55 | 60d_ending_2026-11-20 |
| VZ | JNJ | 2 | +0.50 | 58 | 60d_ending_2026-11-20 |
| MRK | DXCM | 5 | -0.49 | 55 | 60d_ending_2026-11-20 |
| LMT | GOOGL | 5 | -0.48 | 55 | 60d_ending_2026-11-20 |
| AVGO | HON | 2 | -0.48 | 58 | 60d_ending_2026-11-20 |
| PEP | TJX | 1 | -0.47 | 59 | 60d_ending_2026-11-20 |
| LLY | DXCM | 5 | -0.47 | 55 | 60d_ending_2026-11-20 |
| BA | NOW | 2 | +0.47 | 58 | 60d_ending_2026-11-20 |
| PYPL | AAPL | 5 | +0.47 | 55 | 60d_ending_2026-11-20 |
| MA | INTC | 1 | -0.47 | 59 | 60d_ending_2026-11-20 |
| MAR | UBER | 5 | +0.46 | 55 | 60d_ending_2026-11-20 |
| HD | VOO | 1 | -0.46 | 59 | 60d_ending_2026-11-20 |
| EOG | CSCO | 5 | -0.46 | 55 | 60d_ending_2026-11-20 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

13 score(s) have a forward return.

| ticker | contributor | day | cohort | provisional | score | fwd_1d | fwd_1d_date | fwd_5d | fwd_5d_date |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DUK | rahiakil | 2026-06-15 | main | False | +0.00 | +0.62% | 2026-06-16 | -0.18% | 2026-06-23 |
| DE | rahiakil | 2026-06-16 | main | False | +0.00 | +0.54% | 2026-06-17 | +2.64% | 2026-06-24 |
| DXCM | rahiakil | 2026-06-18 | main | False | +0.00 | -4.69% | 2026-06-22 | -3.22% | 2026-06-26 |
| C | rahiakil | 2026-06-22 | main | False | +0.00 | -0.48% | 2026-06-23 | -2.18% | 2026-06-29 |
| PNC | rahiakil | 2026-06-23 | main | False | +0.00 | +0.52% | 2026-06-24 | +3.16% | 2026-06-30 |
| SPG | rahiakil | 2026-06-25 | main | False | +0.00 | +0.62% | 2026-06-26 | +0.25% | 2026-07-02 |
| LIN | rahiakil | 2026-06-26 | main | False | +0.00 | -1.65% | 2026-06-29 | +4.02% | 2026-07-06 |
| QQQ | rahiakil | 2026-06-29 | main | False | +0.00 | +1.70% | 2026-06-30 | -2.02% | 2026-07-07 |
| ON | rahiakil | 2026-06-30 | main | False | +0.00 | +0.10% | 2026-07-01 | -0.79% | 2026-07-08 |
| ADSK | rahiakil | 2026-07-02 | main | False | +0.00 | +0.03% | 2026-07-06 | +0.47% | 2026-07-10 |
| RBLX | rahiakil | 2026-07-06 | main | False | +0.00 | -0.56% | 2026-07-07 | -3.51% | 2026-07-13 |
| PLD | rahiakil | 2026-07-07 | main | False | +0.00 | -1.82% | 2026-07-08 | -0.78% | 2026-07-14 |
| TTWO | rahiakil | 2026-07-10 | main | False | +0.00 | +0.37% | 2026-07-13 | -2.68% | 2026-07-17 |

![Score against the next session](charts/forward_1d.png)

No call has both an absolute score of at least 0.20 and a next-session return. The batch has scores, and the next close after 2026-11-20 is not in the price history yet. Earlier main-branch scores are either below 0.20 or dated on a day with no trading bar.

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

| ticker | sector | contributor | day | score | session_return | fwd_1d | fwd_5d | provisional |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CSCO | Information Technology | rahiakil | 2026-06-07 | +0.72 |  |  |  | False |
| LIN | Materials | rahiakil | 2026-06-13 | +0.00 |  |  |  | False |
| KMB | Consumer Staples | rahiakil | 2026-06-14 | +0.00 |  |  |  | False |
| DUK | Utilities | rahiakil | 2026-06-15 | +0.00 | +0.25% | +0.62% | -0.18% | False |
| DE | Industrials | rahiakil | 2026-06-16 | +0.00 | +1.71% | +0.54% | +2.64% | False |
| DXCM | Health Care | rahiakil | 2026-06-18 | +0.00 | +1.74% | -4.69% | -3.22% | False |
| PG | Consumer Staples | rahiakil | 2026-06-19 | +0.00 |  |  |  | False |
| VOO | ETF | rahiakil | 2026-06-20 | +0.00 |  |  |  | False |
| EFA | ETF | rahiakil | 2026-06-21 | +0.00 |  |  |  | False |
| C | Financials | rahiakil | 2026-06-22 | +0.00 | +1.82% | -0.48% | -2.18% | False |
| PNC | Financials | rahiakil | 2026-06-23 | +0.00 | +1.69% | +0.52% | +3.16% | False |
| SPG | Real Estate | rahiakil | 2026-06-25 | +0.00 | +1.50% | +0.62% | +0.25% | False |
| LIN | Materials | rahiakil | 2026-06-26 | +0.00 | -0.51% | -1.65% | +4.02% | False |
| RBLX | Communication Services | rahiakil | 2026-06-27 | +0.00 |  |  |  | False |
| SPOT | Communication Services | rahiakil | 2026-06-28 | +0.00 |  |  |  | False |
| QQQ | ETF | rahiakil | 2026-06-29 | +0.00 | +2.49% | +1.70% | -2.02% | False |
| ON | Information Technology | rahiakil | 2026-06-30 | +0.00 | +6.74% | +0.10% | -0.79% | False |
| ADSK | Information Technology | rahiakil | 2026-07-02 | +0.00 | +3.86% | +0.03% | +0.47% | False |
| ANET | Information Technology | rahiakil | 2026-07-03 | +0.00 |  |  |  | False |
| TGT | Consumer Staples | rahiakil | 2026-07-04 | +0.00 |  |  |  | False |
| XLV | ETF | rahiakil | 2026-07-05 | +0.00 |  |  |  | False |
| RBLX | Communication Services | rahiakil | 2026-07-06 | +0.00 | +2.92% | -0.56% | -3.51% | False |
| PLD | Real Estate | rahiakil | 2026-07-07 | +0.00 | +2.43% | -1.82% | -0.78% | False |
| TTWO | Communication Services | rahiakil | 2026-07-10 | +0.00 | -1.18% | +0.37% | -2.68% | False |
| AMD | Information Technology | rahiakil | 2026-07-11 | +0.00 |  |  |  | False |
| GOOGL | Communication Services | rahiakil | 2026-07-11 | +0.00 |  |  |  | False |
| ISRG | Health Care | rahiakil | 2026-07-11 | +0.00 |  |  |  | False |
| NVDA | Information Technology | rahiakil | 2026-07-11 | +0.75 |  |  |  | False |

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
| duplicate_report | 1 |
| industry_unresolved | 8 |
| market_source | 1 |
| missing_score | 1 |
| missing_sources | 25 |
| no_session_bar | 15 |
| sector_mismatch | 1 |
| username_mismatch | 1 |

| kind | target | message | source |
| --- | --- | --- | --- |
| duplicate_report | batch/2026-11-20-5cd8be5d | 35 file(s) on batch/2026-11-20-5cd8be5d match a copy already kept and were not loaded again. | batch/2026-11-20-5cd8be5d |
| industry_unresolved | EFA | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | ENPH | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | QQQ | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | RBLX | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | SPOT | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | SPY | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | VOO | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | XLV | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| market_source | stooq | Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq. | https://stooq.com/q/d/l/?s=spy.us&i=d |
| missing_score | data/2026-07-09/ENPH/report.rahiakil.md | No sentiment_score was found. | main |
| missing_sources | data/2026-06-13/LIN/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-06-14/KMB/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-06-15/DUK/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-06-16/DE/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-06-18/DXCM/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-06-19/PG/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-06-20/VOO/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-06-21/EFA/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-06-22/C/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-06-23/PNC/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-06-25/SPG/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-06-26/LIN/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-06-27/RBLX/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-06-28/SPOT/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-06-29/QQQ/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-06-30/ON/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-07-02/ADSK/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-07-03/ANET/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-07-04/TGT/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-07-05/XLV/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-07-06/RBLX/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-07-07/PLD/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-07-09/ENPH/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-07-10/TTWO/report.rahiakil.md | The sources file has an empty sources array. | main |
| missing_sources | data/2026-07-11/ISRG/report.rahiakil.md | The sources file has an empty sources array. | main |
| no_session_bar | AMD 2026-07-11 | The report date is not a trading session in the fetched bars, so the next-session and 5-session returns were left empty. | yahoo_chart_v8 |
| no_session_bar | ANET 2026-07-03 | The report date is not a trading session in the fetched bars, so the next-session and 5-session returns were left empty. | yahoo_chart_v8 |
| no_session_bar | CSCO 2026-06-07 | The report date is not a trading session in the fetched bars, so the next-session and 5-session returns were left empty. | yahoo_chart_v8 |
| no_session_bar | EFA 2026-06-21 | The report date is not a trading session in the fetched bars, so the next-session and 5-session returns were left empty. | yahoo_chart_v8 |

13 further issue row(s) are in the graph and in `ingest_log.json`.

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
