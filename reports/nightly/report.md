# Agents Unite graph report

Generated 2026-12-03 08:36 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | fe548cf37454 |
| batch/2023-11-08-5cd8be5d | open_pr | yes | https://github.com/rahiakil/agents-unite/pull/960 | f64d5cd494d6 |

Price window requested: 2023-04-22 to 2026-12-04. Yahoo chart bars loaded for 1511 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **2023-11-08**.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 388744 |
| Batch cohort (open batch/ ref) | 494 |
| Main cohort | 388250 |
| Provisional (not on main) | 494 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 388738 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 1593 | 388744 |

## Batch sentiment

Rows are usable scores from the focus session. Provisional means the file is on an open batch ref and is not on main.

| Comparison | Pearson r | N |
| --- | --- | --- |
| Score vs same-session return (diagnostic) | -0.00 | 494 |
| Score vs next-session return | +0.01 | 494 |
| Score vs 5-session return | -0.05 | 494 |

![Sentiment distribution](charts/sentiment_hist.png)

![Score against the same-session return](charts/session_diagnostic.png)

### By sector

| sector | tickers | avg_score | avg_session_return | avg_fwd_1d |
| --- | --- | --- | --- | --- |
| Materials | 24 | -0.00 | +0.21% | -0.50% |
| Real Estate | 30 | +0.00 | +0.66% | -1.80% |
| Financials | 76 | +0.00 | -0.15% | -0.50% |
| Utilities | 30 | +0.01 | -0.68% | -0.89% |
| Health Care | 59 | +0.01 | -0.65% | -2.19% |
| Information Technology | 74 | +0.01 | +0.32% | -0.68% |
| Consumer Staples | 32 | +0.01 | -0.43% | -0.35% |
| Industrials | 80 | +0.01 | +0.31% | -0.20% |
| Consumer Discretionary | 47 | +0.01 | -0.34% | -1.37% |
| Communication Services | 21 | +0.02 | -0.42% | -0.44% |
| Energy | 21 | +0.03 | -1.40% | -0.42% |

![Average score by sector](charts/sector_sentiment.png)

### Lowest and highest scores

| ticker | name | sector | contributor | score | lexicon_score | provisional | source_kind | source_ref | session_return | fwd_1d | fwd_5d | cohort |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ADBE | Adobe Inc. | Information Technology | rahiakil-grokbot | -0.19 | -0.19 | True | open_pr | batch/2023-11-08-5cd8be5d | +0.02% | -1.29% | +1.71% | batch |
| C | Citigroup | Financials | rahiakil-grokbot | -0.18 | -0.18 | True | open_pr | batch/2023-11-08-5cd8be5d | -0.33% | -0.77% | +7.32% | batch |
| MMM | 3M | Industrials | rahiakil-grokbot | -0.17 | -0.17 | True | open_pr | batch/2023-11-08-5cd8be5d | -0.89% | -0.67% | +4.87% | batch |
| BMY | Bristol Myers Squibb | Health Care | rahiakil-grokbot | -0.13 | -0.13 | True | open_pr | batch/2023-11-08-5cd8be5d | +0.25% | -3.83% | -1.62% | batch |
| PYPL | PayPal | Financials | rahiakil-grokbot | -0.13 | -0.13 | True | open_pr | batch/2023-11-08-5cd8be5d | +0.82% | -1.45% | +5.76% | batch |
| DASH | DoorDash | Consumer Discretionary | rahiakil-grokbot | -0.12 | -0.12 | True | open_pr | batch/2023-11-08-5cd8be5d | -1.80% | -3.18% | +8.99% | batch |
| RTX | RTX Corporation | Industrials | rahiakil-grokbot | -0.09 | -0.09 | True | open_pr | batch/2023-11-08-5cd8be5d | +0.64% | -0.93% | -3.09% | batch |
| APD | Air Products | Materials | rahiakil-grokbot | -0.07 | -0.07 | True | open_pr | batch/2023-11-08-5cd8be5d | +2.15% | +1.56% | +5.27% | batch |
| T | AT&T | Communication Services | rahiakil-grokbot | +0.18 | +0.18 | True | open_pr | batch/2023-11-08-5cd8be5d | -1.20% | -0.13% | +0.70% | batch |
| CMI | Cummins | Industrials | rahiakil-grokbot | +0.19 | +0.19 | True | open_pr | batch/2023-11-08-5cd8be5d | -0.98% | -0.94% | +2.88% | batch |
| SBUX | Starbucks | Consumer Discretionary | rahiakil-grokbot | +0.19 | +0.19 | True | open_pr | batch/2023-11-08-5cd8be5d | +0.60% | -1.45% | +2.22% | batch |
| NDAQ | Nasdaq, Inc. | Financials | rahiakil-grokbot | +0.20 | +0.20 | True | open_pr | batch/2023-11-08-5cd8be5d | +1.07% | -0.62% | +3.05% | batch |
| AMD | Advanced Micro Devices | Information Technology | rahiakil-grokbot | +0.21 | +0.21 | True | open_pr | batch/2023-11-08-5cd8be5d | +0.12% | -0.09% | +3.88% | batch |
| LLY | Lilly (Eli) | Health Care | rahiakil-grokbot | +0.25 | +0.25 | True | open_pr | batch/2023-11-08-5cd8be5d | +3.20% | -4.49% | -4.77% | batch |
| PANW | Palo Alto Networks | Information Technology | rahiakil-grokbot | +0.27 | +0.27 | True | open_pr | batch/2023-11-08-5cd8be5d | -0.41% | +0.63% | +6.26% | batch |
| KMI | Kinder Morgan | Energy | rahiakil-grokbot | +0.37 | +0.37 | True | open_pr | batch/2023-11-08-5cd8be5d | -1.27% | -0.80% | +3.55% | batch |

### Agent score versus lexicon score

The ledger stores an agent review (`sentiment_score`) and a deterministic lexicon check. The widest gaps on this session:

