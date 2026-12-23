# Agents Unite graph report

Generated 2026-12-23 14:44 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | ba9e3ece1d3c |

Price window requested: 2021-06-17 to 2026-12-24. Yahoo chart bars loaded for 1513 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **NaT**.

## Analysis notes

- Stored 128047 of 1131760 eligible correlation pairs. Pairs with absolute rho below 0.50 are omitted, except the 15 highest and 10 lowest. The median uses every eligible pair. Clusters use the full matrix.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 632461 |
| Batch cohort (open batch/ ref) | 0 |
| Main cohort | 632461 |
| Provisional (not on main) | 0 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 632455 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 1596 | 632461 |

## Batch sentiment

No usable batch sentiment rows for the focus session.

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

No theme hits on the focus session.

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Financials | Industrials | Regulation | 2022-01-05 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-01-05 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-01-05 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-01-05 | 2026-12-07 | 6460 |
| Financials | Industrials | Regulation | 2022-01-05 | 2026-12-08 | 6460 |
| Financials | Industrials | Regulation | 2022-01-05 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-01-05 | 2026-12-18 | 6460 |
| Financials | Industrials | Regulation | 2022-01-05 | 2026-12-21 | 6460 |
| Financials | Industrials | Regulation | 2022-02-15 | 2026-12-21 | 6460 |
| Financials | Industrials | Regulation | 2022-02-25 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-02-25 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-02-25 | 2026-12-07 | 6460 |
| Financials | Industrials | Regulation | 2022-02-25 | 2026-12-08 | 6460 |
| Financials | Industrials | Regulation | 2022-02-25 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-02-25 | 2026-12-10 | 6460 |
| Financials | Industrials | Regulation | 2022-02-25 | 2026-12-11 | 6460 |
| Financials | Industrials | Regulation | 2022-02-25 | 2026-12-17 | 6460 |
| Financials | Industrials | Regulation | 2022-02-25 | 2026-12-18 | 6460 |
| Financials | Industrials | Regulation | 2022-02-25 | 2026-12-21 | 6460 |
| Financials | Industrials | Regulation | 2022-05-02 | 2026-12-11 | 6460 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

No co-mentions on the focus session.

## Return correlation and lead/lag

Window `60d_ending_2026-12-23` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.23. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.
Stored correlation edges: 128047 of 1131760 eligible pairs. Absolute rho below 0.50 is omitted, except the 15 highest and the 10 lowest. The median uses every eligible pair, and clusters use the full matrix.

SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.

