# Agents Unite graph report

Generated 2026-12-29 16:41 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | 240ae4450e38 |

Price window requested: 2021-06-17 to 2026-12-30. Yahoo chart bars loaded for 1513 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **NaT**.

## Analysis notes

- Stored 137261 of 1131760 eligible correlation pairs. Pairs with absolute rho below 0.50 are omitted, except the 15 highest and 10 lowest. The median uses every eligible pair. Clusters use the full matrix.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 627954 |
| Batch cohort (open batch/ ref) | 0 |
| Main cohort | 627954 |
| Provisional (not on main) | 0 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 627948 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 1596 | 627954 |

## Batch sentiment

No usable batch sentiment rows for the focus session.

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

No theme hits on the focus session.

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Financials | Industrials | Regulation | 2022-02-22 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-02-22 | 2026-12-07 | 6460 |
| Financials | Industrials | Regulation | 2022-02-22 | 2026-12-08 | 6460 |
| Financials | Industrials | Regulation | 2022-02-22 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-02-22 | 2026-12-11 | 6460 |
| Financials | Industrials | Regulation | 2022-04-12 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-04-12 | 2026-12-11 | 6460 |
| Financials | Industrials | Regulation | 2022-04-22 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-04-22 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-04-22 | 2026-12-08 | 6460 |
| Financials | Industrials | Regulation | 2022-07-12 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-07-12 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-07-12 | 2026-12-08 | 6460 |
| Financials | Industrials | Regulation | 2022-07-12 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-07-12 | 2026-12-10 | 6460 |
| Financials | Industrials | Regulation | 2022-08-19 | 2026-12-11 | 6460 |
| Financials | Industrials | Regulation | 2022-08-31 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-08-31 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-08-31 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-08-31 | 2026-12-04 | 6460 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

No co-mentions on the focus session.

## Return correlation and lead/lag

Window `60d_ending_2026-12-29` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.24. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.
Stored correlation edges: 137261 of 1131760 eligible pairs. Absolute rho below 0.50 is omitted, except the 15 highest and the 10 lowest. The median uses every eligible pair, and clusters use the full matrix.

SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.