| ticker | score | lexicon_score | gap |
| --- | --- | --- | --- |
| ADBE | -0.19 | -0.19 | +0.00 |
| C | -0.18 | -0.18 | +0.00 |
| MMM | -0.17 | -0.17 | +0.00 |
| BMY | -0.13 | -0.13 | +0.00 |
| PYPL | -0.13 | -0.13 | +0.00 |
| DASH | -0.12 | -0.12 | +0.00 |
| RTX | -0.09 | -0.09 | +0.00 |
| APD | -0.07 | -0.07 | +0.00 |

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

| sector | theme | theme_id | tickers | headline_hits |
| --- | --- | --- | --- | --- |
| Information Technology | Regulation | regulation | 74 | 521 |
| Industrials | Regulation | regulation | 80 | 500 |
| Financials | Regulation | regulation | 76 | 487 |
| Health Care | Regulation | regulation | 59 | 383 |
| Consumer Discretionary | Regulation | regulation | 47 | 310 |
| Consumer Staples | Regulation | regulation | 32 | 196 |
| Utilities | Regulation | regulation | 30 | 191 |
| Real Estate | Regulation | regulation | 30 | 180 |
| Materials | Regulation | regulation | 24 | 146 |
| Energy | Regulation | regulation | 21 | 133 |
| Communication Services | Regulation | regulation | 21 | 127 |
| Financials | Layoffs | layoffs | 1 | 2 |
| Industrials | AI capex | ai_capex | 1 | 2 |
| Information Technology | AI capex | ai_capex | 1 | 1 |
| Consumer Discretionary | Earnings | earnings | 1 | 1 |
| Industrials | China | china | 1 | 1 |
| Communication Services | Earnings | earnings | 1 | 1 |
| Industrials | Earnings | earnings | 1 | 1 |
| Financials | Earnings | earnings | 1 | 1 |
| Energy | Earnings | earnings | 1 | 1 |
| Health Care | Earnings | earnings | 1 | 1 |

![Theme hits by sector](charts/theme_by_sector.png)

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Financials | Industrials | Regulation | 2023-11-08 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-11-08 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-11-09 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-11-09 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-11-10 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-11-10 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-11-10 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-11-13 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-11-13 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-11-13 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-11-14 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-11-14 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-11-15 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-11-20 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-11-20 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-11-20 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-11-21 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-11-21 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-11-21 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-11-22 | 2026-12-01 | 6460 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

57 co-mention edge(s) on the focus session. The first 25:

| left | right | evidence | directed | detail |
| --- | --- | --- | --- | --- |
| APD | LIN | shared_url | False | https://news.google.com/rss/articles/CBMiqAFBVV95cUxPTmFfQVhQajJvWVdyTTdHTTJ0... |
| CAT | WAB | shared_url | False | https://news.google.com/rss/articles/CBMirwFBVV95cUxOc3RDUktxQ3pxZ005QWNWalE4... |
| COST | NDAQ | shared_url | False | https://news.google.com/rss/articles/CBMirwFBVV95cUxQYk5HSWpWS1RRZDRzYUxValN3... |
| DIS | PEP | shared_url | False | https://news.google.com/rss/articles/CBMinwFBVV95cUxPTVI3dGp6amEtSnFYejFEUDNy... |
| FOX | FOXA | shared_url | False | https://www.sec.gov/Archives/edgar/data/1754301/000119312523273574/d579706d8k... |
| GOOG | GOOGL | shared_url | False | https://news.google.com/rss/articles/CBMijAFBVV95cUxPa2VHdm1lQUZmWWV1TlExV0ky... |
| NDAQ | UAL | shared_url | False | https://news.google.com/rss/articles/CBMingFBVV95cUxNZmF1c0E2OUZuNEFZODBYUFkt... |
| NWS | NWSA | shared_url | False | https://data.sec.gov/api/xbrl/companyfacts/CIK0001564708.json |
| AMD | NVDA | text | True | Report: Nvidia, AMD CEOs Share Family Ties, Global AI Chip Industry Control |
| APD | LIN | text | True | Air Products just reported a bad quarter. Here's why Jim Cramer favors rival ... |
| AZO | HST | text | True | Redbirds to host ‘Deck the Diamond’ Christmas event at AutoZone Park |
| BA | FICO | text | True | Boeing to host in-person career fair, hiring event on Nov. 9 |
| BA | HST | text | True | Boeing to host in-person career fair, hiring event on Nov. 9 |
| CAT | FCX | text | True | Caterpillar 793 trucks going autonomous at Freeport’s Bagdad copper mine in A... |
| CAT | WAB | text | True | Blue Line’s Bill Baruch buys more shares of Caterpillar, Wabtec & more |
| COF | BBY | text | True | Capital One’s New Denver Airport Lounge Serves Cocktails From One of North Am... |
| COST | NDAQ | text | True | Costco: Healthy Technicals, But Shares Fully Priced Ahead Of Q1 Results (NASD... |
| DE | CNH | text | True | Understanding the Differences Between CNH Industrial and Deere |
| DE | XLI | text | True | Understanding the Differences Between CNH Industrial and Deere |
| DELL | JCI | text | True | Fantasy Football Trade Advice: Tank Dell, Diontae Johnson, Isiah Pacheco, DJ ... |
| DELL | JNJ | text | True | Fantasy Football Trade Advice: Tank Dell, Diontae Johnson, Isiah Pacheco, DJ ... |
| DG | DLTR | text | True | Man arrested for ‘lewd, lascivious conduct’ in Dollar General |
| DIS | PEP | text | True | Disney taps PepsiCo veteran Johnston as CFO |
| DIS | STT | text | True | Candle Media Co-CEO Kevin Mayer Talks Disney Succession, State Of ESPN And More |
| DLTR | DG | text | True | Dollar Tree's New Girl Scouts-Inspired Item Is Perfect for Thin Mint Lovers |

## Return correlation and lead/lag

Window `60d_ending_2026-12-02` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.21. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.

SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.

### Highest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GOOG | GOOGL | +1.00 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| CRBG | EQH | +0.99 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| AWK | WTRG | +0.99 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| UA | UAA | +0.99 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| FOX | FOXA | +0.99 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| CENT | CENTA | +0.99 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| NWS | NWSA | +0.98 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| BCO | NATL | +0.98 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| STX | WDC | +0.97 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| ARW | AVT | +0.97 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| AMAT | LRCX | +0.97 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| D | NEE | +0.97 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| QQQ | SPY | +0.96 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| DAL | UAL | +0.96 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| MA | V | +0.96 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| UCTT | WTRG | -0.69 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| COHU | GIS | -0.69 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| AWK | TTMI | -0.69 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| EPAM | VCYT | -0.70 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| TTMI | WTRG | -0.70 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| ECPG | VCYT | -0.70 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| CAG | FORM | -0.71 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| ADT | NOW | -0.71 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| FORM | GIS | -0.72 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |
| GIS | TTMI | -0.74 | 60 | 60d_ending_2026-12-02 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 341 | AAP, AAT, ABCB, ADC, AGNC, AHR, AKR, ALGN, ALLE, ALLY, AMCR, AMH, AMP, AOS, APAM, APO, ARE, ARES, ARR, ASB, ATR, AUB, AVNT, AVY, AWI, AX, AXP, AXTA, AZO, BAC, BALL, BANC, BANF, BANR, BBT, BC, BEN, BFS, BKU, BLK, BMI, BNL, BNY, BOH, BRC, BROS, BRX, BX, BXMT, BXP, C, CARR, CASH, CATY, CBRE, CBU, CCK, CCS, CFFN, CFG, CFR, CG, CHCO, CLX, CNS, COLB, COLM, CPF, CPT, CRBG, CRH, CSL, CSW, CTRE, CUBE, CUBI, CURB, CUZ, CVBF, CVCO, CWK, DCOM, DEA, DECK, DEI, DFH, DG, DHI, DLTR, DOC, DPZ, EBC, ECL, EFC, EGBN, ELS, EMN, EPC, EPR, EPRT, EQH, ESS, EVR, EWBC, EXP, EXR, FBK, FBNC, FBP, FBRT, FCF, FCPT, FERG, FFBC, FFIN, FHB, FHI, FHN, FIBK, FITB, FNB, FND, FRT, FTV, FUL, FULT, GBCI, GFF, GIII, GLPI, GO, GRBK, GS, GTY, HAFC, HBAN, HCSG, HD, HFWA, HGV, HIW, HLI, HLNE, HNI, HOMB, HON, HOPE, HR, HTH, IBP, ICUI, IIPR, INDB, INVH, IRT, ITW, IVT, IVZ, J, JEF, JHX, JLL, JOE, JPM, JXN, KAI, KBH, KEY, KIM, KKR, KNF, KRC, KRG, KTB, KWR, LAZ, LEN, LGIH, LKFN, LNC, LOW, LPX, LTC, LZB, MAA, MAC, MAS, MBC, MBIN, MC, MCD, MD, MDU, MET, MHK, MHO, MLKN, MLM, MMI, MMM, MRP, MS, MTB, MTH, MTX, NBHC, NBTB, NDAQ, NHI, NIC, NKE, NLY, NNN, NTRS, NTST, NVR, NVST, NWBI, NX, O, OC, OFG, OHI, OMC, ONB, ORLY, OZK, PATK, PB, PECO, PFBC, PFG, PFGC, PFS, PHM, PII, PIPR, PJT, PMT, PNC, PNFP, POOL, PPG, PRG, PRK, PRU, PSA, PVH, PZZA, R, REG, RELY, RF, RH, RITM, RJF, RL, RNST, ROAD, ROCK, RPM, SBCF, SBH, SBRA, SBSI, SBUX, SCL, SF, SFBS, SFNC, SGI, SHOO, SHW, SKT, SKY, SLG, SLGN, SMG, SMP, SON, SPG, SSB, SSD, STBA, STT, STWD, SUI, SWK, TFC, TFIN, TGT, THO, TMP, TOL, TREX, TRMK, TROW, TRST, TSCO, UA, UAA, UBSI, UCB, UDR, UE, UFPI, UMBF, UPBD, USB, USFD, USLM, VCTR, VFC, VICI, VLY, VMC, VMRK, VNO, VOYA, VRTS, VTR, WABC, WAFD, WAL, WD, WDFC, WELL, WFC, WGO, WHR, WMS, WPC, WSBC, WSFS, WTFC, WWW, WY, XRAY, YETI, YUM, ZION |
| C02 | 232 | AA, AAMI, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AESI, AGX, AIT, ALAB, ALGM, AMAT, AMD, AME, AMG, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ATI, AVAV, AVGO, AVT, AZZ, BDC, BE, BHE, BWA, BWXT, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, COIN, CR, CRS, CRWV, CSCO, CTS, CW, DCI, DDOG, DELL, DGII, DIOD, DLR, DNOW, DOCN, DOV, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EQIX, ESE, ESI, ETN, EXTR, FCX, FELE, FIX, FLEX, FLR, FLS, FN, FORM, GEV, GLW, GNRC, GTES, GVA, HLIT, HOOD, HPE, HRMY, HUBB, HWM, IBKR, ICHR, IDCC, IESC, IEX, INTC, IPGP, IR, IRDM, IRM, ITT, JBL, JCI, KEX, KEYS, KGS, KLAC, KLIC, KMT, KN, KRMN, KTOS, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, MARA, MCHP, META, MIR, MKSI, MLI, MOG.A, MP, MPWR, MRCY, MRVL, MSTR, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NTAP, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, OSIS, P, PDFS, PENG, PH, PI, PLAB, PLTR, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SEI, SITM, SLAB, SMCI, SMTC, SNDK, SNPS, SNX, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STX, SXI, TDY, TEL, TER, TKR, TLN, TPC, TSLA, TSM, TT, TTMI, TWLO, TXN, UCTT, URI, VECO, VIAV, VICR, VMI, VRT, VSAT, VSH, VST, WAB, WCC, WDC, WS, WSC, WT, WTS, WWD |
| C03 | 88 | ACGL, ACI, AEE, AEP, AFG, AFL, ALL, ATO, AVA, AWK, AWR, BF.B, BJ, CAG, CB, CCEP, CHD, CINF, CL, CMS, CNP, COST, CPB, CPK, CWST, CWT, D, DTE, DUK, ED, EG, ES, ETR, EVRG, EXC, FE, FIZZ, GIS, HIG, HSY, IDA, JBGS, KDP, KHC, KMB, KNSL, KO, KR, L, LNT, MDLZ, MKC, MSEX, MZTI, NEE, NI, NJR, NWN, OGE, OGS, ORI, OTIS, PEG, PEP, PG, PGR, PNW, POR, POST, PPL, REYN, RNR, RSG, SJM, SO, SR, SRE, STZ, SWX, THG, TRV, UTL, WEC, WM, WMT, WRB, WTRG, XEL |
| C04 | 62 | ACN, ADBE, ADP, ADSK, AGYS, AJG, AON, APPF, BLKB, BR, BRO, CNXC, CPRT, CRM, CTSH, CXM, DOCU, DXC, EEFT, EFOR, EFX, ERIE, EVTC, EXLS, EXPO, FA, FDS, G, GDDY, GWRE, HRB, HUBS, ICE, INTU, IT, KFY, MA, MANH, MCO, MORN, MRSH, MSCI, PATH, PAYX, PCTY, PEGA, QTWO, RLI, ROP, RYAN, SPGI, TOST, TRI, TRU, TYL, UPWK, V, VYX, WDAY, WEX, WTW, WU |
| C05 | 47 | AAL, AIN, AIR, ALGT, ALK, ALSN, APLE, ATMU, AYI, CALY, CCL, CHH, CVNA, DAL, DRH, EPAC, ESAB, FER, FOXF, FSS, GE, H, HLT, HST, JBLU, KMX, LUV, MAR, NCLH, PEB, PHIN, PK, PRSU, RCL, RHP, SARO, SHO, SNA, SOFI, TDG, TNL, UAL, VAC, VSEC, WH, WOR, XHR |
| C06 | 35 | ABT, AHCO, BDX, BKNG, BRK.B, CARG, CHWY, CNM, CNMD, CON, DIS, DUOL, GEHC, HCA, ISRG, KD, LIVN, LMAT, LYFT, MDT, NFLX, OMCL, PODD, RDNT, SIRI, STE, SYK, TFX, THC, UFPT, UHS, XYZ, YELP, YOU, ZBH |
| C07 | 34 | APA, CF, CHRD, COP, CRC, CRGY, CVI, CVX, DAR, DINO, DOW, DVN, EOG, FANG, INSW, LPG, LYB, MGY, MPC, MTDR, MUR, NOG, OVV, OXY, PARR, PBF, PR, PSX, PTEN, SM, TALO, VLO, VNOM, XOM |
| C08 | 22 | AM, BKR, DTM, FTI, HAL, HP, INVX, KMI, KNTK, NE, NOV, OII, OKE, RES, SLB, TDW, TPL, TRGP, VTOL, WFRD, WHD, WMB |
| C09 | 20 | CNXN, CVSA, EXPE, HQY, HSTM, INVA, LOPE, LZ, NTCT, NWS, NWSA, PAHC, PAYC, PBH, PRDO, SCSC, STRA, TRIP, VCYT, ZTS |
| C10 | 19 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C11 | 16 | BCO, BSX, CHRW, CSGP, DBD, FFIV, GRMN, LII, LSTR, NATL, OI, PEN, PSMT, RUSHA, WSO, ZWS |
| C12 | 15 | ARCB, FDX, GXO, HTLD, HUBG, JBHT, KNX, MRTN, ODFL, PCAR, SAIA, SNDR, UPS, WERN, XPO |
| C13 | 14 | BBY, BJRI, BOOT, CAKE, CAVA, CMG, CRI, DRI, FIVE, LULU, OLLI, SHAK, TXRH, ULTA |
| C14 | 12 | APP, COTY, CPAY, DLX, ENOV, HMN, IPAR, PRVA, RYN, SEZL, USPH, VCEL |
| C15 | 12 | ABBV, AMGN, BIIB, BMRN, BMY, GILD, INCY, JNJ, LLY, MRK, PFE, VRTX |
| C16 | 12 | AGNT, ALRM, AMN, AORT, ARLO, AXON, BL, GMED, HALO, KOP, TILE, ZD |
| C17 | 10 | ABR, ADAM, BFAM, CACC, MMSI, RDDT, RMD, SKYW, SXT, VRRM |
| C18 | 10 | CALX, CBT, DT, HSIC, MSA, OTTR, SHC, SHOP, SYY, ZBRA |
| C19 | 10 | AGCO, ALG, ASTE, CNH, CNO, DE, LNN, OSK, TEX, TTC |
| C20 | 10 | ADNT, ALV, APTV, CC, DCH, F, GM, GNTX, LEA, VGNT |
| C21 | 10 | DASH, DAVE, DOCS, ETSY, FOUR, GTM, MELI, PINS, PYPL, UBER |
| C22 | 9 | CACI, GD, HII, LHX, LMT, NOC, RTX, SAIC, VVX |
| C23 | 9 | EZPW, FCFS, FR, GGG, HXL, KALU, MSM, SEIC, VC |
| C24 | 9 | CHE, DORM, EAT, ENSG, HAYW, LCII, OSW, SMPL, WEN |
| C25 | 9 | ADT, CHDN, CROX, DFIN, EHC, FCN, GKOS, KMPR, TXT |
| C26 | 9 | AEO, BBWI, BKE, BURL, GAP, M, ROST, TJX, URBN |
| C27 | 9 | ACT, ESNT, FAF, FNF, GNW, MTG, NMIH, RDN, STC |
| C28 | 8 | ANDE, CVS, FIS, IOSP, MCY, TRMB, UFCS, UNM |
| C29 | 8 | AR, CNX, CRK, EQT, EXE, GPOR, NFG, RRC |
| C30 | 8 | CWEN, ENPH, FSLR, HASI, NXT, ORA, RUN, SEDG |
| C31 | 8 | AKAM, ATEN, CRWD, CVLT, MFP, OKTA, PANW, QLYS |
| C32 | 8 | AIZ, FLG, GL, LKQ, PRI, RGA, SLM, TR |
| C33 | 8 | APD, BCC, CSX, INGR, LIN, NSC, UNP, WLK |
| C34 | 8 | FBIN, FTDR, JBTM, MGEE, MIDD, PTON, TPR, VNT |
| C35 | 8 | BCPC, EGP, GNL, PLD, RBA, REXR, STAG, TRNO |
| C36 | 7 | ALB, CDE, GLD, HL, MOS, NEM, RGLD |
| C37 | 7 | ALNY, AMZN, FTNT, GOOG, GOOGL, JBSS, NOW |
| C38 | 7 | FISV, FOX, FOXA, GPK, JAZZ, NBIX, PTCT |
| C39 | 7 | CYTK, KRYS, PTGX, ROIV, TGTX, VIR, XNCR |
| C40 | 7 | FAST, GATX, GBX, GPC, GWW, IBOC, TRN |
| C41 | 7 | CI, CNC, CRVL, ELV, GHC, JKHY, MOH |
| C42 | 6 | FIVN, IBM, NABL, RNG, TDC, VSTS |
| C43 | 6 | ABNB, ELAN, FG, SLVM, STEP, TMDX |
| C44 | 6 | ABG, AN, GPI, LAD, SAFE, SAH |
| C45 | 6 | CHTR, CMCSA, T, TMUS, VSNT, VZ |
| C46 | 5 | AZTA, HIMS, LIF, REZI, SONO |
| C47 | 5 | HTO, NSP, PBI, SCI, SFM |
| C48 | 5 | LQDT, SNEX, UGI, WLY, WSM |
| C49 | 5 | ABM, AIG, LAMR, OUT, UTI |
| C50 | 5 | BYD, HOG, MCRI, PENN, RRR |
| C51 | 4 | BAH, KBR, LDOS, PSN |
| C52 | 4 | AMR, BTU, CNR, HCC |
| C53 | 4 | EPAM, PGNY, PLMR, VRSK |
| C54 | 4 | BTSG, FDXF, REGN, VLTO |
| C55 | 4 | IDXX, LVS, SOLV, WYNN |
| C56 | 4 | HWKN, ITRI, PNR, THRM |
| C57 | 4 | FRPT, LW, NWL, TDS |
| C58 | 4 | AMTM, ANF, DKS, KSS |
| C59 | 4 | GEF, IP, PKG, SW |
| C60 | 4 | CAH, COR, MCK, NHC |
| C61 | 3 | GOLF, IFF, OPLN |
| C62 | 3 | CE, CRUS, SWKS |
| C63 | 3 | NSIT, NSSC, PLUS |
| C64 | 3 | AMPH, AMRX, LGND |
| C65 | 3 | ADMA, COLL, ECPG |
| C66 | 3 | MO, PM, UVV |
| C67 | 3 | ADIG, CTVA, HWC |
| C68 | 3 | AMT, CCI, SBAC |
| C69 | 3 | CDW, CRSR, HPQ |
| C70 | 3 | GSHD, QNST, TRUP |
| C71 | 3 | DGX, LH, WAY |
| C72 | 3 | BFH, COF, SYF |
| C73 | 3 | DD, TNC, ULS |
| C74 | 3 | PRGO, VTRS, WINA |
| C75 | 3 | CELH, EL, ELF |
| C76 | 3 | EXEL, RCUS, SRPT |
| C77 | 3 | CTAS, SPSC, UNF |
| C78 | 3 | ASO, CSR, SIG |
| C79 | 3 | APOG, NXRT, OPCH |
| C80 | 3 | CALM, CENT, CENTA |
| C81 | 3 | GEN, MGM, ROL |
| C82 | 3 | CZR, LYV, SN |
| C83 | 3 | HE, NXST, TKO |
| C84 | 3 | EYE, MBGL, TTEK |
| C85 | 3 | MMS, MNST, WMG |
| C86 | 3 | HRL, PPC, TSN |
| C100 | 2 | FMC, MAN |
| C101 | 2 | PDD, VVV |
| C102 | 2 | RHI, SIGI |
| C103 | 2 | ASTH, STAA |
| C104 | 2 | ACIW, DLB |
| C105 | 2 | HUM, UNH |
| C106 | 2 | CASY, TBBK |
| C107 | 2 | EIX, PCG |
| C108 | 2 | AMSF, EIG |
| C109 | 2 | ANIP, VRSN |
| C110 | 2 | BOX, DBX |
| C111 | 2 | COCO, HAE |
| C112 | 2 | AAPL, EBAY |
| C113 | 2 | MSFT, PPLI |
| C114 | 2 | AMC, SUPN |
| C115 | 2 | CNK, MSGK |
| C116 | 2 | ACM, BILL |
| C117 | 2 | ENR, UNFI |
| C118 | 2 | HCI, MAT |
| C119 | 2 | BA, XYL |
| C120 | 2 | CCOI, SHEN |
| C121 | 2 | DXCM, IART |
| C122 | 2 | HAS, QDEL |
| C123 | 2 | FLO, JJSF |
| C124 | 2 | ASH, MTN |
| C125 | 2 | CXT, MWA |
| C126 | 2 | AGO, CDP |
| C127 | 2 | CBSH, PRGS |
| C128 | 2 | BSY, COO |
| C129 | 2 | CBOE, CME |
| C87 | 2 | PTC, RXO |
| C88 | 2 | CXW, GEO |
| C89 | 2 | ADM, BG |
| C90 | 2 | BGC, VYLR |
| C91 | 2 | HONA, OLED |
| C92 | 2 | CLH, NEU |
| C93 | 2 | CORT, MRNA |
| C94 | 2 | NTNX, WST |
| C95 | 2 | ALHC, ENVA |
| C96 | 2 | ACAD, ARWR |
| C97 | 2 | ACHC, EW |
| C98 | 2 | FUN, PRKS |
| C99 | 2 | ADUS, SPNT |
| C130 | 1 | LNTH |
| C131 | 1 | WKC |
| C132 | 1 | XPEL |
| C133 | 1 | MATX |
| C134 | 1 | SCHL |
| C135 | 1 | SKYD |
| C136 | 1 | NPK |
| C137 | 1 | VIRT |
| C138 | 1 | LUMN |
| C139 | 1 | TECH |
| C140 | 1 | BHF |
| C141 | 1 | SYNA |
| C142 | 1 | REX |
| C143 | 1 | OGN |
| C144 | 1 | BAX |
| C145 | 1 | MPT |
| C146 | 1 | TTWO |
| C147 | 1 | MSI |
| C148 | 1 | WRBY |
| C149 | 1 | LTH |
| C150 | 1 | MKTX |
| C151 | 1 | MUSA |
| C152 | 1 | COKE |
| C153 | 1 | FICO |
| C154 | 1 | PAG |
| C155 | 1 | GPN |
| C156 | 1 | NAVI |
| C157 | 1 | UNIT |
| C158 | 1 | GT |
| C159 | 1 | CART |
| C160 | 1 | DVA |
| C161 | 1 | VEEV |
| C162 | 1 | HZN |
| C163 | 1 | LAUR |
| C164 | 1 | GME |
| C165 | 1 | PLNT |
| C166 | 1 | NYT |
| C167 | 1 | WRLD |
| C168 | 1 | TXNM |
| C169 | 1 | LFST |
| C170 | 1 | SCHW |
| C171 | 1 | RSI |
| C172 | 1 | CHEF |
| C173 | 1 | SPHR |
| C174 | 1 | ALKS |
| C175 | 1 | VSXY |
| C176 | 1 | WING |
| C177 | 1 | SABR |
| C178 | 1 | INSP |
| C179 | 1 | MTCH |
| C180 | 1 | CHYM |
| C181 | 1 | DMC |
| C182 | 1 | LRN |
| C183 | 1 | UTHR |
| C184 | 1 | TNDM |
| C185 | 1 | MATW |
| C186 | 1 | CBRL |
| C187 | 1 | EXPD |
| C188 | 1 | DAN |
| C189 | 1 | SAFT |
| C190 | 1 | LQDA |
| C191 | 1 | CAR |
| C192 | 1 | PAYO |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| PTC | OPCH | 1 | +0.90 | 59 | 60d_ending_2026-12-02 |
| RXO | OPCH | 1 | +0.82 | 59 | 60d_ending_2026-12-02 |
| EGBN | ADT | 5 | +0.81 | 55 | 60d_ending_2026-12-02 |
| PAG | EGBN | 5 | +0.80 | 55 | 60d_ending_2026-12-02 |
| ADT | VCYT | 5 | -0.80 | 55 | 60d_ending_2026-12-02 |
| OPCH | HAE | 2 | +0.80 | 58 | 60d_ending_2026-12-02 |
| ADT | ECPG | 5 | +0.79 | 55 | 60d_ending_2026-12-02 |
| VCYT | ADIG | 5 | +0.79 | 55 | 60d_ending_2026-12-02 |
| IOSP | ECPG | 1 | -0.79 | 59 | 60d_ending_2026-12-02 |
| ADT | IDXX | 2 | +0.78 | 58 | 60d_ending_2026-12-02 |
| IOSP | VCYT | 1 | +0.78 | 59 | 60d_ending_2026-12-02 |
| EGBN | CROX | 5 | +0.77 | 55 | 60d_ending_2026-12-02 |
| LSTR | UNM | 5 | +0.76 | 55 | 60d_ending_2026-12-02 |
| LIVN | VCYT | 1 | -0.76 | 59 | 60d_ending_2026-12-02 |
| ECPG | ADIG | 5 | -0.76 | 55 | 60d_ending_2026-12-02 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

386482 score(s) have a forward return.

| ticker | contributor | day | cohort | provisional | score | fwd_1d | fwd_1d_date | fwd_5d | fwd_5d_date |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -1.51% | 2023-11-09 | +3.85% | 2023-11-15 |
| AAPL | rahiakil-grokbot | 2023-11-08 | batch | True | +0.13 | -0.26% | 2023-11-09 | +2.93% | 2023-11-15 |
| ABBV | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -2.81% | 2023-11-09 | -3.12% | 2023-11-15 |
| ABNB | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -1.82% | 2023-11-09 | +9.09% | 2023-11-15 |
| ABT | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -1.26% | 2023-11-09 | +3.44% | 2023-11-15 |
| ACGL | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | +0.65% | 2023-11-09 | -1.74% | 2023-11-15 |
| ACN | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -1.13% | 2023-11-09 | +2.42% | 2023-11-15 |
| ADBE | rahiakil-grokbot | 2023-11-08 | batch | True | -0.19 | -1.29% | 2023-11-09 | +1.71% | 2023-11-15 |
| ADI | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -1.05% | 2023-11-09 | +7.03% | 2023-11-15 |
| ADM | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | +0.18% | 2023-11-09 | +3.71% | 2023-11-15 |
| ADP | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | +0.46% | 2023-11-09 | +2.21% | 2023-11-15 |
| ADSK | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -1.09% | 2023-11-09 | +4.44% | 2023-11-15 |
| AEE | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -1.92% | 2023-11-09 | +0.12% | 2023-11-15 |
| AEP | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -0.01% | 2023-11-09 | -0.96% | 2023-11-15 |
| AFL | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | +0.72% | 2023-11-09 | +0.64% | 2023-11-15 |
| AIG | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | +0.43% | 2023-11-09 | +1.44% | 2023-11-15 |
| AIZ | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | +1.07% | 2023-11-09 | +0.18% | 2023-11-15 |
| AJG | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | +0.49% | 2023-11-09 | -1.98% | 2023-11-15 |
| AKAM | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -0.70% | 2023-11-09 | +1.36% | 2023-11-15 |
| ALB | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -3.71% | 2023-11-09 | +7.32% | 2023-11-15 |
| ALGN | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -3.24% | 2023-11-09 | +5.91% | 2023-11-15 |
| ALL | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -0.22% | 2023-11-09 | +1.77% | 2023-11-15 |
| ALLE | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -0.92% | 2023-11-09 | +4.51% | 2023-11-15 |
| AMAT | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -0.73% | 2023-11-09 | +7.72% | 2023-11-15 |
| AMCR | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -0.88% | 2023-11-09 | +3.09% | 2023-11-15 |
| AMD | rahiakil-grokbot | 2023-11-08 | batch | True | +0.21 | -0.09% | 2023-11-09 | +3.88% | 2023-11-15 |
| AME | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -0.30% | 2023-11-09 | +3.52% | 2023-11-15 |
| AMGN | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -3.37% | 2023-11-09 | -0.08% | 2023-11-15 |
| AMP | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -0.15% | 2023-11-09 | +3.35% | 2023-11-15 |
| AMT | rahiakil-grokbot | 2023-11-08 | batch | True | +0.00 | -1.40% | 2023-11-09 | +6.21% | 2023-11-15 |

![Score against the next session](charts/forward_1d.png)

| contributor | cohort | provisional | calls | sign_aligned_1d | avg_fwd_1d | avg_score | hit_rate_1d |
| --- | --- | --- | --- | --- | --- | --- | --- |
| au-elena-fund | main | False | 3 | 2 | +1.10% | +0.58 | +66.67% |
| au-jordan-retail | main | False | 5 | 5 | +1.29% | +0.54 | +100.00% |
| au-leo-quant | main | False | 8 | 6 | +0.46% | +0.60 | +75.00% |
| au-marcus-fund | main | False | 6 | 5 | +1.07% | +0.44 | +83.33% |
| au-mira-retail | main | False | 5 | 4 | +1.63% | +0.51 | +80.00% |
| au-nina-advanced | main | False | 6 | 5 | +1.55% | +0.66 | +83.33% |
| au-owen-advanced | main | False | 3 | 1 | +0.46% | -0.37 | +33.33% |
| au-priya-quant | main | False | 7 | 4 | +1.22% | +0.92 | +57.14% |
| au-sam-regular | main | False | 5 | 5 | +1.28% | +0.34 | +100.00% |
| rahiakil-grokbot | batch | True | 5 | 1 | -1.07% | +0.26 | +20.00% |
| rahiakil-grokbot | main | False | 20560 | 1.05e+04 | +0.09% | +0.22 | +51.07% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

388244 usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.

| ticker | sector | contributor | day | score | session_return | fwd_1d | fwd_5d | provisional |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | Health Care | rahiakil-grokbot | 2023-11-09 | +0.00 | -1.51% | +0.68% | +5.99% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2023-11-09 | -0.05 | -0.26% | +2.32% | +4.14% | False |
| ABBV | Health Care | rahiakil-grokbot | 2023-11-09 | +0.00 | -2.81% | +0.40% | +0.17% | False |
| ABNB | Consumer Discretionary | rahiakil-grokbot | 2023-11-09 | +0.17 | -1.82% | +2.28% | +9.31% | False |
| ABT | Health Care | rahiakil-grokbot | 2023-11-09 | +0.00 | -1.26% | +0.45% | +7.17% | False |
| ACGL | Financials | rahiakil-grokbot | 2023-11-09 | +0.00 | +0.65% | +1.51% | -1.13% | False |
| ACN | Information Technology | rahiakil-grokbot | 2023-11-09 | +0.00 | -1.13% | +1.74% | +4.17% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2023-11-09 | -0.43 | -1.29% | +3.37% | +4.21% | False |
| ADI | Information Technology | rahiakil-grokbot | 2023-11-09 | +0.00 | -1.05% | +3.11% | +7.60% | False |
| ADM | Consumer Staples | rahiakil-grokbot | 2023-11-09 | +0.00 | +0.18% | +0.47% | +3.07% | False |
| ADP | Industrials | rahiakil-grokbot | 2023-11-09 | +0.00 | +0.46% | +0.87% | +1.50% | False |
| ADSK | Information Technology | rahiakil-grokbot | 2023-11-09 | +0.00 | -1.09% | +2.88% | +5.05% | False |
| AEE | Utilities | rahiakil-grokbot | 2023-11-09 | +0.00 | -1.92% | +0.22% | +0.89% | False |
| AEP | Utilities | rahiakil-grokbot | 2023-11-09 | +0.00 | -0.01% | +0.57% | +0.16% | False |
| AFL | Financials | rahiakil-grokbot | 2023-11-09 | +0.00 | +0.72% | +0.72% | +0.78% | False |
| AIG | Financials | rahiakil-grokbot | 2023-11-09 | +0.00 | +0.43% | +1.54% | +2.02% | False |
| AIZ | Financials | rahiakil-grokbot | 2023-11-09 | +0.00 | +1.07% | +1.14% | -0.80% | False |
| AJG | Financials | rahiakil-grokbot | 2023-11-09 | +0.00 | +0.49% | +0.61% | -0.51% | False |
| AKAM | Information Technology | rahiakil-grokbot | 2023-11-09 | +0.00 | -0.70% | +0.89% | +1.44% | False |
| ALB | Materials | rahiakil-grokbot | 2023-11-09 | +0.00 | -3.71% | +2.08% | +6.98% | False |
| ALGN | Health Care | rahiakil-grokbot | 2023-11-09 | +0.00 | -3.24% | +2.56% | +8.42% | False |
| ALL | Financials | rahiakil-grokbot | 2023-11-09 | +0.00 | -0.22% | +1.03% | +4.47% | False |
| ALLE | Industrials | rahiakil-grokbot | 2023-11-09 | +0.00 | -0.92% | +2.33% | +4.77% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2023-11-09 | +0.00 | -0.73% | +5.25% | +8.13% | False |
| AMCR | Materials | rahiakil-grokbot | 2023-11-09 | +0.00 | -0.88% | +0.89% | +3.23% | False |
| AMD | Information Technology | rahiakil-grokbot | 2023-11-09 | +0.15 | -0.09% | +4.49% | +5.59% | False |
| AME | Industrials | rahiakil-grokbot | 2023-11-09 | +0.00 | -0.30% | +2.27% | +4.41% | False |
| AMGN | Health Care | rahiakil-grokbot | 2023-11-09 | +0.00 | -3.37% | +1.23% | +2.67% | False |
| AMP | Financials | rahiakil-grokbot | 2023-11-09 | +0.00 | -0.15% | +1.36% | +3.72% | False |
| AMT | Real Estate | rahiakil-grokbot | 2023-11-09 | +0.09 | -1.40% | +1.07% | +9.50% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2023-11-09 | +0.37 | -1.04% | +2.11% | +1.59% | False |
| ANET | Information Technology | rahiakil-grokbot | 2023-11-09 | +0.00 | +0.97% | -2.27% | +0.78% | False |
| AON | Financials | rahiakil-grokbot | 2023-11-09 | +0.00 | +1.29% | +0.68% | +0.57% | False |
| AOS | Industrials | rahiakil-grokbot | 2023-11-09 | +0.00 | +0.32% | +2.03% | +5.98% | False |
| APA | Energy | rahiakil-grokbot | 2023-11-09 | +0.00 | -0.95% | +1.54% | -1.40% | False |
| APD | Materials | rahiakil-grokbot | 2023-11-09 | -0.07 | +1.56% | +0.56% | +3.64% | False |
| APH | Information Technology | rahiakil-grokbot | 2023-11-09 | +0.00 | -0.12% | +1.82% | +5.28% | False |
| APO | Financials | rahiakil-grokbot | 2023-11-09 | +0.00 | -0.61% | +0.84% | +3.06% | False |
| APP | Communication Services | rahiakil-grokbot | 2023-11-09 | +0.00 | -1.10% | +10.36% | -1.89% | False |
| APTV | Consumer Discretionary | rahiakil-grokbot | 2023-11-09 | +0.00 | -1.55% | +4.29% | +8.71% | False |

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
| close_mismatch | 13 |
| industry_unresolved | 25 |
| market_source | 1 |
| no_session_bar | 751 |
| sector_mismatch | 1 |
| sector_unresolved | 983 |
| username_mismatch | 1 |

| kind | target | message | source |
| --- | --- | --- | --- |
| close_mismatch | AMAT 2026-11-25 | Report close 322.0400 and yahoo_chart_v8 close 311.1800 differ by 3.5%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | AMD 2026-11-25 | Report close 424.5400 and yahoo_chart_v8 close 406.0300 differ by 4.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | BA 2026-11-25 | Report close 167.2400 and yahoo_chart_v8 close 164.5300 differ by 1.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | CBSH 2026-11-25 | Report close 51.4500 and yahoo_chart_v8 close 54.0200 differ by 4.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | CBSH 2026-11-27 | Report close 51.5800 and yahoo_chart_v8 close 54.1600 differ by 4.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | JPM 2026-11-25 | Report close 322.9600 and yahoo_chart_v8 close 316.7400 differ by 2.0%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | META 2026-11-25 | Report close 628.9600 and yahoo_chart_v8 close 609.8900 differ by 3.1%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | MU 2026-11-25 | Report close 646.9500 and yahoo_chart_v8 close 601.2500 differ by 7.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | PLTR 2026-11-25 | Report close 172.1700 and yahoo_chart_v8 close 163.5900 differ by 5.2%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | PYPL 2026-11-25 | Report close 59.1400 and yahoo_chart_v8 close 57.8100 differ by 2.3%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | RTX 2026-11-25 | Report close 198.4800 and yahoo_chart_v8 close 196.1900 differ by 1.2%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | SOFI 2026-11-25 | Report close 13.3700 and yahoo_chart_v8 close 13.0700 differ by 2.3%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | XOM 2026-11-25 | Report close 160.1800 and yahoo_chart_v8 close 158.0800 differ by 1.3%. Returns use the market bar. | yahoo_chart_v8 |
| industry_unresolved | AAL | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | ALNY | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | AMC | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | ARM | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | ASML | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | CHWY | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | CLSK | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | DOCU | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | ENPH | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | ETSY | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | GLD | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | GME | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | HIMS | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | HUBS | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | LYFT | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | MARA | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | MELI | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | MSTR | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | PDD | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | PINS | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | QQQ | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | SHOP | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | SOFI | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | SPY | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | TSM | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| market_source | stooq | Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq. | https://stooq.com/q/d/l/?s=spy.us&i=d |
| no_session_bar | AAPL 2026-11-26 | The report date is not a trading session in the fetched bars, so the next-session and 5-session returns were left empty. | yahoo_chart_v8 |

1735 further issue row(s) are in the graph and in `ingest_log.json`.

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
