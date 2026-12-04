# Agents Unite graph report

Generated 2026-12-04 15:40 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | f08774761c7b |
| batch/2023-06-16-5cd8be5d | open_pr | yes | https://github.com/rahiakil/agents-unite/pull/1083 | 681c87925bb6 |

Price window requested: 2022-11-28 to 2026-12-05. Yahoo chart bars loaded for 1511 symbol(s). Stooq: Stooq request failed (URLError: <urlopen error timed out>).

Focus session for the batch tables: **2023-06-16**.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 439516 |
| Batch cohort (open batch/ ref) | 492 |
| Main cohort | 439024 |
| Provisional (not on main) | 492 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 439510 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 1593 | 439516 |

## Batch sentiment

Rows are usable scores from the focus session. Provisional means the file is on an open batch ref and is not on main.

| Comparison | Pearson r | N |
| --- | --- | --- |
| Score vs same-session return (diagnostic) | -0.05 | 492 |
| Score vs next-session return | -0.09 | 492 |
| Score vs 5-session return | -0.12 | 492 |

![Sentiment distribution](charts/sentiment_hist.png)

![Score against the same-session return](charts/session_diagnostic.png)

### By sector

| sector | tickers | avg_score | avg_session_return | avg_fwd_1d |
| --- | --- | --- | --- | --- |
| Communication Services | 21 | -0.01 | -0.46% | -1.22% |
| Health Care | 58 | -0.01 | +0.20% | -0.44% |
| Consumer Staples | 32 | -0.00 | +0.16% | -0.86% |
| Energy | 21 | +0.00 | +0.19% | -2.14% |
| Materials | 24 | +0.00 | +0.51% | -1.42% |
| Industrials | 79 | +0.00 | -0.14% | -0.53% |
| Financials | 76 | +0.01 | -0.23% | -0.80% |
| Real Estate | 30 | +0.01 | -0.11% | -1.19% |
| Utilities | 30 | +0.01 | +0.18% | -1.08% |
| Consumer Discretionary | 47 | +0.01 | -0.28% | -0.35% |
| Information Technology | 74 | +0.02 | -0.49% | -1.04% |

![Average score by sector](charts/sector_sentiment.png)

### Lowest and highest scores

| ticker | name | sector | contributor | score | lexicon_score | provisional | source_kind | source_ref | session_return | fwd_1d | fwd_5d | cohort |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BIIB | Biogen | Health Care | rahiakil-grokbot | -0.17 | -0.17 | True | open_pr | batch/2023-06-16-5cd8be5d | -0.12% | -1.24% | -5.34% | batch |
| PYPL | PayPal | Financials | rahiakil-grokbot | -0.14 | -0.14 | True | open_pr | batch/2023-06-16-5cd8be5d | +0.88% | +3.70% | +0.02% | batch |
| ABBV | AbbVie | Health Care | rahiakil-grokbot | -0.13 | -0.13 | True | open_pr | batch/2023-06-16-5cd8be5d | +2.02% | -0.59% | -2.66% | batch |
| V | Visa Inc. | Financials | rahiakil-grokbot | -0.13 | -0.13 | True | open_pr | batch/2023-06-16-5cd8be5d | +1.21% | -1.07% | -1.14% | batch |
| PNC | PNC Financial Services | Financials | rahiakil-grokbot | -0.11 | -0.11 | True | open_pr | batch/2023-06-16-5cd8be5d | -0.25% | -1.56% | -3.69% | batch |
| KR | Kroger | Consumer Staples | rahiakil-grokbot | -0.10 | -0.10 | True | open_pr | batch/2023-06-16-5cd8be5d | +0.50% | -0.74% | +1.04% | batch |
| WMT | Walmart | Consumer Staples | rahiakil-grokbot | -0.10 | -0.10 | True | open_pr | batch/2023-06-16-5cd8be5d | -1.39% | -0.88% | -0.31% | batch |
| COST | Costco | Consumer Staples | rahiakil-grokbot | -0.09 | -0.09 | True | open_pr | batch/2023-06-16-5cd8be5d | -1.05% | -0.75% | -0.04% | batch |
| AVGO | Broadcom | Information Technology | rahiakil-grokbot | +0.17 | +0.17 | True | open_pr | batch/2023-06-16-5cd8be5d | -1.73% | -0.01% | -4.85% | batch |
| CB | Chubb Limited | Financials | rahiakil-grokbot | +0.17 | +0.17 | True | open_pr | batch/2023-06-16-5cd8be5d | +1.92% | -0.86% | -2.13% | batch |
| ORCL | Oracle Corporation | Information Technology | rahiakil-grokbot | +0.20 | +0.20 | True | open_pr | batch/2023-06-16-5cd8be5d | -0.86% | -2.73% | -6.92% | batch |
| BLK | BlackRock | Financials | rahiakil-grokbot | +0.22 | +0.22 | True | open_pr | batch/2023-06-16-5cd8be5d | -1.18% | -1.68% | -3.22% | batch |
| DUK | Duke Energy | Utilities | rahiakil-grokbot | +0.25 | +0.25 | True | open_pr | batch/2023-06-16-5cd8be5d | +0.53% | -1.33% | -1.45% | batch |
| HPQ | HP Inc. | Information Technology | rahiakil-grokbot | +0.25 | +0.25 | True | open_pr | batch/2023-06-16-5cd8be5d | -0.32% | -2.71% | -3.97% | batch |
| UAL | United Airlines Holdings | Industrials | rahiakil-grokbot | +0.33 | +0.33 | True | open_pr | batch/2023-06-16-5cd8be5d | -0.15% | -1.50% | -0.34% | batch |
| MSFT | Microsoft | Information Technology | rahiakil-grokbot | +0.34 | +0.34 | True | open_pr | batch/2023-06-16-5cd8be5d | -1.66% | -1.25% | -4.01% | batch |