### Highest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GOOG | GOOGL | +1.00 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| CRBG | EQH | +0.99 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| FOX | FOXA | +0.99 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| UA | UAA | +0.99 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| AWK | WTRG | +0.99 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| STX | WDC | +0.98 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| BCO | NATL | +0.98 | 59 | 60d_ending_2026-12-23 | pearson_adj_close |
| NWS | NWSA | +0.98 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| D | NEE | +0.98 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| CENT | CENTA | +0.97 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| ACLS | VECO | +0.97 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| MA | V | +0.96 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| AMAT | LRCX | +0.96 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| ARW | AVT | +0.96 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| AMAT | KLAC | +0.96 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| ADT | SFM | -0.69 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| AWK | TTMI | -0.69 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| COHU | VRSK | -0.69 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| TTMI | WTRG | -0.69 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| GIS | TTMI | -0.70 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| ADMA | VCYT | -0.71 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| FORM | GIS | -0.72 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| ADT | NOW | -0.72 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| EPAM | VCYT | -0.72 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |
| ECPG | VCYT | -0.73 | 60 | 60d_ending_2026-12-23 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 321 | AAT, ABCB, ABM, ADC, AHR, AIZ, AKR, ALGN, ALLE, AMCR, AMH, AMP, AOS, APAM, APO, ARE, ARES, ASB, ASO, ATR, AUB, AVY, AWI, AX, BAC, BALL, BANC, BANF, BANR, BBT, BC, BCC, BCO, BFS, BKU, BLK, BMI, BNL, BNY, BOH, BRX, BX, BXP, C, CAKE, CASH, CATY, CBRE, CBSH, CBU, CCK, CCS, CFFN, CFG, CFR, CG, CHCO, CHYM, CNM, CNS, COLB, COLM, CPF, CPK, CPT, CRH, CRI, CSL, CSR, CSX, CTRE, CUBE, CUBI, CURB, CUZ, CVBF, CVCO, CWK, DCOM, DEA, DECK, DEI, DFH, DG, DHI, DLTR, DOC, DRI, EBAY, EBC, ECL, EGBN, ELS, EPR, EPRT, ESS, EVR, EVTC, EWBC, EXP, EXR, FBIN, FBK, FBNC, FBP, FCF, FCPT, FFBC, FFIN, FHB, FHI, FHN, FIBK, FITB, FNB, FND, FOUR, FRPT, FRT, FTDR, FULT, GBCI, GIII, GLPI, GNL, GPC, GRBK, GTY, HAFC, HCSG, HD, HFWA, HIW, HLI, HLNE, HOG, HOMB, HOPE, HR, HSIC, HTH, IBOC, IBP, INDB, INVH, IRT, ITW, IVT, JEF, JHX, JLL, JOE, JPM, KBH, KDP, KEY, KIM, KKR, KNF, KRC, KRG, KTB, LAZ, LEN, LGIH, LKFN, LOW, LPX, LTC, LULU, LZB, MA, MAA, MAC, MAS, MBC, MBIN, MC, MCD, MCO, MD, MHK, MHO, MLM, MMM, MRP, MSCI, MTB, MTH, MZTI, NATL, NBHC, NBTB, NDAQ, NHI, NIC, NNN, NSC, NTRS, NTST, NVR, NVST, NWBI, NX, NXRT, O, OC, OFG, OHI, OMC, ONB, OTIS, OZK, PATK, PB, PECO, PFBC, PFGC, PFS, PHM, PII, PIPR, PJT, PKG, PNC, PNFP, POOL, PPG, PRG, PRK, PSA, PYPL, PZZA, R, REG, REYN, RF, RJF, RNST, RPM, SBCF, SBH, SBRA, SBSI, SBUX, SF, SFBS, SFNC, SGI, SHW, SKT, SKY, SLG, SLGN, SMG, SON, SPG, SPGI, SSB, SSD, STBA, STT, SUI, SW, SWK, TFC, TFIN, TGT, THO, TMP, TOL, TOST, TREX, TRMK, TROW, TRST, TSCO, TTC, TXRH, UA, UAA, UBER, UBSI, UCB, UDR, UE, UFPI, ULTA, UMBF, UNP, USB, USFD, V, VFC, VICI, VLY, VMC, VMRK, VNO, VRTS, VTR, WABC, WAFD, WAL, WD, WDFC, WELL, WFC, WGO, WHR, WPC, WSBC, WSFS, WTFC, WWW, WY, XRAY, XYZ, YETI, YUM, ZION |
| C02 | 248 | AA, AAMI, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AESI, AGX, AIT, AKAM, ALAB, ALGM, ALSN, AMAT, AMD, AME, AMG, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ASTE, ATEN, ATI, AVGO, AVT, AZZ, BDC, BE, BEN, BHE, BWA, BWXT, CARR, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, CNXN, COHR, COHU, COIN, CR, CRS, CRSR, CRWV, CSCO, CTS, CW, DAN, DCI, DDOG, DELL, DGII, DIOD, DLR, DNOW, DOCN, DOV, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EQIX, ESE, ESI, ETN, EXTR, FCX, FELE, FIX, FLEX, FLR, FLS, FN, FORM, FSS, GEV, GLW, GNRC, GS, GTES, GVA, HLIT, HOOD, HPE, HUBB, HWM, IBKR, ICHR, IDCC, IESC, IEX, INTC, IPGP, IR, IRM, ITT, IVZ, IWM, JBL, JCI, KEX, KEYS, KGS, KLAC, KLIC, KMT, KN, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, LUMN, MARA, MCHP, MFP, MIR, MKSI, MLI, MOG.A, MPWR, MRCY, MRVL, MS, MSTR, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NSIT, NTAP, NTCT, NTNX, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, OSK, P, PDFS, PENG, PH, PI, PLTR, PLUS, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SCSC, SEI, SITM, SMCI, SMTC, SNDK, SNPS, SNX, SOFI, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STX, SXI, TDY, TEL, TER, TEX, TKR, TLN, TPC, TSLA, TSM, TT, TTMI, TWLO, TXN, UCTT, URI, VCTR, VECO, VIAV, VICR, VMI, VRT, VSAT, VSH, VST, VSTS, WAB, WCC, WDC, WS, WSC, WT, WTS, WWD |
| C03 | 81 | ACGL, ACI, AEE, AFG, AFL, AIG, ALL, ATO, AVA, AWK, BF.B, BJ, BRK.B, CAG, CB, CCEP, CHD, CINF, CL, CMS, COST, CPB, CSGP, CWST, D, DTE, DUK, ED, EG, EHC, ES, ETR, EVRG, EXC, FE, GIS, HIG, HSY, IDA, KHC, KMB, KMPR, KNSL, KO, KR, L, LNT, MDLZ, MGEE, MKC, MO, NEE, NI, NJR, NWN, OGE, OGS, ORI, PEG, PEP, PG, PGR, POR, POST, PPL, RLI, RNR, RSG, SJM, SO, SR, STZ, THG, TRV, UTL, WEC, WM, WMT, WRB, WTRG, XEL |
| C04 | 57 | ADNT, AGCO, AIN, ALG, ALV, APD, APTV, ARCB, AVNT, AXTA, AYI, CC, CHRW, CNH, CRUS, CSW, DCH, DE, EMN, EPAC, FAST, FDX, FERG, FUL, GATX, GBX, GFF, GNTX, GWW, GXO, HON, HTLD, HUBG, JBHT, KAI, KNX, KWR, LEA, LIN, LNN, MRTN, MTX, MWA, ODFL, PCAR, PHIN, SAFT, SAIA, SEIC, SNA, SNDR, TRN, UPS, VC, VGNT, WERN, XPO |
| C05 | 52 | AM, APA, AR, BKR, CHRD, CNX, COP, CRC, CRGY, CRK, CVX, DTM, DVN, EOG, EQT, EXE, FANG, FTI, GPOR, HAL, HP, INSW, INVX, KMI, KNTK, LPG, MGY, MTDR, MUR, NE, NFG, NOG, NOV, OII, OKE, OVV, OXY, PR, PTEN, RES, RRC, SLB, SM, TALO, TDW, TRGP, VNOM, VTOL, WFRD, WHD, WMB, XOM |
| C06 | 43 | ACN, ADP, ADSK, AGYS, AJG, AON, APPF, BLKB, BR, BRO, BSY, CHTR, CMCSA, CME, CNXC, CTSH, EEFT, EFX, ERIE, EXLS, EXPO, FDS, G, GDDY, ICE, INTU, IT, KFY, MANH, MORN, MRSH, PAYX, PCTY, QTWO, ROP, RYAN, TRI, TRU, TYL, UPWK, VRSK, VYX, WTW |
| C07 | 35 | AAL, AIR, ALGT, ALK, ATMU, CALY, CAVA, CCL, CHH, CVNA, CXT, DAL, DASH, ELAN, ESAB, FOXF, GE, H, HLT, JBLU, LUV, MAR, NCLH, OSIS, PTON, RCL, SARO, SN, STEP, TDG, TNL, UAL, USLM, VSEC, WH |
| C08 | 28 | ABT, AHCO, BBY, BDX, CDW, CNMD, CON, COO, DGX, DUOL, EW, GEHC, HCA, ICUI, ISRG, KD, LIVN, LMAT, MMSI, OMCL, STE, SYK, TFX, THC, UFPT, UHS, YOU, ZBH |
| C09 | 21 | BROS, CVSA, DAVE, EXPE, INVA, LOPE, MELI, NWS, NWSA, PAHC, PBH, PRDO, RELY, ROAD, ROCK, SHOO, STRA, TRIP, VCYT, WMS, ZTS |
| C10 | 19 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C11 | 19 | AEP, CNO, CNP, CRBG, EQH, GL, HBAN, JXN, LNC, MDU, MET, PFG, PNW, PRI, PRU, RGA, SRE, SWX, VOYA |
| C12 | 14 | BCPC, BKNG, CARG, DIS, FOX, FOXA, IIPR, LYV, NFLX, PPLI, SIRI, TKO, WMG, YELP |
| C13 | 13 | ADMA, APP, COTY, DLX, ECPG, ENOV, EPAM, HMN, IPAR, RYN, SEZL, USPH, VCEL |
| C14 | 13 | ADBE, BOX, CRM, CXM, DBX, DOCU, FIVN, GWRE, HUBS, PATH, PEGA, RNG, WDAY |
| C15 | 13 | AEO, ALRM, BBWI, BKE, BURL, FIVE, GAP, M, PVH, RL, ROST, TJX, URBN |
| C16 | 12 | ABBV, AMGN, BMRN, BMY, CI, GILD, INCY, JNJ, LLY, MRK, PFE, VRTX |
| C17 | 12 | AMN, AORT, ARLO, AXON, BL, DKNG, GMED, HALO, INGR, KOP, TILE, ZD |
| C18 | 12 | BJRI, CBRL, CHE, DORM, EAT, ENSG, FTV, HAYW, LCII, LH, OSW, SCL |
| C19 | 10 | CALX, CBT, DT, MSA, MTCH, OTTR, SHC, SHOP, SYY, ZBRA |
| C20 | 10 | ADT, BOOT, CHDN, CROX, DFIN, FCN, GEN, GKOS, TXT, UPBD |
| C21 | 10 | ADAM, AGNC, ARR, BXMT, EFC, FBRT, NLY, PMT, RITM, STWD |
| C22 | 9 | ANDE, CVI, DAR, DINO, MPC, PARR, PBF, PSX, VLO |
| C23 | 9 | BTU, CVS, FIS, IOSP, MCY, TPL, TRMB, UFCS, UNM |
| C24 | 9 | BFAM, CACC, HPQ, LAUR, RDDT, RMD, SKYW, SXT, TBBK |
| C25 | 9 | ACT, ESNT, FAF, FNF, GNW, MTG, NMIH, RDN, STC |
| C26 | 9 | BSX, DBD, GRMN, LII, LSTR, PEN, RUSHA, WSO, ZWS |
| C27 | 9 | APLE, DRH, HST, J, PEB, PK, RHP, SHO, XHR |
| C28 | 8 | CACI, GD, HII, LHX, LMT, NOC, RTX, VVX |
| C29 | 8 | CRWD, CVLT, FFIV, FTNT, NABL, OKTA, PANW, QLYS |
| C30 | 8 | EZPW, FCFS, FR, GGG, HXL, KALU, META, MSM |
| C31 | 8 | ABG, AN, F, GM, GPI, LAD, SAFE, SAH |
| C32 | 8 | BYD, CZR, LVS, MCRI, MGM, PENN, RRR, WYNN |
| C33 | 7 | ALB, CDE, GLD, HL, MOS, NEM, RGLD |
| C34 | 7 | CWEN, ENPH, FSLR, HASI, NXT, RUN, SEDG |
| C35 | 7 | ASTH, CNC, ELV, HUM, MOH, RDNT, UNH |
| C36 | 7 | BAH, BIIB, IBM, KBR, LDOS, PSN, SAIC |
| C37 | 7 | DXC, EFOR, HQY, NSP, PBI, VEEV, WAY |
| C38 | 7 | CYTK, JAZZ, KRYS, PTGX, RCUS, SRPT, TGTX |
| C39 | 7 | AAP, AZO, CRVL, JKHY, LYFT, OI, ORLY |
| C40 | 7 | CDP, EGP, PLD, RBA, REXR, STAG, TRNO |
| C41 | 6 | ALNY, BAX, JBSS, NOW, SCI, SFM |
| C42 | 6 | ABNB, FG, MIDD, SLVM, TMDX, VNT |
| C43 | 6 | LAMR, LQDT, OUT, SNEX, UGI, WSM |
| C44 | 6 | AMTM, ANF, DKS, IP, KSS, NKE |
| C45 | 5 | FER, HWKN, ITRI, PNR, THRM |
| C46 | 5 | DD, NBIX, PTCT, TNC, ULS |
| C47 | 5 | AVAV, KRMN, KTOS, PRSU, VAC |
| C48 | 5 | FDXF, GPN, HGV, SMP, VLTO |
| C49 | 5 | HCI, HSTM, LZ, PAYC, SPSC |
| C50 | 5 | ALLY, AXP, BFH, COF, SYF |
| C51 | 5 | CAH, COR, GO, MCK, NHC |
| C52 | 5 | GOLF, HNI, IFF, OPLN, WLK |
| C53 | 4 | CE, CF, DOW, LYB |
| C54 | 4 | AMR, CNR, HCC, MP |
| C55 | 4 | CPAY, PLMR, WEX, WU |
| C56 | 4 | AWR, CWT, HTO, MSEX |
| C57 | 4 | CPRT, DXCM, HRL, VSXY |
| C58 | 4 | BA, CTAS, UNF, XYL |
| C59 | 4 | FLG, LKQ, SMPL, TR |
| C60 | 4 | DOCS, ETSY, GTM, PINS |
| C61 | 3 | AMZN, GOOG, GOOGL |
| C62 | 3 | AZTA, REZI, SONO |
| C63 | 3 | ALKS, CCOI, WOR |
| C64 | 3 | AMPH, AMRX, LGND |
| C65 | 3 | HONA, OLED, VIRT |
| C66 | 3 | PTC, RXO, VYLR |
| C67 | 3 | FUN, PRKS, WRBY |
| C68 | 3 | ANIP, SUPN, VRSN |
| C69 | 3 | BTSG, EXEL, REGN |
| C70 | 3 | T, TMUS, VZ |
| C71 | 3 | GSHD, QNST, TRUP |
| C72 | 3 | AMT, CCI, SBAC |
| C73 | 3 | ACM, BILL, ENR |
| C74 | 3 | CART, RHI, SIGI |
| C75 | 3 | ADIG, CTVA, HWC |
| C76 | 3 | APOG, LW, OPCH |
| C77 | 3 | CORT, ENVA, SLM |
| C78 | 3 | ROIV, VIR, XNCR |
| C79 | 3 | CELH, EL, ELF |
| C80 | 3 | AAPL, MSFT, SCHW |
| C81 | 3 | CENT, CENTA, MDT |
| C82 | 3 | EYE, MBGL, TTEK |
| C83 | 3 | AGO, GHC, JBGS |
| C84 | 3 | CMG, OLLI, TPR |
| C85 | 3 | AGNT, MMI, NAVI |
| C86 | 3 | FISV, GPK, ROL |
| C87 | 3 | HE, KMX, WINA |
| C88 | 3 | IDXX, JBTM, SOLV |
| C100 | 2 | CASY, MUSA |
| C101 | 2 | COKE, COLL |
| C102 | 2 | MSI, UVV |
| C103 | 2 | ACHC, PGNY |
| C104 | 2 | EIX, PCG |
| C105 | 2 | FMC, MAN |
| C106 | 2 | PPC, TSN |
| C107 | 2 | UNFI, WLY |
| C108 | 2 | RH, TDC |
| C109 | 2 | FIZZ, GME |
| C110 | 2 | ACIW, DLB |
| C111 | 2 | AMSF, EIG |
| C112 | 2 | ABR, VRRM |
| C113 | 2 | SHAK, WING |
| C114 | 2 | SHEN, UTI |
| C115 | 2 | FA, MLKN |
| C116 | 2 | ASH, MTN |
| C117 | 2 | CALM, JJSF |
| C118 | 2 | PODD, TNDM |
| C119 | 2 | ADUS, SPNT |
| C120 | 2 | MNST, PM |
| C121 | 2 | HRB, MMS |
| C122 | 2 | GEF, NPK |
| C123 | 2 | CAR, VVV |
| C124 | 2 | NXST, VSNT |
| C125 | 2 | IART, SIG |
| C126 | 2 | CLX, EPC |
| C127 | 2 | NWL, TDS |
| C128 | 2 | BGC, PSMT |
| C89 | 2 | ADM, BG |
| C90 | 2 | AMC, SKYD |
| C91 | 2 | STAA, TXNM |
| C92 | 2 | HIMS, LIF |
| C93 | 2 | CXW, GEO |
| C94 | 2 | PRGO, VTRS |
| C95 | 2 | MRNA, MSGK |
| C96 | 2 | ORA, PLAB |
| C97 | 2 | CLH, NEU |
| C98 | 2 | ACAD, ARWR |
| C99 | 2 | PRGS, SCHL |
| C129 | 1 | PAYO |
| C130 | 1 | MPT |
| C131 | 1 | CHEF |
| C132 | 1 | MATW |
| C133 | 1 | SLAB |
| C134 | 1 | ALHC |
| C135 | 1 | RSI |
| C136 | 1 | REX |
| C137 | 1 | EXPD |
| C138 | 1 | MATX |
| C139 | 1 | LNTH |
| C140 | 1 | QDEL |
| C141 | 1 | WST |
| C142 | 1 | HRMY |
| C143 | 1 | NSSC |
| C144 | 1 | SWKS |
| C145 | 1 | SYNA |
| C146 | 1 | UNIT |
| C147 | 1 | SPHR |
| C148 | 1 | CBOE |
| C149 | 1 | PLNT |
| C150 | 1 | PDD |
| C151 | 1 | PRVA |
| C152 | 1 | FICO |
| C153 | 1 | MAT |
| C154 | 1 | PAG |
| C155 | 1 | COCO |
| C156 | 1 | HAE |
| C157 | 1 | WKC |
| C158 | 1 | BHF |
| C159 | 1 | DVA |
| C160 | 1 | DMC |
| C161 | 1 | CHWY |
| C162 | 1 | CNK |
| C163 | 1 | BRC |
| C164 | 1 | LFST |
| C165 | 1 | LRN |
| C166 | 1 | UTHR |
| C167 | 1 | NYT |
| C168 | 1 | WRLD |
| C169 | 1 | LTH |
| C170 | 1 | SABR |
| C171 | 1 | FLO |
| C172 | 1 | TTWO |
| C173 | 1 | HZN |
| C174 | 1 | HAS |
| C175 | 1 | LQDA |
| C176 | 1 | DPZ |
| C177 | 1 | XPEL |
| C178 | 1 | WEN |
| C179 | 1 | GT |
| C180 | 1 | INSP |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| PTC | OPCH | 1 | +0.98 | 59 | 60d_ending_2026-12-23 |
| SYNA | OPCH | 2 | +0.94 | 58 | 60d_ending_2026-12-23 |
| SYNA | PTC | 1 | +0.89 | 59 | 60d_ending_2026-12-23 |
| SYNA | RXO | 1 | +0.88 | 59 | 60d_ending_2026-12-23 |
| RXO | OPCH | 1 | +0.86 | 59 | 60d_ending_2026-12-23 |
| ADT | VCYT | 5 | -0.83 | 55 | 60d_ending_2026-12-23 |
| ADT | ECPG | 5 | +0.82 | 55 | 60d_ending_2026-12-23 |
| EGBN | ADT | 5 | +0.81 | 55 | 60d_ending_2026-12-23 |
| LIVN | VCYT | 1 | -0.80 | 59 | 60d_ending_2026-12-23 |
| ADT | IDXX | 2 | +0.79 | 58 | 60d_ending_2026-12-23 |
| OPCH | HAE | 2 | +0.79 | 58 | 60d_ending_2026-12-23 |
| ADT | ADMA | 5 | +0.78 | 55 | 60d_ending_2026-12-23 |
| PAG | EGBN | 5 | +0.78 | 55 | 60d_ending_2026-12-23 |
| LQDA | SYNA | 2 | -0.76 | 58 | 60d_ending_2026-12-23 |
| HAE | PAG | 5 | +0.76 | 54 | 60d_ending_2026-12-23 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