### Highest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GOOG | GOOGL | +1.00 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| CRBG | EQH | +0.99 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| FOX | FOXA | +0.99 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| UA | UAA | +0.99 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| AWK | WTRG | +0.99 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| BCO | NATL | +0.98 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| NWS | NWSA | +0.98 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| STX | WDC | +0.98 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| D | NEE | +0.98 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| CENT | CENTA | +0.97 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| ACLS | VECO | +0.97 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| AMAT | LRCX | +0.96 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| ARW | AVT | +0.96 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| MA | V | +0.96 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| ICHR | UCTT | +0.96 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| ADT | ALNY | -0.70 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| TTMI | WTRG | -0.70 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| GIS | KEYS | -0.70 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| FORM | GIS | -0.70 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| GIS | NVT | -0.70 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| ADMA | VCYT | -0.71 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| GIS | TTMI | -0.72 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| EPAM | VCYT | -0.72 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| ADT | NOW | -0.73 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |
| ECPG | VCYT | -0.74 | 60 | 60d_ending_2026-12-29 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 353 | AAPL, AAT, ABCB, ABM, ADC, AHR, AKR, ALGN, ALLE, AMCR, AMH, AMP, AOS, APAM, APO, APPF, ARE, ARES, ASB, ASO, AUB, AVY, AWI, AX, BAC, BALL, BANC, BANF, BANR, BBT, BBY, BC, BCC, BCPC, BDX, BFS, BKNG, BKU, BLK, BMI, BNL, BNY, BOH, BRX, BSX, BX, BXP, C, CARG, CASH, CATY, CBRE, CBU, CCK, CCS, CFFN, CFG, CFR, CG, CHCO, CHYM, CNM, CNMD, CNS, COLB, COLM, COO, COR, CPF, CPT, CRH, CSL, CSR, CSX, CTRE, CUBE, CURB, CUZ, CVBF, CVCO, CWK, DCOM, DEA, DECK, DEI, DFH, DG, DGX, DHI, DIS, DLTR, DOC, DRI, DUOL, EBC, ECL, EEFT, EGBN, ELS, EPR, EPRT, ESS, EVR, EVTC, EW, EWBC, EXP, EXPO, EXR, FBIN, FBK, FBNC, FBP, FCF, FCPT, FFBC, FFIN, FHB, FHI, FHN, FIBK, FITB, FNB, FND, FOUR, FRT, FTDR, FULT, GATX, GBCI, GBX, GEHC, GIII, GLPI, GOLF, GPC, GRBK, GTY, GXO, HAFC, HCSG, HD, HFWA, HIW, HLI, HLNE, HNI, HOG, HOMB, HOPE, HR, HSIC, HTH, IBOC, IBP, ICUI, IDXX, IIPR, INDB, INVH, IRT, ISRG, ITW, IVT, JEF, JHX, JOE, JPM, KAI, KBH, KD, KEY, KIM, KKR, KNF, KRC, KRG, KTB, LAZ, LEN, LGIH, LIVN, LKFN, LMAT, LOW, LPX, LTC, LULU, LZB, MA, MAA, MAC, MAS, MBC, MBIN, MC, MCD, MCO, MD, MHK, MHO, MLM, MMM, MMSI, MRP, MSCI, MTB, MTH, MWA, MZTI, NBHC, NBTB, NDAQ, NHI, NIC, NNN, NSC, NTRS, NTST, NVR, NVST, NWBI, NX, NXRT, NXST, O, OC, OHI, OMC, OMCL, ONB, OTIS, OZK, PATK, PB, PECO, PEN, PFBC, PFGC, PFS, PHM, PII, PIPR, PJT, PKG, PNC, PNFP, POOL, PPG, PRG, PRK, PSA, PYPL, PZZA, R, RBA, REG, REYN, RF, RJF, RNST, ROL, RPM, SBCF, SBH, SBRA, SBSI, SBUX, SF, SFBS, SFNC, SGI, SHW, SIRI, SKT, SKY, SLG, SMG, SON, SPG, SPGI, SSB, SSD, STBA, STE, STEP, STT, SUI, SW, SWK, SYK, TFC, TFIN, TFX, TGT, THO, TMP, TOL, TOST, TREX, TRMK, TRN, TROW, TRST, TTC, TXRH, UA, UAA, UBER, UBSI, UCB, UDR, UE, UFPI, UFPT, ULTA, UMBF, UNP, USB, USFD, V, VFC, VICI, VLY, VMC, VMRK, VNO, VRTS, VTR, VYX, WABC, WAFD, WAL, WD, WDFC, WELL, WFC, WGO, WHR, WPC, WSBC, WSFS, WTFC, WWW, WY, XRAY, XYZ, YELP, YETI, YUM, ZBH, ZION, ZTS |
| C02 | 220 | AAON, ACLS, ACMR, ADEA, ADI, AEIS, AGX, AIT, AKAM, ALAB, ALGM, AMAT, AMD, AME, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ATEN, ATI, AVGO, AVT, AZZ, BDC, BE, BHE, BWA, BWXT, CAT, CDNS, CEG, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, COIN, CR, CRWV, CSCO, CTS, CW, DAN, DCI, DDOG, DELL, DGII, DIOD, DLR, DNOW, DOCN, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EQIX, ESE, ESI, ETN, EXTR, FIX, FLEX, FLR, FLS, FN, FORM, GEV, GLW, GNRC, GS, GTES, GVA, HLIT, HOOD, HPE, HUBB, HWM, IBKR, ICHR, IDCC, IESC, IEX, INTC, IPGP, IR, IRM, ITT, IWM, JBL, JCI, KEYS, KGS, KLAC, KLIC, KN, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, MARA, MCHP, META, MFP, MIR, MKSI, MLI, MOG.A, MP, MPWR, MRCY, MRVL, MS, MSTR, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NTAP, NTNX, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, P, PDFS, PENG, PH, PI, PLTR, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SEI, SITM, SMCI, SMTC, SNDK, SNPS, SNX, SOFI, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STX, SXI, SYNA, TDY, TEL, TER, TKR, TLN, TPC, TSLA, TSM, TT, TTMI, TXN, UCTT, URI, VECO, VIAV, VICR, VMI, VRT, VSAT, VSH, VST, WAB, WCC, WDC, WS, WSC, WWD |
| C03 | 108 | ACGL, ACN, ADP, AEE, AEP, AFG, AFL, AIG, AIZ, AJG, ALL, AON, ATO, AVA, AWK, BF.B, BR, BRO, CAG, CB, CCEP, CHD, CINF, CL, CMS, CNP, CNXC, COST, CPB, CPK, CSGP, CTSH, D, DTE, DUK, ED, EFX, EG, ERIE, ES, ETR, EVRG, EXC, EXLS, FDS, FE, FIZZ, G, GIS, HIG, HSY, IDA, IT, KFY, KHC, KMB, KNSL, KO, KR, L, LNT, MDLZ, MDU, MGEE, MKC, MORN, MRSH, NEE, NI, NJR, NWN, OGE, OGS, ORI, PAYX, PCTY, PEG, PEP, PG, PGR, PNW, POR, POST, PPL, RLI, RNR, ROP, RSG, RYAN, SJM, SO, SR, SRE, STZ, SWX, THG, TRI, TRU, TRV, TYL, UTL, WEC, WM, WMT, WRB, WTRG, WTW, XEL |
| C04 | 80 | AA, AAL, AAMI, ADNT, AGCO, AIN, AIR, ALG, ALGT, ALK, ALSN, ALV, AMG, APD, APTV, ASTE, ATMU, AVNT, AXTA, AYI, BEN, CARR, CAVA, CC, CCL, CENX, CHH, CNH, CRUS, CSW, CVNA, DAL, DASH, DCH, DE, DOV, EMN, EPAC, ESAB, FAST, FCX, FELE, FERG, FOXF, FSS, FUL, GE, GFF, GNTX, H, HLT, HON, IVZ, J, JBLU, KMT, KWR, LEA, LIN, LUV, MAR, MTX, NCLH, OSK, PCAR, PHIN, RCL, RL, SEIC, SNA, TDG, TEX, TNL, UAL, VC, VCTR, VGNT, VSEC, WH, WT |
| C05 | 52 | AM, APA, AR, BKR, CHRD, CNX, COP, CRC, CRGY, CRK, CVX, DTM, DVN, EOG, EQT, EXE, FANG, FTI, GPOR, HAL, HP, INSW, INVX, KMI, KNTK, LPG, MGY, MTDR, MUR, NE, NFG, NOG, NOV, OII, OKE, OVV, OXY, PR, PTEN, RES, RRC, SLB, SM, TALO, TDW, TRGP, VNOM, VTOL, WFRD, WHD, WMB, XOM |
| C06 | 26 | ADBE, ADSK, AGYS, BLKB, BSY, CRM, CXM, DXC, EFOR, GWRE, HQY, HSTM, HUBS, LZ, MANH, NSP, PATH, PAYC, PEGA, QTWO, SPSC, UPWK, VEEV, WAY, WDAY, WEX |
| C07 | 26 | BROS, CNXN, CVSA, DAVE, EXPE, HCI, INVA, LOPE, MELI, NSIT, NTCT, NWS, NWSA, PAHC, PBH, PRDO, RELY, ROAD, ROCK, SCSC, SHOO, STRA, TRIP, UTI, VCYT, WMS |
| C08 | 19 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C09 | 18 | ALLY, AXP, BFH, CNO, COF, CRBG, EQH, GL, HBAN, JXN, LNC, MET, PFG, PRI, PRU, RGA, SYF, VOYA |
| C10 | 17 | ADMA, APP, COTY, CPAY, DLX, ECPG, ENOV, EPAM, HMN, IPAR, MIDD, PGNY, RYN, SEZL, USPH, VCEL, VNT |
| C11 | 16 | ARCB, CHRW, EXPD, FDX, HTLD, HUBG, JBHT, KNX, MRTN, ODFL, SAFT, SAIA, SNDR, UPS, WERN, XPO |
| C12 | 13 | AHCO, BRK.B, CAH, CI, CNC, CON, ELV, GWW, HCA, MCK, MOH, THC, UHS |
| C13 | 13 | ADT, BOOT, CHDN, CROX, DFIN, EHC, FCN, GEN, GKOS, ICE, MO, TXT, UPBD |
| C14 | 12 | CHE, DORM, ENSG, FTV, HAYW, JLL, LCII, LH, OSW, SCL, SMPL, WEN |
| C15 | 12 | ADAM, AGNC, AGNT, ARR, BXMT, EFC, FBRT, MMI, NLY, PMT, RITM, STWD |
| C16 | 11 | AESI, BTU, CVS, FIS, IOSP, KEX, MCY, TPL, TRMB, UFCS, UNM |
| C17 | 11 | ABBV, AMGN, BMRN, BMY, GILD, INCY, JNJ, LLY, MRK, PFE, VRTX |
| C18 | 11 | AMN, AORT, ARLO, AXON, BL, DKNG, GMED, HALO, KOP, TILE, ZD |
| C19 | 11 | AEO, BKE, BURL, CAKE, FIVE, GAP, M, PVH, ROST, TJX, URBN |
| C20 | 11 | BCO, DBD, GRMN, JBTM, LSTR, NATL, PPLI, RUSHA, SOLV, WTS, ZWS |
| C21 | 11 | AMC, APLE, DRH, GTM, HST, PEB, PK, RHP, SHO, VSTS, XHR |
| C22 | 9 | ANDE, CVI, DAR, DINO, MPC, PARR, PBF, PSX, VLO |
| C23 | 9 | CRWD, CVLT, FFIV, FTNT, IBM, NABL, OKTA, PANW, QLYS |
| C24 | 9 | ABR, BFAM, CACC, RDDT, RMD, SKYW, SXT, TBBK, VRRM |
| C25 | 8 | CACI, GD, HII, LHX, LMT, NOC, RTX, VVX |
| C26 | 8 | ABG, AN, F, GM, GPI, LAD, SAFE, SAH |
| C27 | 8 | AAP, ACI, AZO, CRVL, JKHY, LYFT, OI, ORLY |
| C28 | 8 | CRS, EZPW, FCFS, FR, GGG, HXL, KALU, MSM |
| C29 | 8 | BYD, CZR, LVS, MCRI, MGM, PENN, RRR, WYNN |
| C30 | 7 | CYTK, KRYS, PTGX, RCUS, SRPT, VIR, XNCR |
| C31 | 7 | DD, FISV, GPK, NBIX, PTCT, TNC, ULS |
| C32 | 7 | ABNB, CALY, ELAN, PLUS, SARO, SLVM, TMDX |
| C33 | 7 | ALB, CDE, GLD, HL, MOS, NEM, RGLD |
| C34 | 7 | CWEN, ENPH, FSLR, HASI, NXT, RUN, SEDG |
| C35 | 6 | ALNY, BAX, JBSS, NOW, SCI, SFM |
| C36 | 6 | CALX, DT, MTCH, SHC, SHOP, ZBRA |
| C37 | 6 | BOX, DBX, DOCU, FIVN, RNG, VRSN |
| C38 | 6 | ACT, ESNT, GNW, MTG, NMIH, RDN |
| C39 | 6 | LAMR, LQDT, OUT, SNEX, UGI, WSM |
| C40 | 6 | AMTM, ANF, DKS, IP, KSS, NKE |
| C41 | 6 | AGO, FAF, FNF, GHC, HRL, JBGS |
| C42 | 6 | CDP, EGP, PLD, REXR, STAG, TRNO |
| C43 | 6 | CLX, CRI, EPC, EYE, TSCO, TTEK |
| C44 | 5 | BAH, KBR, LDOS, PSN, SAIC |
| C45 | 5 | FOX, FOXA, LYV, TKO, WMG |
| C46 | 5 | CBT, KDP, MSA, OTTR, SYY |
| C47 | 5 | ATR, HGV, KMPR, SLGN, SMP |
| C48 | 5 | IART, NFLX, SHAK, SIG, WING |
| C49 | 5 | AVAV, KRMN, KTOS, PRSU, VAC |
| C50 | 5 | FER, HWKN, ITRI, PNR, THRM |
| C51 | 5 | CXT, LII, OSIS, USLM, WSO |
| C52 | 5 | AZTA, REZI, SONO, STAA, TXNM |
| C53 | 4 | CE, CF, DOW, LYB |
| C54 | 4 | SHEN, T, TMUS, VZ |
| C55 | 4 | CART, CUBI, RHI, SIGI |
| C56 | 4 | BTSG, EXEL, JAZZ, TGTX |
| C57 | 4 | FLG, LKQ, STC, TR |
| C58 | 4 | ABT, CPRT, DXCM, VSXY |
| C59 | 4 | CBOE, CME, GDDY, VRSK |
| C60 | 4 | DOCS, EBAY, ETSY, PBI |
| C61 | 4 | AWR, CWT, HTO, MSEX |
| C62 | 4 | BA, CTAS, UNF, XYL |
| C63 | 4 | IFF, INGR, OPLN, WLK |
| C64 | 4 | FDXF, GPN, REGN, VLTO |
| C65 | 4 | CBSH, NHC, OFG, VTRS |
| C66 | 4 | GNL, PTON, SN, TPR |
| C67 | 4 | AMPH, AMRX, LGND, NSSC |
| C68 | 4 | AMZN, CRSR, GOOG, GOOGL |
| C69 | 4 | CDW, HPQ, RH, TDC |
| C70 | 3 | FUN, PRKS, WRBY |
| C71 | 3 | ACM, BILL, ENR |
| C72 | 3 | AMT, CCI, SBAC |
| C73 | 3 | ADIG, CTVA, HWC |
| C74 | 3 | GSHD, QNST, TRUP |
| C75 | 3 | CORT, ENVA, SLM |
| C76 | 3 | CWST, FA, MLKN |
| C77 | 3 | CENT, CENTA, MDT |
| C78 | 3 | BJRI, CBRL, EAT |
| C79 | 3 | ASTH, DVA, RDNT |
| C80 | 3 | HRB, MMS, MNST |
| C81 | 3 | HE, KMX, WINA |
| C82 | 3 | FRPT, LNN, LW |
| C83 | 3 | ALKS, CCOI, WOR |
| C84 | 3 | CELH, EL, ELF |
| C85 | 3 | AMR, CNR, HCC |
| C86 | 3 | BGC, NWL, TDS |
| C87 | 3 | ANIP, SUPN, UTHR |
| C88 | 3 | PTC, RXO, VYLR |
| C100 | 2 | MSI, UVV |
| C101 | 2 | MRNA, MSGK |
| C102 | 2 | MSFT, SCHW |
| C103 | 2 | APOG, OPCH |
| C104 | 2 | CHTR, CMCSA |
| C105 | 2 | UNFI, WLY |
| C106 | 2 | PODD, TNDM |
| C107 | 2 | PSMT, XPEL |
| C108 | 2 | BJ, INTU |
| C109 | 2 | GO, PRGO |
| C110 | 2 | ASH, MTN |
| C111 | 2 | CALM, JJSF |
| C112 | 2 | CAR, VVV |
| C113 | 2 | CMG, OLLI |
| C114 | 2 | ALRM, BBWI |
| C115 | 2 | ACIW, DLB |
| C116 | 2 | CXW, GEO |
| C117 | 2 | FG, ROIV |
| C118 | 2 | CLH, NEU |
| C119 | 2 | ORA, PLAB |
| C120 | 2 | GEF, NPK |
| C121 | 2 | HONA, OLED |
| C122 | 2 | HIMS, LIF |
| C123 | 2 | LFST, LRN |
| C124 | 2 | AMSF, EIG |
| C125 | 2 | LAUR, TWLO |
| C126 | 2 | HAS, MAT |
| C89 | 2 | ACAD, ARWR |
| C90 | 2 | CASY, MUSA |
| C91 | 2 | HUM, UNH |
| C92 | 2 | FMC, MAN |
| C93 | 2 | ADM, BG |
| C94 | 2 | PPC, TSN |
| C95 | 2 | EIX, PCG |
| C96 | 2 | PRGS, SCHL |
| C97 | 2 | ACHC, PRVA |
| C98 | 2 | PLMR, WU |
| C99 | 2 | ADUS, SPNT |
| C127 | 1 | PDD |
| C128 | 1 | BIIB |
| C129 | 1 | MATX |
| C130 | 1 | NYT |
| C131 | 1 | SKYD |
| C132 | 1 | UNIT |
| C133 | 1 | MATW |
| C134 | 1 | VSNT |
| C135 | 1 | BRC |
| C136 | 1 | SLAB |
| C137 | 1 | PAG |
| C138 | 1 | SPHR |
| C139 | 1 | HZN |
| C140 | 1 | PAYO |
| C141 | 1 | REX |
| C142 | 1 | COCO |
| C143 | 1 | HAE |
| C144 | 1 | BHF |
| C145 | 1 | GME |
| C146 | 1 | COKE |
| C147 | 1 | COLL |
| C148 | 1 | CHEF |
| C149 | 1 | LQDA |
| C150 | 1 | LTH |
| C151 | 1 | INSP |
| C152 | 1 | TTWO |
| C153 | 1 | PLNT |
| C154 | 1 | FLO |
| C155 | 1 | ALHC |
| C156 | 1 | CNK |
| C157 | 1 | DMC |
| C158 | 1 | DPZ |
| C159 | 1 | PM |
| C160 | 1 | YOU |
| C161 | 1 | CHWY |
| C162 | 1 | GT |
| C163 | 1 | NAVI |
| C164 | 1 | PINS |
| C165 | 1 | MBGL |
| C166 | 1 | RSI |
| C167 | 1 | SWKS |
| C168 | 1 | WKC |
| C169 | 1 | LNTH |
| C170 | 1 | MPT |
| C171 | 1 | HRMY |
| C172 | 1 | LUMN |
| C173 | 1 | VIRT |
| C174 | 1 | SABR |
| C175 | 1 | WRLD |
| C176 | 1 | QDEL |
| C177 | 1 | WST |
| C178 | 1 | FICO |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| PTC | OPCH | 1 | +0.99 | 59 | 60d_ending_2026-12-29 |
| RXO | OPCH | 1 | +0.91 | 59 | 60d_ending_2026-12-29 |
| ADT | VCYT | 5 | -0.84 | 55 | 60d_ending_2026-12-29 |
| ADT | ECPG | 5 | +0.82 | 55 | 60d_ending_2026-12-29 |
| HAE | PAG | 5 | +0.81 | 55 | 60d_ending_2026-12-29 |
| LIVN | VCYT | 1 | -0.80 | 59 | 60d_ending_2026-12-29 |
| EGBN | ADT | 5 | +0.80 | 55 | 60d_ending_2026-12-29 |
| PAG | EGBN | 5 | +0.80 | 55 | 60d_ending_2026-12-29 |
| ADT | IDXX | 2 | +0.79 | 58 | 60d_ending_2026-12-29 |
| OPCH | HAE | 2 | +0.79 | 58 | 60d_ending_2026-12-29 |
| SFM | VCYT | 5 | +0.78 | 55 | 60d_ending_2026-12-29 |
| PFGC | VCYT | 1 | -0.77 | 59 | 60d_ending_2026-12-29 |
| CROX | VCYT | 5 | -0.77 | 55 | 60d_ending_2026-12-29 |
| IOSP | ECPG | 1 | -0.77 | 59 | 60d_ending_2026-12-29 |
| ADT | ADMA | 5 | +0.77 | 55 | 60d_ending_2026-12-29 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

626360 score(s) have a forward return.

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
| rahiakil-grokbot | main | False | 26277 | 1.312e+04 | -0.02% | +0.22 | +49.93% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

627948 usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.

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
| no_session_bar | 1583 |
| sector_mismatch | 1 |
| sector_unresolved | 985 |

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

2587 further issue row(s) are in the graph and in `ingest_log.json`.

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