### Agent score versus lexicon score

The ledger stores an agent review (`sentiment_score`) and a deterministic lexicon check. The widest gaps on this session:

| ticker | score | lexicon_score | gap |
| --- | --- | --- | --- |
| BIIB | -0.17 | -0.17 | +0.00 |
| PYPL | -0.14 | -0.14 | +0.00 |
| ABBV | -0.13 | -0.13 | +0.00 |
| V | -0.13 | -0.13 | +0.00 |
| PNC | -0.11 | -0.11 | +0.00 |
| KR | -0.10 | -0.10 | +0.00 |
| WMT | -0.10 | -0.10 | +0.00 |
| COST | -0.09 | -0.09 | +0.00 |

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

| sector | theme | theme_id | tickers | headline_hits |
| --- | --- | --- | --- | --- |
| Information Technology | Regulation | regulation | 74 | 540 |
| Industrials | Regulation | regulation | 79 | 487 |
| Financials | Regulation | regulation | 76 | 439 |
| Health Care | Regulation | regulation | 58 | 349 |
| Consumer Discretionary | Regulation | regulation | 47 | 283 |
| Consumer Staples | Regulation | regulation | 32 | 201 |
| Utilities | Regulation | regulation | 30 | 170 |
| Real Estate | Regulation | regulation | 30 | 167 |
| Materials | Regulation | regulation | 24 | 130 |
| Energy | Regulation | regulation | 21 | 116 |
| Communication Services | Regulation | regulation | 21 | 107 |
| Information Technology | AI capex | ai_capex | 1 | 2 |
| Financials | Market stress | market_stress | 1 | 1 |
| Information Technology | Earnings | earnings | 1 | 1 |
| Financials | Inflation | inflation | 1 | 1 |
| Real Estate | AI capex | ai_capex | 1 | 1 |
| Information Technology | China | china | 1 | 1 |

![Theme hits by sector](charts/theme_by_sector.png)

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Financials | Industrials | Regulation | 2023-07-06 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-07-06 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-07-06 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2023-07-25 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-08-07 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-08-07 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-08-07 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-08-07 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2023-09-05 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-09-05 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-09-22 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-09-28 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-09-28 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2023-10-03 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-10-03 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-10-03 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-10-03 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2023-12-01 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-12-01 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-12-01 | 2026-12-02 | 6460 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

85 co-mention edge(s) on the focus session. The first 25:

| left | right | evidence | directed | detail |
| --- | --- | --- | --- | --- |
| BLK | COIN | shared_url | False | https://news.google.com/rss/articles/CBMirgFBVV95cUxNaHVDVmtjVjU2amtqSUt3NXBG... |
| COST | WMT | shared_url | False | https://news.google.com/rss/articles/CBMirwFBVV95cUxOdGx3LVVFN3JBMzFYQVhGMVE2... |
| FOX | FOXA | shared_url | False | https://www.sec.gov/Archives/edgar/data/1754301/000119312523167872/d630896d8k... |
| GOOG | GOOGL | shared_url | False | https://news.google.com/rss/articles/CBMiqgFBVV95cUxOdmp0WlZTX0FCc1VpbmJaM2l3... |
| GOOG | META | shared_url | False | https://news.google.com/rss/articles/CBMiqgFBVV95cUxOdmp0WlZTX0FCc1VpbmJaM2l3... |
| GOOGL | META | shared_url | False | https://news.google.com/rss/articles/CBMiqgFBVV95cUxOdmp0WlZTX0FCc1VpbmJaM2l3... |
| JPM | SCHW | shared_url | False | https://news.google.com/rss/articles/CBMijwFBVV95cUxPVl9IQU5Ca1hsRnpFMzM5Q3J0... |
| NWS | NWSA | shared_url | False | https://data.sec.gov/api/xbrl/companyfacts/CIK0001564708.json |
| ACN | STT | text | True | Accenture’s State of Cybersecurity Resilience 2023 Report |
| AMD | NVDA | text | True | AWS eyes AMD chips, challenging Nvidia’s dominance |
| BLK | COIN | text | True | BlackRock files to launch Bitcoin ETF with Coinbase and Nasdaq listed as part... |
| BLK | EEM | text | True | XEG: BlackRock Asset Management Canada Ltd - BlackRock Canada iShares S&P/TSX... |
| BLK | EFA | text | True | XEG: BlackRock Asset Management Canada Ltd - BlackRock Canada iShares S&P/TSX... |
| BLK | ETHA | text | True | XEG: BlackRock Asset Management Canada Ltd - BlackRock Canada iShares S&P/TSX... |
| BLK | EWJ | text | True | XEG: BlackRock Asset Management Canada Ltd - BlackRock Canada iShares S&P/TSX... |
| BLK | FXI | text | True | XEG: BlackRock Asset Management Canada Ltd - BlackRock Canada iShares S&P/TSX... |
| BLK | HYG | text | True | XEG: BlackRock Asset Management Canada Ltd - BlackRock Canada iShares S&P/TSX... |
| BLK | IBIT | text | True | XEG: BlackRock Asset Management Canada Ltd - BlackRock Canada iShares S&P/TSX... |
| BLK | IWM | text | True | XEG: BlackRock Asset Management Canada Ltd - BlackRock Canada iShares S&P/TSX... |
| BLK | NDAQ | text | True | BlackRock files to launch Bitcoin ETF with Coinbase and Nasdaq listed as part... |
| BLK | NWS | text | True | XEG: BlackRock Asset Management Canada Ltd - BlackRock Canada iShares S&P/TSX... |
| BLK | NWSA | text | True | XEG: BlackRock Asset Management Canada Ltd - BlackRock Canada iShares S&P/TSX... |
| BLK | SLV | text | True | XEG: BlackRock Asset Management Canada Ltd - BlackRock Canada iShares S&P/TSX... |
| BLK | TLT | text | True | XEG: BlackRock Asset Management Canada Ltd - BlackRock Canada iShares S&P/TSX... |
| COIN | BLK | text | True | BlackRock files to launch Bitcoin ETF with Coinbase and Nasdaq listed as part... |