630785 score(s) have a forward return.

| ticker | contributor | day | cohort | provisional | score | fwd_1d | fwd_1d_date | fwd_5d | fwd_5d_date |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | -3.38% | 2022-01-04 | -7.23% | 2022-01-10 |
| AAPL | rahiakil-grokbot | 2022-01-03 | main | False | +0.04 | -1.27% | 2022-01-04 | -5.40% | 2022-01-10 |
| ABBV | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | -0.19% | 2022-01-04 | +0.72% | 2022-01-10 |
| ABNB | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | -1.09% | 2022-01-04 | -6.93% | 2022-01-10 |
| ABT | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | -2.35% | 2022-01-04 | -2.72% | 2022-01-10 |
| ACGL | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | +1.30% | 2022-01-04 | +3.30% | 2022-01-10 |
| ACN | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | -0.71% | 2022-01-04 | -8.40% | 2022-01-10 |
| ADBE | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | -1.84% | 2022-01-04 | -6.83% | 2022-01-10 |
| ADI | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | -0.90% | 2022-01-04 | -3.81% | 2022-01-10 |
| ADM | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | +1.86% | 2022-01-04 | +3.00% | 2022-01-10 |
| ADP | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | +0.47% | 2022-01-04 | -4.56% | 2022-01-10 |
| ADSK | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | -1.95% | 2022-01-04 | -7.52% | 2022-01-10 |
| AEE | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | -0.53% | 2022-01-04 | -1.21% | 2022-01-10 |
| AEP | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | +0.05% | 2022-01-04 | +2.13% | 2022-01-10 |
| AFL | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | +3.28% | 2022-01-04 | +7.96% | 2022-01-10 |
| AIG | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | +2.81% | 2022-01-04 | +7.00% | 2022-01-10 |
| AIZ | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | +0.94% | 2022-01-04 | +0.05% | 2022-01-10 |
| AJG | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | +0.43% | 2022-01-04 | -2.57% | 2022-01-10 |
| AKAM | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | -0.48% | 2022-01-04 | -4.14% | 2022-01-10 |
| ALB | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | +2.50% | 2022-01-04 | -4.10% | 2022-01-10 |
| ALGN | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | -3.79% | 2022-01-04 | -15.30% | 2022-01-10 |
| ALL | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | +2.42% | 2022-01-04 | +4.46% | 2022-01-10 |
| ALLE | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | +2.35% | 2022-01-04 | -3.30% | 2022-01-10 |
| AMAT | rahiakil-grokbot | 2022-01-03 | main | False | +0.04 | -0.98% | 2022-01-04 | -6.47% | 2022-01-10 |
| AMCR | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | +1.60% | 2022-01-04 | +2.27% | 2022-01-10 |
| AMD | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | -3.87% | 2022-01-04 | -12.14% | 2022-01-10 |
| AME | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | +1.68% | 2022-01-04 | -2.39% | 2022-01-10 |
| AMGN | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | +0.51% | 2022-01-04 | +1.62% | 2022-01-10 |
| AMP | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | +4.54% | 2022-01-04 | +4.73% | 2022-01-10 |
| AMT | rahiakil-grokbot | 2022-01-03 | main | False | +0.00 | -1.26% | 2022-01-04 | -7.67% | 2022-01-10 |

