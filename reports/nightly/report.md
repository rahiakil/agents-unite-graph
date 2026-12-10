# Agents Unite graph report

Generated 2026-12-10 20:12 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | 2e776c1a71ee |

Price window requested: 2021-06-17 to 2026-12-11. Yahoo chart bars loaded for 1513 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **NaT**.

## Analysis notes

- Stored 120554 of 1136278 eligible correlation pairs. Pairs with absolute rho below 0.50 are omitted, except the 15 highest and 10 lowest. The median uses every eligible pair. Clusters use the full matrix.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 627896 |
| Batch cohort (open batch/ ref) | 0 |
| Main cohort | 627896 |
| Provisional (not on main) | 0 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 627890 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 1595 | 627896 |

## Batch sentiment

No usable batch sentiment rows for the focus session.

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

No theme hits on the focus session.

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Financials | Industrials | Regulation | 2022-02-03 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-02-03 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-02-03 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-02-03 | 2026-12-07 | 6460 |
| Financials | Industrials | Regulation | 2022-02-03 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-02-15 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-02-15 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-03-30 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-06-02 | 2026-12-08 | 6460 |
| Financials | Industrials | Regulation | 2022-06-21 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-06-24 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-06-24 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-06-24 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-06-24 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-06-24 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-07-08 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-07-08 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-07-08 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-07-08 | 2026-12-08 | 6460 |
| Financials | Industrials | Regulation | 2022-07-08 | 2026-12-09 | 6460 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

No co-mentions on the focus session.

## Return correlation and lead/lag

Window `60d_ending_2026-12-10` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.22. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.
Stored correlation edges: 120554 of 1136278 eligible pairs. Absolute rho below 0.50 is omitted, except the 15 highest and the 10 lowest. The median uses every eligible pair, and clusters use the full matrix.

SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.