## Return correlation and lead/lag

Window `60d_ending_2026-12-04` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.21. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.

SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.

### Highest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GOOG | GOOGL | +1.00 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| CRBG | EQH | +0.99 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| AWK | WTRG | +0.99 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| UA | UAA | +0.99 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| FOX | FOXA | +0.99 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| NWS | NWSA | +0.98 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| CENT | CENTA | +0.98 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| BCO | NATL | +0.98 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| STX | WDC | +0.97 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| ARW | AVT | +0.97 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| AMAT | LRCX | +0.97 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| D | NEE | +0.96 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| DHI | PHM | +0.96 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| QQQ | SPY | +0.96 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| DAL | UAL | +0.96 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| TER | VRSK | -0.71 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| MTSI | VRSK | -0.71 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| COHU | VRSK | -0.71 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| GIS | VIAV | -0.71 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| GIS | KEYS | -0.71 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| COHU | GIS | -0.72 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| ADT | NOW | -0.72 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| CAG | FORM | -0.73 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| FORM | GIS | -0.74 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| GIS | TTMI | -0.77 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 265 | AAT, ABCB, ABM, ADC, AGNC, AHR, AKR, ALGN, ALLE, ALLY, AMCR, AMH, AOS, ARE, ARR, ASB, ASO, ATR, AUB, AVY, AWI, AX, AXP, BALL, BANC, BANF, BANR, BBT, BC, BFS, BKU, BMI, BNL, BOH, BRX, BXMT, BXP, CASH, CATY, CBRE, CBSH, CBU, CCEP, CCK, CCS, CFFN, CFG, CFR, CHCO, CLX, CNS, COLB, COLM, CPF, CPT, CRH, CRI, CSL, CSR, CTRE, CUBE, CUBI, CURB, CUZ, CVBF, CVCO, CWK, DCOM, DEA, DECK, DEI, DFH, DHI, DOC, EBC, ECL, EFC, EGBN, ELS, EPR, EPRT, ESS, EWBC, EXP, EXR, FBK, FBNC, FBP, FBRT, FCF, FCPT, FFBC, FFIN, FHB, FHN, FIBK, FITB, FNB, FND, FRT, FULT, GBCI, GIII, GLPI, GRBK, GTY, HAFC, HBAN, HCSG, HD, HFWA, HIW, HNI, HOMB, HOPE, HR, HSIC, HTH, IBOC, IBP, INDB, INVH, IRT, IVT, JHX, JLL, KBH, KEY, KIM, KMB, KMX, KRC, KRG, KTB, LEN, LGIH, LKFN, LOW, LPX, LTC, LULU, LZB, MAA, MAC, MAS, MBC, MBIN, MCD, MD, MHK, MHO, MLKN, MLM, MMI, MRP, MTB, MTH, MZTI, NBHC, NBTB, NDAQ, NHI, NIC, NKE, NLY, NNN, NTST, NVR, NVST, NWBI, NX, O, OC, OFG, OHI, OMC, ONB, OZK, PATK, PB, PECO, PFBC, PFS, PHM, PII, PMT, PNC, PNFP, POOL, PPG, PRG, PRK, PSA, R, REG, REYN, RF, RH, RITM, RNST, RPM, SBCF, SBH, SBRA, SBSI, SBUX, SFBS, SFNC, SGI, SHW, SKT, SKY, SLG, SLGN, SMG, SPG, SSB, SSD, STBA, STWD, SUI, TFC, TFIN, THO, TMP, TOL, TREX, TRMK, TRST, TSCO, TTC, UA, UAA, UBSI, UCB, UDR, UE, UFPI, UMBF, UPBD, USB, VFC, VICI, VLY, VMC, VMRK, VNO, VTR, WABC, WAFD, WAL, WD, WDFC, WELL, WGO, WHR, WPC, WSBC, WSFS, WTFC, WWW, WY, XRAY, YETI, ZION |
| C02 | 224 | AA, AAMI, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AGX, AIT, ALAB, ALGM, ALSN, AMAT, AMD, AME, AMG, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ATI, AVAV, AVGO, AVT, AZZ, BDC, BE, BHE, BWA, BWXT, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, CR, CRS, CRWV, CSCO, CTS, CW, DAN, DCI, DDOG, DELL, DGII, DIOD, DLR, DNOW, DOCN, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EQIX, ESE, ESI, ETN, EXTR, FCX, FIX, FLEX, FLR, FLS, FN, FORM, GEV, GLW, GNRC, GTES, GVA, HLIT, HPE, HUBB, HWM, HXL, IBKR, ICHR, IESC, IEX, INTC, IPGP, IR, IRDM, IRM, ITT, JBL, JCI, KEYS, KGS, KLAC, KLIC, KN, KTOS, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, MARA, MCHP, MIR, MKSI, MLI, MOG.A, MP, MPWR, MRCY, MRVL, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NTAP, NTCT, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, P, PDFS, PENG, PH, PI, PLAB, PLTR, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SEI, SEIC, SITM, SLAB, SMCI, SMTC, SNDK, SNPS, SNX, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STX, SXI, TDY, TEL, TER, TKR, TLN, TPC, TSLA, TSM, TT, TTMI, TWLO, TXN, UCTT, URI, VECO, VIAV, VICR, VMI, VRT, VSAT, VSH, VST, WAB, WCC, WDC, WS, WSC, WT, WTS, WWD |
| C03 | 70 | ACN, ADBE, ADP, ADSK, AGYS, AJG, AON, APPF, BLKB, BOX, BR, BRO, CNXC, CPRT, CRM, CTSH, CXM, DBX, DOCS, DOCU, DXC, EEFT, EFOR, EFX, ERIE, EVTC, EXLS, EXPO, FA, FDS, G, GDDY, GWRE, HQY, HRB, HSTM, HUBS, ICE, INTU, IT, KFY, LZ, MA, MANH, MCO, MMS, MNST, MORN, MRSH, MSCI, PATH, PAYC, PAYX, PBI, PCTY, PEGA, QTWO, ROP, RYAN, SPGI, TRI, TRU, TYL, UPWK, V, VYX, WDAY, WEX, WLY, WTW |
| C04 | 66 | AAL, ALGT, ALK, AMP, APAM, APO, ARES, BAC, BEN, BLK, BNY, BX, C, CCL, CG, CRBG, CVNA, DAL, DASH, DAVE, EQH, EVR, FHI, FOUR, FOXF, FTV, GS, HLI, HLNE, IVZ, J, JBLU, JEF, JPM, JXN, KKR, LAZ, LNC, LUV, MC, MELI, MET, MS, NCLH, NTRS, PFG, PINS, PIPR, PJT, PRU, PTON, PYPL, RCL, RJF, SF, SOFI, STT, TOST, TROW, UAL, UBER, VCTR, VOYA, VRTS, WFC, XYZ |
| C05 | 52 | AM, APA, AR, BKR, CHRD, CNX, COP, CRC, CRGY, CRK, CVX, DTM, DVN, EOG, EQT, EXE, FANG, FTI, GPOR, HAL, HP, INSW, INVX, KMI, KNTK, LPG, MGY, MTDR, MUR, NE, NFG, NOG, NOV, OII, OKE, OVV, OXY, PR, PTEN, RES, RRC, SLB, SM, TALO, TDW, TRGP, VNOM, VTOL, WFRD, WHD, WMB, XOM |
| C06 | 46 | ACGL, ACI, AFG, AFL, AIG, AIZ, ALL, BF.B, BJ, CAG, CB, CHD, CINF, CL, COST, CPB, CWST, EG, FIZZ, GIS, HIG, HSY, KHC, KNSL, KO, KR, L, MDLZ, MKC, ORI, OTIS, PEP, PG, PGR, POST, PRI, RLI, RNR, RSG, SJM, STZ, THG, TRV, WM, WMT, WRB |
| C07 | 42 | AEE, AEP, AGO, ATO, AVA, AWK, AWR, CDP, CMS, CNP, CPK, CWT, D, DTE, DUK, ED, ES, ETR, EVRG, EXC, FE, IDA, JBGS, LNT, MSEX, NEE, NI, NJR, NWN, OGE, OGS, PEG, PNW, PPL, SO, SR, SRE, SWX, UTL, WEC, WTRG, XEL |
| C08 | 32 | ADNT, AGCO, ALV, APTV, AVNT, AXTA, BCC, CC, CNH, CSW, DCH, DE, EMN, FERG, FUL, GFF, GNTX, JOE, KAI, KNF, KWR, LEA, LNN, MMM, MTX, PCAR, PVH, SCL, SNA, SON, SWK, VGNT |
| C09 | 30 | AAPL, ABT, AHCO, BDX, CDW, CNM, CNMD, CON, COO, DUOL, EW, HCA, ICUI, ISRG, KD, LIVN, LMAT, MDT, MMSI, OMCL, PODD, RMD, STE, SYK, TFX, THC, UFPT, UHS, YOU, ZBH |
| C10 | 27 | BROS, CNXN, CVSA, EXPE, INVA, LOPE, LRN, MDU, NSIT, NWS, NWSA, PAHC, PBH, PLUS, PRDO, RELY, RL, ROAD, ROCK, SCSC, SHOO, STRA, TRIP, UTI, VCYT, WMS, ZTS |
| C11 | 27 | AIN, AIR, ALG, ASTE, ATMU, AYI, CALY, CARR, CXT, DOV, EPAC, ESAB, FELE, FSS, GE, HON, IDCC, IDXX, KMT, OSK, PHIN, SARO, TDG, TEX, USLM, VSEC, WOR |
| C12 | 19 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C13 | 18 | APLE, CHH, DRH, H, HLT, HST, LAMR, MAR, OUT, PEB, PK, PRSU, RHP, SHO, TNL, VAC, WH, XHR |
| C14 | 16 | BBY, BKNG, CARG, DIS, FOX, FOXA, IIPR, JKHY, LYFT, NFLX, NXST, SIRI, TKO, ULTA, WMG, YELP |
| C15 | 15 | ARCB, CHRW, HTLD, HUBG, JBHT, KNX, LSTR, MRTN, ODFL, RUSHA, SAIA, SNDR, WERN, XPO, ZWS |
| C16 | 13 | APP, COTY, CPAY, DLX, ENOV, HMN, IPAR, MSI, PRVA, RYN, USPH, VCEL, WU |
| C17 | 13 | ALB, CDE, CWEN, FSLR, GLD, HASI, HL, MOS, NEM, NXT, ORA, RGLD, RUN |
| C18 | 12 | AGNT, ALRM, AMN, AORT, ARLO, AXON, BL, GMED, HALO, KOP, TILE, ZD |
| C19 | 12 | ABBV, AMGN, BMRN, BMY, CI, GILD, INCY, JNJ, LLY, MRK, PFE, VRTX |
| C20 | 12 | EGP, FAST, GATX, GBX, GNL, GWW, ITW, PLD, RBA, STAG, TRN, TRNO |
| C21 | 11 | AMTM, ANF, DG, DKS, DLTR, EYE, FIVE, GO, KSS, OLLI, TGT |
| C22 | 11 | BCO, BSX, CSGP, DBD, GRMN, LII, NATL, OI, PEN, PSMT, WSO |
| C23 | 11 | AAP, AZO, DPZ, KDP, ORLY, PFGC, PZZA, SYY, USFD, VVV, YUM |
| C24 | 10 | CHE, DORM, EAT, ENSG, GEHC, HAYW, LCII, OSW, SMPL, WEN |
| C25 | 9 | BRC, CALX, CBT, DT, MSA, OTTR, SHC, SHOP, ZBRA |
| C26 | 9 | ACT, ESNT, FAF, FNF, GNW, MTG, NMIH, RDN, STC |
| C27 | 9 | BJRI, BOOT, CAKE, CAVA, CMG, DRI, SHAK, TXRH, WING |
| C28 | 9 | AEO, BBWI, BKE, BURL, GAP, M, ROST, TJX, URBN |
| C29 | 9 | APD, CSX, FDX, GXO, LIN, NSC, RDNT, UNP, UPS |
| C30 | 9 | AKAM, ATEN, CRWD, CVLT, MFP, OKTA, OSIS, PANW, QLYS |
| C31 | 8 | CACI, GD, HII, LHX, LMT, NOC, RTX, VVX |
| C32 | 8 | ABR, ADAM, CACC, RDDT, SKYW, SXT, TBBK, VRRM |
| C33 | 8 | ADT, CHDN, CROX, DFIN, FCN, GKOS, KMPR, TXT |
| C34 | 8 | FBIN, FTDR, JBTM, MGEE, MIDD, MWA, TPR, VNT |
| C35 | 8 | ANDE, CVS, FIS, IOSP, MCY, TRMB, UFCS, UNM |
| C36 | 8 | CVI, DAR, DINO, MPC, PARR, PBF, PSX, VLO |
| C37 | 7 | FIVN, GTM, IBM, NABL, RNG, TDC, VSTS |
| C38 | 7 | FLG, GL, LKQ, RGA, SLM, TR, VC |
| C39 | 7 | CYTK, KRYS, PTGX, ROIV, TGTX, VIR, XNCR |
| C40 | 7 | ABNB, ELAN, FG, KRMN, SLVM, STEP, TMDX |
| C41 | 6 | BRK.B, CAH, COR, GHC, MCK, SOLV |
| C42 | 6 | CHTR, CMCSA, T, TMUS, VSNT, VZ |
| C43 | 6 | ABG, AN, GPI, LAD, SAFE, SAH |
| C44 | 6 | FISV, GPK, JAZZ, NBIX, PTCT, ULS |
| C45 | 6 | EZPW, FCFS, FR, GGG, KALU, MSM |
| C46 | 5 | ALNY, FTNT, JBSS, NEU, NOW |
| C47 | 5 | BAH, KBR, LDOS, PSN, SAIC |
| C48 | 5 | CNO, FDXF, HE, HGV, SMP |
| C49 | 5 | CNC, CRVL, ELV, MOH, TSN |
| C50 | 5 | GOLF, IFF, INGR, OPLN, WLK |
| C51 | 5 | BYD, HOG, MCRI, PENN, RRR |
| C52 | 5 | AESI, EXPD, HRMY, KEX, TPL |
| C53 | 5 | FER, HWKN, ITRI, PNR, THRM |
| C54 | 5 | COIN, CRSR, HOOD, META, MSTR |
| C55 | 4 | BAX, NSP, SCI, SFM |
| C56 | 4 | EPAM, PGNY, PLMR, VRSK |
| C57 | 4 | DXCM, HRL, MATW, VSXY |
| C58 | 4 | EHC, MO, PM, UVV |
| C59 | 4 | LQDT, SNEX, UGI, WSM |
| C60 | 4 | GEF, IP, PKG, SW |
| C61 | 4 | DD, ENPH, SEDG, TNC |
| C62 | 4 | ARWR, HIMS, LIF, SRPT |
| C63 | 4 | AMR, BTU, CNR, HCC |
| C64 | 3 | AMZN, GOOG, GOOGL |
| C65 | 3 | FUN, PRKS, WRBY |
| C66 | 3 | ADMA, COLL, ECPG |
| C67 | 3 | AMSF, BFAM, EIG |
| C68 | 3 | GPN, REGN, VLTO |
| C69 | 3 | ADIG, CTVA, HWC |
| C70 | 3 | BFH, COF, SYF |
| C71 | 3 | GSHD, QNST, TRUP |
| C72 | 3 | CHYM, PLNT, SEZL |
| C73 | 3 | DGX, LH, WAY |
| C74 | 3 | AMT, CCI, SBAC |
| C75 | 3 | APOG, NXRT, OPCH |
| C76 | 3 | CTAS, SPSC, UNF |
| C77 | 3 | ASTH, DVA, STAA |
| C78 | 3 | PRGO, VTRS, WINA |
| C79 | 3 | CZR, LYV, SN |
| C80 | 3 | GEN, MGM, ROL |
| C81 | 3 | CHWY, FRPT, LW |
| C82 | 3 | F, GM, GPC |
| C83 | 3 | LVS, PPLI, WYNN |
| C84 | 3 | PTC, RXO, VYLR |
| C85 | 3 | CF, DOW, LYB |
| C86 | 3 | CELH, EL, ELF |
| C87 | 3 | AZTA, REZI, SONO |
| C88 | 3 | AMPH, AMRX, LGND |
| C89 | 3 | CE, CRUS, SWKS |
| C100 | 2 | ENR, UNFI |
| C101 | 2 | COCO, HAE |
| C102 | 2 | EBAY, ETSY |
| C103 | 2 | BTSG, EXEL |
| C104 | 2 | BCPC, REXR |
| C105 | 2 | RHI, SIGI |
| C106 | 2 | BGC, CLH |
| C107 | 2 | CCOI, SHEN |
| C108 | 2 | BA, XYL |
| C109 | 2 | CENT, CENTA |
| C110 | 2 | FLO, JJSF |
| C111 | 2 | ASH, MTN |
| C112 | 2 | MBGL, TTEK |
| C113 | 2 | CBOE, CME |
| C114 | 2 | BSY, VEEV |
| C115 | 2 | HAS, QDEL |
| C116 | 2 | DMC, EPC |
| C117 | 2 | IART, SIG |
| C118 | 2 | NWL, TDS |
| C119 | 2 | ADM, BG |
| C120 | 2 | CXW, GEO |
| C121 | 2 | AMC, SUPN |
| C122 | 2 | CNK, MSGK |
| C123 | 2 | MRNA, MSFT |
| C124 | 2 | NTNX, WST |
| C125 | 2 | BIIB, FFIV |
| C126 | 2 | HONA, OLED |
| C90 | 2 | HTO, POR |
| C91 | 2 | CASY, MUSA |
| C92 | 2 | FMC, MAN |
| C93 | 2 | ADUS, SPNT |
| C94 | 2 | EIX, PCG |
| C95 | 2 | ALHC, ENVA |
| C96 | 2 | HUM, UNH |
| C97 | 2 | ACIW, DLB |
| C98 | 2 | HCI, MAT |
| C99 | 2 | ACM, BILL |
| C127 | 1 | MPT |
| C128 | 1 | CHEF |
| C129 | 1 | NAVI |
| C130 | 1 | UNIT |
| C131 | 1 | PDD |
| C132 | 1 | ANIP |
| C133 | 1 | VRSN |
| C134 | 1 | COKE |
| C135 | 1 | TTWO |
| C136 | 1 | ACAD |
| C137 | 1 | LQDA |
| C138 | 1 | LNTH |
| C139 | 1 | LTH |
| C140 | 1 | MKTX |
| C141 | 1 | WKC |
| C142 | 1 | ACHC |
| C143 | 1 | LFST |
| C144 | 1 | GT |
| C145 | 1 | HZN |
| C146 | 1 | FICO |
| C147 | 1 | PAG |
| C148 | 1 | GME |
| C149 | 1 | LUMN |
| C150 | 1 | XPEL |
| C151 | 1 | WRLD |
| C152 | 1 | NYT |
| C153 | 1 | SCHW |
| C154 | 1 | CART |
| C155 | 1 | NPK |
| C156 | 1 | LAUR |
| C157 | 1 | INSP |
| C158 | 1 | MTCH |
| C159 | 1 | CAR |
| C160 | 1 | PPC |
| C161 | 1 | CALM |
| C162 | 1 | NHC |
| C163 | 1 | PRGS |
| C164 | 1 | CBRL |
| C165 | 1 | TNDM |
| C166 | 1 | HPQ |
| C167 | 1 | MATX |
| C168 | 1 | PAYO |
| C169 | 1 | SCHL |
| C170 | 1 | UTHR |
| C171 | 1 | REX |
| C172 | 1 | ALKS |
| C173 | 1 | RCUS |
| C174 | 1 | SPHR |
| C175 | 1 | SKYD |
| C176 | 1 | SAFT |
| C177 | 1 | BHF |
| C178 | 1 | TXNM |
| C179 | 1 | RSI |
| C180 | 1 | NSSC |
| C181 | 1 | VIRT |
| C182 | 1 | CORT |
| C183 | 1 | SABR |
| C184 | 1 | SYNA |
| C185 | 1 | OGN |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| PTC | OPCH | 1 | +0.91 | 59 | 60d_ending_2026-12-04 |
| RXO | OPCH | 1 | +0.82 | 59 | 60d_ending_2026-12-04 |
| EGBN | ADT | 5 | +0.81 | 55 | 60d_ending_2026-12-04 |
| ADT | VCYT | 5 | -0.81 | 55 | 60d_ending_2026-12-04 |
| OPCH | HAE | 2 | +0.81 | 58 | 60d_ending_2026-12-04 |
| ADT | ECPG | 5 | +0.80 | 55 | 60d_ending_2026-12-04 |
| PAG | EGBN | 5 | +0.79 | 55 | 60d_ending_2026-12-04 |
| VCYT | ADIG | 5 | +0.78 | 55 | 60d_ending_2026-12-04 |
| EGBN | CROX | 5 | +0.78 | 55 | 60d_ending_2026-12-04 |
| ADT | IDXX | 2 | +0.78 | 58 | 60d_ending_2026-12-04 |
| LIVN | VCYT | 1 | -0.78 | 59 | 60d_ending_2026-12-04 |
| IOSP | ECPG | 1 | -0.78 | 59 | 60d_ending_2026-12-04 |
| IOSP | VCYT | 1 | +0.77 | 59 | 60d_ending_2026-12-04 |
| ZWS | ADT | 1 | -0.76 | 59 | 60d_ending_2026-12-04 |
| EGBN | LKQ | 1 | -0.76 | 59 | 60d_ending_2026-12-04 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