![Score against the next session](charts/forward_1d.png)

| contributor | cohort | provisional | calls | sign_aligned_1d | avg_fwd_1d | avg_score | hit_rate_1d |
| --- | --- | --- | --- | --- | --- | --- | --- |
| au-elena-fund | main | False | 12 | 3 | -0.65% | +0.41 | +25.00% |
| au-jordan-retail | main | False | 19 | 14 | +0.39% | +0.20 | +73.68% |
| au-leo-quant | main | False | 21 | 15 | -0.29% | +0.16 | +71.43% |
| au-marcus-fund | main | False | 14 | 11 | +0.87% | +0.11 | +78.57% |
| au-mira-retail | main | False | 10 | 6 | -0.05% | +0.29 | +60.00% |
| au-nina-advanced | main | False | 17 | 11 | -0.74% | +0.07 | +64.71% |
| au-owen-advanced | main | False | 15 | 6 | -0.24% | +0.15 | +40.00% |
| au-priya-quant | main | False | 19 | 12 | -0.75% | +0.11 | +63.16% |
| au-sam-regular | main | False | 16 | 11 | +0.26% | +0.18 | +68.75% |
| rahiakil-grokbot | main | False | 27202 | 1.367e+04 | -0.01% | +0.22 | +50.25% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

632455 usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.