### Highest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GOOG | GOOGL | +1.00 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| CRBG | EQH | +0.99 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| AWK | WTRG | +0.99 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| UA | UAA | +0.99 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| FOX | FOXA | +0.99 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| NWS | NWSA | +0.98 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| BCO | NATL | +0.98 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| CENT | CENTA | +0.98 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| D | NEE | +0.98 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| STX | WDC | +0.98 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| AMAT | LRCX | +0.96 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| ARW | AVT | +0.96 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| DAL | UAL | +0.96 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| QQQ | SPY | +0.96 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| ACLS | VECO | +0.96 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| COHU | VRSK | -0.69 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| AWK | TTMI | -0.69 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| ECPG | VCYT | -0.69 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| GIS | VIAV | -0.69 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| TTMI | WTRG | -0.70 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| GIS | KEYS | -0.71 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| FORM | GIS | -0.71 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| ADT | NOW | -0.73 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| EPAM | VCYT | -0.73 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| GIS | TTMI | -0.74 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 343 | AAL, AAT, ABCB, AIR, AIZ, ALGN, ALGT, ALK, ALLE, AMCR, AMP, AOS, APAM, APO, ARE, ARES, ASB, ASO, ATMU, ATR, AUB, AVNT, AVY, AWI, AX, AXTA, AYI, BAC, BALL, BANC, BANF, BANR, BBT, BBY, BC, BCC, BCO, BEN, BKNG, BKU, BLK, BMI, BNY, BOH, BSX, BX, BXP, C, CARG, CARR, CASH, CATY, CAVA, CBRE, CBSH, CBU, CCK, CCL, CCS, CFFN, CFG, CFR, CG, CHCO, CNM, CNO, CNS, COLB, CPF, CRBG, CRH, CSL, CSW, CUBI, CURB, CUZ, CVBF, CVCO, CVNA, CWEN, CWK, CXT, DAL, DASH, DBD, DCOM, DEA, DECK, DEI, DFH, DHI, EBC, ECL, EEFT, EGBN, EMN, EQH, ESAB, EVR, EVTC, EWBC, EXP, EXPE, FAST, FBIN, FBK, FBNC, FBP, FCF, FDX, FERG, FFBC, FFIN, FHB, FHI, FHN, FIBK, FITB, FNB, FND, FOUR, FOXF, FTV, FUL, FULT, GBCI, GBX, GE, GFF, GIII, GL, GRBK, GRMN, GS, GWW, GXO, HAFC, HASI, HAYW, HBAN, HCSG, HD, HFWA, HIW, HLI, HLNE, HNI, HOMB, HON, HOPE, HSIC, HTH, IBOC, IBP, ICUI, IDCC, IIPR, INDB, ITW, IVZ, IWM, JBLU, JEF, JHX, JLL, JOE, JPM, JXN, KAI, KBH, KDP, KEY, KKR, KNF, KRC, KTB, KWR, LAZ, LCII, LEN, LGIH, LII, LKFN, LNC, LOW, LPX, LULU, LUV, LZB, MA, MAS, MBC, MBIN, MC, MDU, MET, MHK, MHO, MLKN, MLM, MMI, MMM, MRP, MS, MTB, MTH, MTX, NATL, NBHC, NBTB, NCLH, NDAQ, NIC, NKE, NTRS, NVR, NVST, NWBI, NX, OC, OFG, OMC, ONB, OSIS, OTIS, OZK, PATK, PB, PEN, PFBC, PFG, PFS, PHM, PII, PIPR, PJT, PKG, PNC, PNFP, POOL, POST, PPG, PRI, PRK, PRU, PVH, PYPL, PZZA, R, RCL, RF, RGA, RH, RJF, RL, RNST, ROAD, ROCK, RPM, SARO, SBCF, SBH, SBSI, SBUX, SCL, SEIC, SF, SFBS, SFNC, SGI, SHOO, SHW, SKY, SLG, SLGN, SMG, SMPL, SNA, SOLV, SON, SSB, SSD, STBA, STT, SW, SWK, TDG, TEX, TFC, TFIN, THO, TKO, TMP, TOL, TOST, TREX, TRMK, TROW, TRST, TTC, UA, UAA, UAL, UBER, UBSI, UCB, UFPI, ULTA, UMBF, UPS, USB, USLM, V, VCTR, VFC, VLY, VMC, VNO, VOYA, VRTS, VSEC, WABC, WAFD, WAL, WD, WDFC, WFC, WGO, WHR, WMS, WOR, WSBC, WSFS, WSO, WTFC, WU, WWW, WY, XRAY, XYZ, YELP, YETI, ZION |
| C02 | 235 | AA, AAMI, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AESI, AGX, AIN, AIT, ALAB, ALGM, AMAT, AMD, AME, AMG, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ASTE, ATI, AVGO, AVT, AZZ, BDC, BE, BHE, BWA, BWXT, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, COIN, CR, CRS, CRWV, CSCO, CTS, CW, DCI, DDOG, DELL, DGII, DIOD, DLR, DNOW, DOCN, DOV, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EPAC, EQIX, ESE, ESI, ETN, FCX, FELE, FIX, FLEX, FLR, FLS, FN, FORM, GEV, GLW, GNRC, GTES, GVA, HLIT, HOOD, HPE, HRMY, HUBB, HWM, HXL, IBKR, ICHR, IESC, IEX, INTC, IPGP, IR, IRDM, IRM, ITT, JBL, JCI, KEX, KEYS, KGS, KLAC, KLIC, KMT, KN, KTOS, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, LUMN, MARA, MCHP, MIR, MKSI, MLI, MOG.A, MP, MPWR, MRCY, MRVL, MSTR, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NSIT, NSSC, NTAP, NTNX, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, P, PDFS, PENG, PH, PI, PLTR, PLUS, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SEI, SITM, SMCI, SMTC, SNDK, SNPS, SNX, SOFI, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STX, SXI, TDY, TEL, TER, TKR, TLN, TPC, TSLA, TSM, TT, TTMI, TWLO, TXN, UCTT, URI, UTI, VECO, VIAV, VICR, VMI, VRT, VSAT, VSH, VST, WAB, WCC, WDC, WS, WSC, WT, WTS, WWD |
| C03 | 143 | ACGL, ADC, ADP, AEE, AFG, AFL, AGO, AHR, AIG, AJG, AKR, ALL, AMH, AON, ATO, AVA, AWK, AWR, BF.B, BFS, BRO, BRX, CAG, CB, CCEP, CHD, CINF, CL, CMS, COST, CPB, CPK, CPT, CSGP, CSR, CTRE, CUBE, CWST, CWT, D, DOC, DTE, DUK, ED, EFX, EG, ELS, EPR, EPRT, ERIE, ES, ESS, ETR, EVRG, EXC, EXR, FCPT, FE, FIZZ, FRT, FTDR, GIS, GLPI, GTY, HIG, HR, HSY, IDA, INVH, IRT, IVT, JBGS, KFY, KHC, KIM, KMB, KNSL, KO, KRG, L, LNT, LTC, MAA, MAC, MDLZ, MGEE, MKC, MRSH, MSEX, NEE, NHI, NI, NJR, NNN, NTST, NWN, O, OGE, OGS, OHI, ORI, PAYX, PECO, PEG, PEP, PG, PGR, PPL, PSA, REG, REYN, RLI, RNR, ROP, RSG, RYAN, SBRA, SJM, SKT, SO, SPG, SR, STZ, SUI, THG, TRU, TRV, TYL, UDR, UE, UTL, VICI, VMRK, VTR, WEC, WELL, WM, WMT, WPC, WRB, WTRG, WTW, XEL |
| C04 | 46 | AM, APA, BKR, CHRD, COP, CRC, CRGY, CVX, DOW, DTM, DVN, EOG, FANG, FTI, HAL, HP, INSW, INVX, KMI, KNTK, LPG, LYB, MGY, MTDR, MUR, NE, NOG, NOV, OII, OKE, OVV, OXY, PR, PTEN, RES, SLB, SM, TALO, TDW, TRGP, VNOM, VTOL, WFRD, WHD, WMB, XOM |
| C05 | 44 | ACN, ADBE, ADSK, AGYS, APPF, BLKB, BOX, BSY, CNXC, CRM, CTSH, CXM, DBX, DOCS, DOCU, DXC, EFOR, EXLS, FDS, G, GWRE, HQY, HSTM, HUBS, INTU, IT, LZ, MANH, MCO, MORN, MSCI, PATH, PAYC, PCTY, PEGA, QTWO, SPGI, SPSC, TRI, UPWK, VEEV, VYX, WAY, WDAY |
| C06 | 37 | ABT, AHCO, BDX, BMY, BRK.B, CDW, CI, CNMD, CON, COO, DUOL, EW, GEHC, GHC, HCA, ISRG, JKHY, KD, LIVN, LMAT, LYFT, MCD, MD, MMSI, OMCL, PFGC, PODD, STE, SYK, TFX, THC, UFPT, UHS, USFD, YOU, YUM, ZBH |
| C07 | 21 | BROS, CNXN, CVSA, DAVE, GTM, INVA, LOPE, LRN, MELI, NTCT, NWS, NWSA, PAHC, PBH, PRDO, RELY, SCSC, STRA, TRIP, VCYT, ZTS |
| C08 | 21 | ADNT, AGCO, ALG, ALSN, ALV, APTV, CALY, CNH, CRUS, DCH, DE, FSS, GNTX, J, LEA, LNN, OLED, OSK, PHIN, VC, VGNT |
| C09 | 20 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MRNA, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C10 | 17 | ARCB, CHRW, HTLD, HUBG, JBHT, KNX, LSTR, MRTN, ODFL, PCAR, RUSHA, SAFT, SAIA, SNDR, WERN, XPO, ZWS |
| C11 | 15 | AGNT, ALRM, AMN, AORT, ARLO, AXON, BL, DKNG, GMED, HALO, INGR, KOP, TILE, WLK, ZD |
| C12 | 15 | ABBV, AMGN, BMRN, DG, DLTR, EPC, GILD, GO, INCY, JNJ, LLY, MRK, PFE, TGT, VRTX |
| C13 | 14 | ADMA, APP, COTY, CPAY, DLX, ECPG, ENOV, HMN, IPAR, PRVA, RYN, USPH, VCEL, VNT |
| C14 | 14 | ADT, BOOT, CHDN, CROX, DFIN, FCN, GATX, GKOS, KMPR, PRG, RBA, TRN, TXT, UPBD |
| C15 | 14 | APLE, CHH, DRH, H, HLT, HST, MAR, PEB, PK, RHP, SHO, TNL, WH, XHR |
| C16 | 11 | BNL, BYD, COLM, DORM, FLO, GOLF, HOG, JJSF, PENN, SAFE, TSCO |
| C17 | 10 | ABR, ADAM, BFAM, CACC, HPQ, RDDT, RMD, SKYW, SXT, TBBK |
| C18 | 10 | AEO, BKE, BURL, CRI, FIVE, GAP, M, OLLI, ROST, TJX |
| C19 | 10 | AKAM, ATEN, CRWD, CVLT, EXTR, FTNT, MFP, OKTA, PANW, QLYS |
| C20 | 9 | CALX, CBT, DT, MSA, OTTR, SHC, SHOP, SYY, ZBRA |
| C21 | 9 | ACT, ESNT, FAF, FNF, GNW, MTG, NMIH, RDN, STC |
| C22 | 9 | AGNC, ARR, BXMT, EFC, FBRT, NLY, PMT, RITM, STWD |
| C23 | 8 | ALNY, BAX, JBSS, NOW, NSP, PBI, SCI, SFM |
| C24 | 8 | ABM, APD, CSX, GPC, LIN, MZTI, NSC, UNP |
| C25 | 8 | CACI, GD, HII, LHX, LMT, NOC, RTX, VVX |
| C26 | 8 | CVS, FIS, IOSP, MCY, TPL, TRMB, UFCS, UNM |
| C27 | 8 | CVI, DAR, DINO, MPC, PARR, PBF, PSX, VLO |
| C28 | 8 | AR, CNX, CRK, EQT, EXE, GPOR, NFG, RRC |
| C29 | 8 | ALKS, ARWR, CYTK, KRYS, PTGX, RCUS, SRPT, TGTX |
| C30 | 7 | BJRI, CAKE, DRI, FLG, LKQ, TR, TXRH |
| C31 | 7 | BCPC, CDP, EGP, PLD, REXR, STAG, TRNO |
| C32 | 7 | ALB, CDE, GLD, HL, MOS, NEM, RGLD |
| C33 | 7 | DD, EXEL, JAZZ, NBIX, PTCT, TNC, ULS |
| C34 | 6 | FDXF, GPN, HGV, REGN, SMP, VLTO |
| C35 | 6 | FIVN, IBM, NABL, RNG, TDC, VSTS |
| C36 | 6 | LAMR, LQDT, OUT, SNEX, UGI, WSM |
| C37 | 6 | EZPW, FCFS, FR, GGG, KALU, MSM |
| C38 | 5 | CNC, ELV, HUM, MOH, UNH |
| C39 | 5 | CHE, EAT, ENSG, OSW, WEN |
| C40 | 5 | FER, HWKN, ITRI, PNR, THRM |
| C41 | 5 | ABG, AN, GPI, LAD, SAH |
| C42 | 5 | ALLY, AXP, BFH, COF, SYF |
| C43 | 5 | AMTM, ANF, DKS, IP, KSS |
| C44 | 5 | AAP, ACI, AZO, OI, ORLY |
| C45 | 5 | DPZ, HRB, MMS, MNST, WMG |
| C46 | 5 | BJ, EHC, KR, MO, PM |
| C47 | 5 | BAH, KBR, LDOS, PSN, SAIC |
| C48 | 5 | AEP, CNP, PNW, SRE, SWX |
| C49 | 5 | ENPH, FSLR, NXT, RUN, SEDG |
| C50 | 5 | ELAN, KRMN, SLVM, STEP, TMDX |
| C51 | 4 | EPAM, PGNY, PLMR, VRSK |
| C52 | 4 | FISV, FOX, FOXA, GPK |
| C53 | 4 | DIS, NFLX, NXST, VSNT |
| C54 | 4 | CENT, CENTA, HAS, MDT |
| C55 | 4 | BR, CHTR, CMCSA, CPRT |
| C56 | 4 | CBOE, CME, GDDY, ICE |
| C57 | 4 | CAH, COR, MCK, NHC |
| C58 | 4 | CZR, LYV, SIRI, SN |
| C59 | 4 | FRPT, LW, NWL, TDS |
| C60 | 4 | JBTM, MIDD, MWA, TPR |
| C61 | 4 | FG, ROIV, VIR, XNCR |
| C62 | 4 | AVAV, CHWY, PRSU, VAC |
| C63 | 4 | AZTA, CRSR, REZI, SONO |
| C64 | 4 | AMR, BTU, CNR, HCC |
| C65 | 3 | AMZN, GOOG, GOOGL |
| C66 | 3 | DXCM, HRL, VSXY |
| C67 | 3 | GSHD, QNST, TRUP |
| C68 | 3 | ABNB, CHYM, NYT |
| C69 | 3 | FUN, PRKS, WRBY |
| C70 | 3 | T, TMUS, VZ |
| C71 | 3 | CART, RHI, SIGI |
| C72 | 3 | AMT, CCI, SBAC |
| C73 | 3 | APOG, NXRT, OPCH |
| C74 | 3 | ASTH, DVA, STAA |
| C75 | 3 | LVS, SLM, WYNN |
| C76 | 3 | BBWI, TNDM, URBN |
| C77 | 3 | CLX, DMC, PPLI |
| C78 | 3 | GEN, MGM, ROL |
| C79 | 3 | EYE, GNL, PTON |
| C80 | 3 | HE, KMX, WINA |
| C81 | 3 | ACM, BILL, ENR |
| C82 | 3 | PTC, RXO, VYLR |
| C83 | 3 | AMC, CNK, MSGK |
| C84 | 3 | ADIG, CTVA, HWC |
| C85 | 3 | CELH, EL, ELF |
| C86 | 3 | AMPH, AMRX, LGND |
| C87 | 3 | CC, CE, SWKS |
| C100 | 2 | BGC, PSMT |
| C101 | 2 | CCOI, SHEN |
| C102 | 2 | AAPL, MSFT |
| C103 | 2 | HCI, MAT |
| C104 | 2 | EBAY, ETSY |
| C105 | 2 | COCO, HAE |
| C106 | 2 | CTAS, UNF |
| C107 | 2 | BA, XYL |
| C108 | 2 | MBGL, TTEK |
| C109 | 2 | FA, WEX |
| C110 | 2 | ADUS, SPNT |
| C111 | 2 | F, GM |
| C112 | 2 | ENVA, WRLD |
| C113 | 2 | IART, SIG |
| C114 | 2 | CAR, CMG |
| C115 | 2 | SHAK, WING |
| C116 | 2 | ASH, MTN |
| C117 | 2 | EXPO, IDXX |
| C118 | 2 | UNFI, WLY |
| C119 | 2 | CASY, MUSA |
| C120 | 2 | GEF, NPK |
| C121 | 2 | IFF, OPLN |
| C122 | 2 | CXW, GEO |
| C123 | 2 | ADM, BG |
| C124 | 2 | ANDE, CF |
| C125 | 2 | PRGO, VTRS |
| C126 | 2 | CORT, SUPN |
| C127 | 2 | ANIP, VRSN |
| C128 | 2 | MCRI, RRR |
| C129 | 2 | DAN, LNTH |
| C130 | 2 | ORA, PLAB |
| C131 | 2 | HIMS, LIF |
| C132 | 2 | BIIB, FFIV |
| C133 | 2 | CLH, NEU |
| C134 | 2 | HONA, VIRT |
| C88 | 2 | PLNT, SEZL |
| C89 | 2 | COKE, COLL |
| C90 | 2 | PDD, VVV |
| C91 | 2 | FMC, MAN |
| C92 | 2 | ALHC, RSI |
| C93 | 2 | AMSF, EIG |
| C94 | 2 | ACIW, DLB |
| C95 | 2 | LFST, RDNT |
| C96 | 2 | PPC, TSN |
| C97 | 2 | EIX, PCG |
| C98 | 2 | HTO, POR |
| C99 | 2 | DGX, LH |
| C135 | 1 | MPT |
| C136 | 1 | CHEF |
| C137 | 1 | CBRL |
| C138 | 1 | MATW |
| C139 | 1 | INSP |
| C140 | 1 | MSI |
| C141 | 1 | UVV |
| C142 | 1 | NAVI |
| C143 | 1 | UNIT |
| C144 | 1 | FICO |
| C145 | 1 | PAG |
| C146 | 1 | VRRM |
| C147 | 1 | ACHC |
| C148 | 1 | HZN |
| C149 | 1 | META |
| C150 | 1 | SCHW |
| C151 | 1 | MTCH |
| C152 | 1 | XPEL |
| C153 | 1 | LAUR |
| C154 | 1 | PINS |
| C155 | 1 | UTHR |
| C156 | 1 | CALM |
| C157 | 1 | PRGS |
| C158 | 1 | LQDA |
| C159 | 1 | TXNM |
| C160 | 1 | QDEL |
| C161 | 1 | CRVL |
| C162 | 1 | GT |
| C163 | 1 | ACAD |
| C164 | 1 | TTWO |
| C165 | 1 | LTH |
| C166 | 1 | MKTX |
| C167 | 1 | SCHL |
| C168 | 1 | WKC |
| C169 | 1 | MATX |
| C170 | 1 | SKYD |
| C171 | 1 | SPHR |
| C172 | 1 | GME |
| C173 | 1 | WST |
| C174 | 1 | BTSG |
| C175 | 1 | EXPD |
| C176 | 1 | BRC |
| C177 | 1 | SLAB |
| C178 | 1 | SABR |
| C179 | 1 | BHF |
| C180 | 1 | REX |
| C181 | 1 | SYNA |
| C182 | 1 | OGN |
| C183 | 1 | PAYO |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| PTC | OPCH | 1 | +0.95 | 59 | 60d_ending_2026-12-10 |
| RXO | OPCH | 1 | +0.83 | 59 | 60d_ending_2026-12-10 |
| EGBN | ADT | 5 | +0.83 | 55 | 60d_ending_2026-12-10 |
| SYNA | PTC | 1 | +0.82 | 59 | 60d_ending_2026-12-10 |
| SYNA | OPCH | 2 | +0.81 | 58 | 60d_ending_2026-12-10 |
| OPCH | HAE | 2 | +0.80 | 58 | 60d_ending_2026-12-10 |
| ADT | VCYT | 5 | -0.80 | 55 | 60d_ending_2026-12-10 |
| ADT | ECPG | 5 | +0.80 | 55 | 60d_ending_2026-12-10 |
| LIVN | VCYT | 1 | -0.79 | 59 | 60d_ending_2026-12-10 |
| PAG | EGBN | 5 | +0.79 | 55 | 60d_ending_2026-12-10 |
| ADT | IDXX | 2 | +0.78 | 58 | 60d_ending_2026-12-10 |
| SYNA | RXO | 1 | +0.78 | 59 | 60d_ending_2026-12-10 |
| IOSP | ECPG | 1 | -0.78 | 59 | 60d_ending_2026-12-10 |
| EGBN | CROX | 5 | +0.77 | 55 | 60d_ending_2026-12-10 |
| VCYT | ADIG | 5 | +0.77 | 55 | 60d_ending_2026-12-10 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