437957 score(s) have a forward return.

| ticker | contributor | day | cohort | provisional | score | fwd_1d | fwd_1d_date | fwd_5d | fwd_5d_date |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -2.45% | 2023-06-20 | -2.28% | 2023-06-26 |
| AAPL | rahiakil-grokbot | 2023-06-16 | batch | True | -0.01 | +0.05% | 2023-06-20 | +0.19% | 2023-06-26 |
| ABBV | rahiakil-grokbot | 2023-06-16 | batch | True | -0.13 | -0.59% | 2023-06-20 | -2.66% | 2023-06-26 |
| ABNB | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -1.73% | 2023-06-20 | -4.31% | 2023-06-26 |
| ABT | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | +0.47% | 2023-06-20 | +2.18% | 2023-06-26 |
| ACGL | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -0.52% | 2023-06-20 | +0.08% | 2023-06-26 |
| ACN | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -0.67% | 2023-06-20 | -6.93% | 2023-06-26 |
| ADBE | rahiakil-grokbot | 2023-06-16 | batch | True | +0.08 | -1.88% | 2023-06-20 | -3.16% | 2023-06-26 |
| ADI | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -0.20% | 2023-06-20 | -1.07% | 2023-06-26 |
| ADM | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -1.85% | 2023-06-20 | -2.44% | 2023-06-26 |
| ADP | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -0.47% | 2023-06-20 | -2.61% | 2023-06-26 |
| ADSK | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -0.71% | 2023-06-20 | -5.96% | 2023-06-26 |
| AEE | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -1.43% | 2023-06-20 | -2.50% | 2023-06-26 |
| AEP | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -0.46% | 2023-06-20 | -1.35% | 2023-06-26 |
| AFL | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -2.35% | 2023-06-20 | -2.66% | 2023-06-26 |
| AIG | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -2.13% | 2023-06-20 | -2.84% | 2023-06-26 |
| AIZ | rahiakil-grokbot | 2023-06-16 | batch | True | +0.08 | -1.54% | 2023-06-20 | -3.86% | 2023-06-26 |
| AJG | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -1.00% | 2023-06-20 | -1.47% | 2023-06-26 |
| AKAM | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -0.90% | 2023-06-20 | -3.33% | 2023-06-26 |
| ALB | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | +1.78% | 2023-06-20 | -1.29% | 2023-06-26 |
| ALGN | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | +0.35% | 2023-06-20 | +0.35% | 2023-06-26 |
| ALL | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -2.30% | 2023-06-20 | -1.99% | 2023-06-26 |
| ALLE | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -0.18% | 2023-06-20 | -1.06% | 2023-06-26 |
| AMAT | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -0.30% | 2023-06-20 | +0.63% | 2023-06-26 |
| AMCR | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -1.55% | 2023-06-20 | -3.77% | 2023-06-26 |
| AMD | rahiakil-grokbot | 2023-06-16 | batch | True | +0.12 | -0.96% | 2023-06-20 | -10.47% | 2023-06-26 |
| AME | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -0.37% | 2023-06-20 | +0.94% | 2023-06-26 |
| AMGN | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -0.47% | 2023-06-20 | -2.15% | 2023-06-26 |
| AMP | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -0.88% | 2023-06-20 | -1.56% | 2023-06-26 |
| AMT | rahiakil-grokbot | 2023-06-16 | batch | True | +0.00 | -1.47% | 2023-06-20 | -2.47% | 2023-06-26 |