| ticker | sector | contributor | day | score | session_return | fwd_1d | fwd_5d | provisional |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | Health Care | rahiakil-grokbot | 2022-01-03 | +0.00 | -1.86% | -3.38% | -7.23% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2022-01-03 | +0.04 | +2.50% | -1.27% | -5.40% | False |
| ABBV | Health Care | rahiakil-grokbot | 2022-01-03 | +0.00 | +0.01% | -0.19% | +0.72% | False |
| ABNB | Consumer Discretionary | rahiakil-grokbot | 2022-01-03 | +0.00 | +3.72% | -1.09% | -6.93% | False |
| ABT | Health Care | rahiakil-grokbot | 2022-01-03 | +0.00 | -1.21% | -2.35% | -2.72% | False |
| ACGL | Financials | rahiakil-grokbot | 2022-01-03 | +0.00 | +0.22% | +1.30% | +3.30% | False |
| ACN | Information Technology | rahiakil-grokbot | 2022-01-03 | +0.00 | -1.77% | -0.71% | -8.40% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2022-01-03 | +0.00 | -0.47% | -1.84% | -6.83% | False |
| ADI | Information Technology | rahiakil-grokbot | 2022-01-03 | +0.00 | +0.79% | -0.90% | -3.81% | False |
| ADM | Consumer Staples | rahiakil-grokbot | 2022-01-03 | +0.00 | +0.44% | +1.86% | +3.00% | False |
| ADP | Industrials | rahiakil-grokbot | 2022-01-03 | +0.00 | -1.04% | +0.47% | -4.56% | False |
| ADSK | Information Technology | rahiakil-grokbot | 2022-01-03 | +0.00 | +0.90% | -1.95% | -7.52% | False |
| AEE | Utilities | rahiakil-grokbot | 2022-01-03 | +0.00 | -0.48% | -0.53% | -1.21% | False |
| AEP | Utilities | rahiakil-grokbot | 2022-01-03 | +0.00 | -0.40% | +0.05% | +2.13% | False |
| AFL | Financials | rahiakil-grokbot | 2022-01-03 | +0.00 | -0.21% | +3.28% | +7.96% | False |
| AIG | Financials | rahiakil-grokbot | 2022-01-03 | +0.00 | +0.93% | +2.81% | +7.00% | False |
| AIZ | Financials | rahiakil-grokbot | 2022-01-03 | +0.00 | +0.26% | +0.94% | +0.05% | False |
| AJG | Financials | rahiakil-grokbot | 2022-01-03 | +0.00 | -1.74% | +0.43% | -2.57% | False |
| AKAM | Information Technology | rahiakil-grokbot | 2022-01-03 | +0.00 | +0.40% | -0.48% | -4.14% | False |
| ALB | Materials | rahiakil-grokbot | 2022-01-03 | +0.00 | +1.24% | +2.50% | -4.10% | False |
| ALGN | Health Care | rahiakil-grokbot | 2022-01-03 | +0.00 | -1.39% | -3.79% | -15.30% | False |
| ALL | Financials | rahiakil-grokbot | 2022-01-03 | +0.00 | +0.53% | +2.42% | +4.46% | False |
| ALLE | Industrials | rahiakil-grokbot | 2022-01-03 | +0.00 | -2.33% | +2.35% | -3.30% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2022-01-03 | +0.04 | +1.63% | -0.98% | -6.47% | False |
| AMCR | Materials | rahiakil-grokbot | 2022-01-03 | +0.00 | -1.08% | +1.60% | +2.27% | False |
| AMD | Information Technology | rahiakil-grokbot | 2022-01-03 | +0.00 | +4.41% | -3.87% | -12.14% | False |
| AME | Industrials | rahiakil-grokbot | 2022-01-03 | +0.00 | -2.29% | +1.68% | -2.39% | False |
| AMGN | Health Care | rahiakil-grokbot | 2022-01-03 | +0.00 | +0.76% | +0.51% | +1.62% | False |
| AMP | Financials | rahiakil-grokbot | 2022-01-03 | +0.00 | +0.86% | +4.54% | +4.73% | False |
| AMT | Real Estate | rahiakil-grokbot | 2022-01-03 | +0.00 | -2.09% | -1.26% | -7.67% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2022-01-03 | +0.05 | +2.21% | -1.69% | -5.23% | False |
| ANET | Information Technology | rahiakil-grokbot | 2022-01-03 | +0.00 | -1.05% | -2.52% | -7.52% | False |
| AON | Financials | rahiakil-grokbot | 2022-01-03 | +0.00 | -2.44% | +0.35% | -3.83% | False |
| AOS | Industrials | rahiakil-grokbot | 2022-01-03 | +0.00 | -2.66% | +1.66% | -0.81% | False |
| APA | Energy | rahiakil-grokbot | 2022-01-03 | +0.00 | +4.35% | +4.99% | +4.85% | False |
| APD | Materials | rahiakil-grokbot | 2022-01-03 | +0.00 | -2.78% | +1.22% | -0.24% | False |
| APH | Information Technology | rahiakil-grokbot | 2022-01-03 | +0.00 | -1.10% | +0.31% | -5.29% | False |
| APO | Financials | rahiakil-grokbot | 2022-01-03 | +0.00 | -1.24% | +2.84% | -4.45% | False |
| APP | Communication Services | rahiakil-grokbot | 2022-01-03 | +0.00 | +0.13% | -6.11% | -12.12% | False |
| APTV | Consumer Discretionary | rahiakil-grokbot | 2022-01-03 | +0.00 | +0.65% | +3.72% | -0.58% | False |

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
| close_mismatch | 30 |
| industry_unresolved | 27 |
| market_source | 1 |
| no_session_bar | 1598 |
| sector_mismatch | 1 |
| sector_unresolved | 985 |
| username_mismatch | 1 |