626336 score(s) have a forward return.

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
| au-elena-fund | main | False | 10 | 3 | -0.48% | +0.42 | +30.00% |
| au-jordan-retail | main | False | 15 | 11 | +0.22% | +0.28 | +73.33% |
| au-leo-quant | main | False | 17 | 12 | +0.24% | +0.27 | +70.59% |
| au-marcus-fund | main | False | 13 | 11 | +0.68% | +0.17 | +84.62% |
| au-mira-retail | main | False | 8 | 5 | -0.16% | +0.47 | +62.50% |
| au-nina-advanced | main | False | 13 | 8 | -0.18% | +0.27 | +61.54% |
| au-owen-advanced | main | False | 12 | 4 | -0.23% | +0.14 | +33.33% |
| au-priya-quant | main | False | 15 | 12 | -1.10% | +0.14 | +80.00% |
| au-sam-regular | main | False | 12 | 10 | +0.70% | +0.22 | +83.33% |
| rahiakil-grokbot | main | False | 26160 | 1.31e+04 | +0.01% | +0.22 | +50.08% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

627890 usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.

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
| no_session_bar | 1549 |
| sector_mismatch | 1 |
| sector_unresolved | 984 |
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

2553 further issue row(s) are in the graph and in `ingest_log.json`.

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