![Score against the next session](charts/forward_1d.png)

| contributor | cohort | provisional | calls | sign_aligned_1d | avg_fwd_1d | avg_score | hit_rate_1d |
| --- | --- | --- | --- | --- | --- | --- | --- |
| au-elena-fund | main | False | 5 | 3 | +0.81% | +0.47 | +60.00% |
| au-jordan-retail | main | False | 7 | 7 | +0.79% | +0.35 | +100.00% |
| au-leo-quant | main | False | 10 | 7 | +0.61% | +0.51 | +70.00% |
| au-marcus-fund | main | False | 8 | 6 | +1.13% | +0.31 | +75.00% |
| au-mira-retail | main | False | 5 | 4 | +1.63% | +0.51 | +80.00% |
| au-nina-advanced | main | False | 6 | 5 | +1.55% | +0.66 | +83.33% |
| au-owen-advanced | main | False | 4 | 2 | +0.53% | -0.08 | +50.00% |
| au-priya-quant | main | False | 9 | 6 | -0.12% | +0.57 | +66.67% |
| au-sam-regular | main | False | 6 | 5 | +1.09% | +0.23 | +83.33% |
| rahiakil-grokbot | batch | True | 6 | 0 | -1.87% | +0.27 | +0.00% |
| rahiakil-grokbot | main | False | 22042 | 1.13e+04 | +0.08% | +0.22 | +51.27% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