| kind | target | message | source |
| --- | --- | --- | --- |
| close_mismatch | AMAT 2026-11-25 | Report close 322.0400 and yahoo_chart_v8 close 311.1800 differ by 3.5%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | AMD 2026-11-25 | Report close 424.5400 and yahoo_chart_v8 close 406.0300 differ by 4.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | ARM 2026-12-09 | Report close 153.4300 and yahoo_chart_v8 close 161.1400 differ by 4.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | BA 2026-11-25 | Report close 167.2400 and yahoo_chart_v8 close 164.5300 differ by 1.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | BAC 2026-12-03 | Report close 46.6500 and yahoo_chart_v8 close 47.4900 differ by 1.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | CBSH 2026-11-25 | Report close 51.4500 and yahoo_chart_v8 close 54.0200 differ by 4.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | CBSH 2026-11-27 | Report close 51.5800 and yahoo_chart_v8 close 54.1600 differ by 4.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | COIN 2026-12-09 | Report close 98.6700 and yahoo_chart_v8 close 107.3900 differ by 8.1%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | GE 2026-12-09 | Report close 334.7100 and yahoo_chart_v8 close 346.1200 differ by 3.3%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | JPM 2026-11-25 | Report close 322.9600 and yahoo_chart_v8 close 316.7400 differ by 2.0%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | META 2026-11-25 | Report close 628.9600 and yahoo_chart_v8 close 609.8900 differ by 3.1%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | MSTR 2026-12-03 | Report close 64.7300 and yahoo_chart_v8 close 70.9600 differ by 8.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | MU 2026-11-25 | Report close 646.9500 and yahoo_chart_v8 close 601.2500 differ by 7.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | PFE 2026-12-03 | Report close 28.7700 and yahoo_chart_v8 close 28.3200 differ by 1.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | PLTR 2026-11-25 | Report close 172.1700 and yahoo_chart_v8 close 163.5900 differ by 5.2%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | PLTR 2026-12-09 | Report close 184.4200 and yahoo_chart_v8 close 188.4100 differ by 2.1%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | PYPL 2026-11-25 | Report close 59.1400 and yahoo_chart_v8 close 57.8100 differ by 2.3%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | QCOM 2026-12-03 | Report close 166.0100 and yahoo_chart_v8 close 169.0300 differ by 1.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | QQQ 2026-12-03 | Report close 657.4700 and yahoo_chart_v8 close 672.1600 differ by 2.2%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | RTX 2026-11-25 | Report close 198.4800 and yahoo_chart_v8 close 196.1900 differ by 1.2%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | SHOP 2026-12-09 | Report close 150.8500 and yahoo_chart_v8 close 154.0800 differ by 2.1%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | SITM 2026-11-25 | Report close 386.1300 and yahoo_chart_v8 close 128.7100 differ by 200.0%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | SITM 2026-11-27 | Report close 413.3100 and yahoo_chart_v8 close 137.7700 differ by 200.0%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | SITM 2026-11-30 | Report close 440.9500 and yahoo_chart_v8 close 146.9833 differ by 200.0%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | SITM 2026-12-01 | Report close 463.5000 and yahoo_chart_v8 close 154.5000 differ by 200.0%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | SITM 2026-12-02 | Report close 452.8000 and yahoo_chart_v8 close 150.9333 differ by 200.0%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | SOFI 2026-11-25 | Report close 13.3700 and yahoo_chart_v8 close 13.0700 differ by 2.3%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | TSLA 2026-12-09 | Report close 364.7000 and yahoo_chart_v8 close 349.0200 differ by 4.5%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | TSM 2026-12-09 | Report close 337.6400 and yahoo_chart_v8 close 341.4300 differ by 1.1%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | XOM 2026-11-25 | Report close 160.1800 and yahoo_chart_v8 close 158.0800 differ by 1.3%. Returns use the market bar. | yahoo_chart_v8 |
| industry_unresolved | AAL | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | ALNY | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | AMC | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | ARM | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | ASML | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | CHWY | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | CLSK | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | DKNG | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | DOCU | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | ENPH | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |

2603 further issue row(s) are in the graph and in `ingest_log.json`.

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

## Chart notes

- Sentiment charts were skipped because the batch table was empty.