439018 usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.

| ticker | sector | contributor | day | score | session_return | fwd_1d | fwd_5d | provisional |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | Health Care | rahiakil-grokbot | 2023-06-20 | +0.00 | -2.45% | +0.14% | -0.95% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2023-06-20 | -0.05 | +0.05% | -0.57% | +1.65% | False |
| ABBV | Health Care | rahiakil-grokbot | 2023-06-20 | +0.00 | -0.59% | -0.70% | -3.79% | False |
| ABNB | Consumer Discretionary | rahiakil-grokbot | 2023-06-20 | -0.13 | -1.73% | +0.80% | +1.14% | False |
| ABT | Health Care | rahiakil-grokbot | 2023-06-20 | +0.00 | +0.47% | -0.42% | +1.02% | False |
| ACGL | Financials | rahiakil-grokbot | 2023-06-20 | +0.00 | -0.52% | +1.38% | +0.49% | False |
| ACN | Information Technology | rahiakil-grokbot | 2023-06-20 | +0.00 | -0.67% | -1.32% | -5.23% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2023-06-20 | +0.00 | -1.88% | -1.72% | +0.70% | False |
| ADI | Information Technology | rahiakil-grokbot | 2023-06-20 | +0.00 | -0.20% | -1.35% | +2.34% | False |
| ADM | Consumer Staples | rahiakil-grokbot | 2023-06-20 | +0.00 | -1.85% | -0.84% | -0.26% | False |
| ADP | Industrials | rahiakil-grokbot | 2023-06-20 | +0.00 | -0.47% | +0.13% | -2.12% | False |
| ADSK | Information Technology | rahiakil-grokbot | 2023-06-20 | +0.00 | -0.71% | -1.89% | -2.42% | False |
| AEE | Utilities | rahiakil-grokbot | 2023-06-20 | +0.00 | -1.43% | +0.39% | -0.35% | False |
| AEP | Utilities | rahiakil-grokbot | 2023-06-20 | +0.00 | -0.46% | +1.08% | -1.30% | False |
| AFL | Financials | rahiakil-grokbot | 2023-06-20 | +0.00 | -2.35% | -0.40% | +1.03% | False |
| AIG | Financials | rahiakil-grokbot | 2023-06-20 | +0.00 | -2.13% | +0.68% | +0.66% | False |
| AIZ | Financials | rahiakil-grokbot | 2023-06-20 | +0.00 | -1.54% | +1.49% | -3.42% | False |
| AJG | Financials | rahiakil-grokbot | 2023-06-20 | +0.00 | -1.00% | +0.63% | +0.24% | False |
| AKAM | Information Technology | rahiakil-grokbot | 2023-06-20 | +0.00 | -0.90% | -2.88% | -1.47% | False |
| ALB | Materials | rahiakil-grokbot | 2023-06-20 | +0.00 | +1.78% | -0.79% | -2.22% | False |
| ALGN | Health Care | rahiakil-grokbot | 2023-06-20 | +0.00 | +0.35% | -0.22% | +2.79% | False |
| ALL | Financials | rahiakil-grokbot | 2023-06-20 | +0.00 | -2.30% | -0.81% | +0.03% | False |
| ALLE | Industrials | rahiakil-grokbot | 2023-06-20 | +0.00 | -0.18% | +1.02% | +0.65% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2023-06-20 | +0.00 | -0.30% | -1.34% | +5.80% | False |
| AMCR | Materials | rahiakil-grokbot | 2023-06-20 | +0.00 | -1.55% | -0.39% | -1.18% | False |
| AMD | Information Technology | rahiakil-grokbot | 2023-06-20 | +0.00 | -0.96% | -5.73% | -7.18% | False |
| AME | Industrials | rahiakil-grokbot | 2023-06-20 | +0.00 | -0.37% | +0.79% | +2.73% | False |
| AMGN | Health Care | rahiakil-grokbot | 2023-06-20 | +0.00 | -0.47% | -0.68% | -2.62% | False |
| AMP | Financials | rahiakil-grokbot | 2023-06-20 | +0.00 | -0.88% | -0.26% | +1.24% | False |
| AMT | Real Estate | rahiakil-grokbot | 2023-06-20 | +0.00 | -1.47% | -0.37% | -1.23% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2023-06-20 | +0.17 | +0.23% | -0.76% | +2.70% | False |
| ANET | Information Technology | rahiakil-grokbot | 2023-06-20 | +0.00 | -2.09% | -1.94% | +1.06% | False |
| AON | Financials | rahiakil-grokbot | 2023-06-20 | +0.00 | -0.13% | +0.27% | +1.43% | False |
| AOS | Industrials | rahiakil-grokbot | 2023-06-20 | +0.00 | -1.28% | -0.34% | +3.11% | False |
| APA | Energy | rahiakil-grokbot | 2023-06-20 | +0.00 | -2.56% | +2.12% | -2.21% | False |
| APD | Materials | rahiakil-grokbot | 2023-06-20 | +0.00 | -1.32% | -0.06% | +0.73% | False |
| APH | Information Technology | rahiakil-grokbot | 2023-06-20 | +0.00 | -1.34% | +0.39% | +1.47% | False |
| APO | Financials | rahiakil-grokbot | 2023-06-20 | +0.00 | -0.88% | +0.01% | -2.15% | False |
| APP | Communication Services | rahiakil-grokbot | 2023-06-20 | +0.00 | -1.63% | -0.98% | +10.43% | False |
| APTV | Consumer Discretionary | rahiakil-grokbot | 2023-06-20 | +0.00 | -1.26% | -0.39% | +0.38% | False |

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
| no_session_bar | 1549 |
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
| market_source | stooq | Stooq request failed (URLError: <urlopen error timed out>). | https://stooq.com/q/d/l/?s=spy.us&i=d |
| no_session_bar | AAPL 2026-11-26 | The report date is not a trading session in the fetched bars, so the next-session and 5-session returns were left empty. | yahoo_chart_v8 |

2533 further issue row(s) are in the graph and in `ingest_log.json`.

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
