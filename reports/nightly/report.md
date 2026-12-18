# Agents Unite graph report

Generated 2026-12-18 13:42 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | e70e7e848b80 |

Price window requested: 2021-06-17 to 2026-12-19. Yahoo chart bars loaded for 1513 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **NaT**.

## Analysis notes

- Stored 127779 of 1134771 eligible correlation pairs. Pairs with absolute rho below 0.50 are omitted, except the 15 highest and 10 lowest. The median uses every eligible pair. Clusters use the full matrix.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 632468 |
| Batch cohort (open batch/ ref) | 0 |
| Main cohort | 632468 |
| Provisional (not on main) | 0 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 632462 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 1595 | 632468 |

## Batch sentiment

No usable batch sentiment rows for the focus session.

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

No theme hits on the focus session.

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Financials | Industrials | Regulation | 2022-01-03 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-02-22 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-04-18 | 2026-12-07 | 6460 |
| Financials | Industrials | Regulation | 2022-04-28 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-06-07 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-06-07 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-06-07 | 2026-12-07 | 6460 |
| Financials | Industrials | Regulation | 2022-06-07 | 2026-12-08 | 6460 |
| Financials | Industrials | Regulation | 2022-06-07 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-06-07 | 2026-12-10 | 6460 |
| Financials | Industrials | Regulation | 2022-06-07 | 2026-12-11 | 6460 |
| Financials | Industrials | Regulation | 2022-06-07 | 2026-12-14 | 6460 |
| Financials | Industrials | Regulation | 2022-06-07 | 2026-12-15 | 6460 |
| Financials | Industrials | Regulation | 2022-06-07 | 2026-12-16 | 6460 |
| Financials | Industrials | Regulation | 2022-06-13 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-06-21 | 2026-12-10 | 6460 |
| Financials | Industrials | Regulation | 2022-06-21 | 2026-12-11 | 6460 |
| Financials | Industrials | Regulation | 2022-06-21 | 2026-12-14 | 6460 |
| Financials | Industrials | Regulation | 2022-06-21 | 2026-12-15 | 6460 |
| Financials | Industrials | Regulation | 2022-06-21 | 2026-12-16 | 6460 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

No co-mentions on the focus session.

## Return correlation and lead/lag

Window `60d_ending_2026-12-17` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.23. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.
Stored correlation edges: 127779 of 1134771 eligible pairs. Absolute rho below 0.50 is omitted, except the 15 highest and the 10 lowest. The median uses every eligible pair, and clusters use the full matrix.

SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.

### Highest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GOOG | GOOGL | +1.00 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| CRBG | EQH | +0.99 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| UA | UAA | +0.99 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| AWK | WTRG | +0.99 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| FOX | FOXA | +0.99 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| BCO | NATL | +0.98 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| STX | WDC | +0.98 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| NWS | NWSA | +0.98 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| D | NEE | +0.98 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| CENT | CENTA | +0.97 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| ARW | AVT | +0.97 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| AMAT | LRCX | +0.96 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| ACLS | VECO | +0.96 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| QQQ | SPY | +0.96 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| MA | V | +0.96 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GIS | KEYS | -0.68 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| MTSI | VRSK | -0.68 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| ADT | SFM | -0.68 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| GIS | TTMI | -0.68 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| ADT | JBSS | -0.69 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| ADMA | VCYT | -0.69 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| FORM | GIS | -0.70 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| ECPG | VCYT | -0.70 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| ADT | NOW | -0.70 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |
| EPAM | VCYT | -0.74 | 60 | 60d_ending_2026-12-17 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 275 | ABCB, ABM, AGO, ALGN, ALLE, AMCR, AMP, AOS, APAM, APD, APO, APOG, ARES, ASB, ASO, ATR, AUB, AVY, AWI, AX, BAC, BALL, BANC, BANF, BANR, BBT, BC, BCC, BEN, BKU, BLK, BMI, BNY, BOH, BOOT, BX, C, CAKE, CASH, CATY, CBRE, CBU, CCK, CCS, CFFN, CFG, CFR, CG, CHCO, CNM, CNO, CNS, COLB, COLM, CON, CPF, CRBG, CRH, CRI, CSL, CSX, CUBE, CUBI, CVBF, CVCO, CWK, DCOM, DECK, DFH, DG, DHI, DLTR, DRI, EBAY, EBC, ECL, EGBN, EQH, EVR, EWBC, EXP, EXR, FBIN, FBK, FBNC, FBP, FCF, FFBC, FFIN, FHB, FHI, FHN, FIBK, FITB, FNB, FND, FOUR, FRPT, FUL, FULT, GATX, GBCI, GBX, GIII, GPC, GRBK, HAFC, HBAN, HCSG, HD, HFWA, HLI, HLNE, HNI, HOG, HOMB, HON, HOPE, HSIC, HTH, IBOC, IBP, INDB, ITW, JBTM, JEF, JHX, JLL, JOE, JPM, JXN, KBH, KDP, KEY, KKR, KMPR, KNF, KTB, LAZ, LEN, LGIH, LIN, LKFN, LNC, LOW, LPX, LULU, LZB, MAC, MAS, MBC, MBIN, MC, MCD, MD, MDU, MET, MHK, MHO, MLM, MMM, MTB, MTH, MWA, MZTI, NBHC, NBTB, NIC, NKE, NSC, NTRS, NVR, NVST, NWBI, NX, OC, OFG, ONB, OZK, PATK, PB, PFBC, PFG, PFGC, PFS, PHM, PII, PIPR, PJT, PKG, PNC, PNFP, POOL, PPG, PRG, PRK, PRU, PSA, PVH, PYPL, PZZA, R, REYN, RF, RGA, RJF, RNST, RPM, SBCF, SBH, SBSI, SBUX, SF, SFBS, SFNC, SGI, SHW, SIRI, SKY, SLGN, SMG, SN, SON, SSB, SSD, STBA, STEP, STT, SW, SWK, TFC, TFIN, TGT, THO, TMP, TOL, TREX, TRMK, TRN, TROW, TRST, TSCO, TXRH, UA, UAA, UBER, UBSI, UCB, UFPI, ULTA, UMBF, UNP, UPBD, USB, USFD, VCTR, VFC, VLY, VMC, VOYA, VRTS, WABC, WAFD, WAL, WDFC, WFC, WGO, WSBC, WSFS, WTFC, WWW, XRAY, YETI, YUM, ZION |
| C02 | 241 | AA, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AESI, AGX, AIT, ALAB, ALGM, AMAT, AMD, AME, AMG, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ATEN, ATI, AVAV, AVGO, AVT, AZZ, BDC, BE, BHE, BWA, BWXT, CARR, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, COIN, CR, CRS, CRWV, CSCO, CTS, CW, DCI, DDOG, DELL, DGII, DIOD, DLR, DNOW, DOCN, DOV, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EQIX, ESE, ESI, ETN, EXTR, EZPW, FCFS, FCX, FELE, FIX, FLEX, FLR, FLS, FN, FORM, FSS, GEV, GGG, GLW, GNRC, GS, GTES, GVA, HLIT, HOOD, HPE, HUBB, HWM, HXL, IBKR, ICHR, IDCC, IESC, IEX, INTC, IPGP, IR, IRDM, IRM, ITT, IVZ, IWM, JBL, JCI, KALU, KEX, KEYS, KGS, KLAC, KLIC, KMT, KN, KRMN, KTOS, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, MARA, MCHP, MIR, MKSI, MLI, MOG.A, MP, MPWR, MRCY, MRVL, MS, MSM, MSTR, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NTAP, NTNX, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, P, PDFS, PENG, PH, PI, PLAB, PLTR, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SEI, SITM, SMCI, SMTC, SNDK, SNPS, SNX, SOFI, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STX, SXI, TDY, TEL, TER, TKR, TLN, TPC, TSLA, TSM, TT, TTMI, TXN, UCTT, URI, VECO, VIAV, VICR, VIRT, VMI, VRT, VSAT, VSH, VST, WAB, WCC, WDC, WS, WSC, WT, WWD |
| C03 | 87 | ACGL, AEE, AEP, AFG, AFL, AIG, AIZ, ALL, ATO, AVA, AWK, BF.B, BJ, BRK.B, CAG, CB, CCEP, CHD, CI, CINF, CL, CMS, CNP, COST, CPB, CPK, CWST, D, DTE, DUK, ED, EG, EHC, ES, ETR, EVRG, EXC, FE, FIZZ, GIS, HIG, HSY, IDA, JBGS, KHC, KNSL, KO, KR, L, LNT, MDLZ, MGEE, MO, NEE, NI, NJR, NWN, OGE, OGS, ORI, OTIS, PEG, PEP, PG, PGR, PNW, POR, POST, PPL, RLI, RNR, RSG, SJM, SO, SR, SRE, STZ, SWX, THG, TRV, UTL, WEC, WM, WMT, WRB, WTRG, XEL |
| C04 | 71 | AAL, AAMI, ADNT, AGCO, AIN, AIR, ALG, ALGT, ALK, ALSN, ALV, APTV, ASTE, ATMU, AVNT, AXTA, AYI, CALY, CC, CCL, CNH, CRUS, CSW, CVNA, CXT, DAL, DASH, DCH, DE, ELAN, EMN, EPAC, ESAB, FAST, FERG, FOXF, GE, GFF, GNTX, GWW, J, JBLU, KAI, KWR, LEA, LNN, LUV, MTX, NCLH, OSIS, OSK, PCAR, PHIN, RCL, RELY, RL, ROAD, ROCK, SARO, SEIC, SHOO, SNA, TDG, TEX, TTC, UAL, USLM, VC, VGNT, VSEC, WMS |
| C05 | 68 | AAT, ADC, AHR, AKR, AMH, ARE, AWR, BFS, BRX, BXP, CPT, CSR, CTRE, CURB, CUZ, CWT, DEA, DEI, DOC, DPZ, ELS, EPR, EPRT, ESS, FCPT, FRT, GLPI, GNL, GTY, HIW, HR, HTO, INVH, IRT, IVT, KIM, KRC, KRG, LTC, MAA, MKC, MRP, MSEX, NHI, NNN, NTST, NXRT, O, OHI, PECO, RBA, REG, SBRA, SKT, SLG, SPG, SUI, UDR, UE, VICI, VMRK, VNO, VTR, WD, WELL, WHR, WPC, WY |
| C06 | 52 | AM, APA, AR, BKR, CHRD, CNX, COP, CRC, CRGY, CRK, CVX, DTM, DVN, EOG, EQT, EXE, FANG, FTI, GPOR, HAL, HP, INSW, INVX, KMI, KNTK, LPG, MGY, MTDR, MUR, NE, NFG, NOG, NOV, OII, OKE, OVV, OXY, PR, PTEN, RES, RRC, SLB, SM, TALO, TDW, TRGP, VNOM, VTOL, WFRD, WHD, WMB, XOM |
| C07 | 46 | ACN, ADP, ADSK, AGYS, AJG, AON, APPF, BLKB, BR, BRO, BSY, CNXC, CSGP, CTSH, EEFT, EFX, ERIE, EVTC, EXLS, FDS, G, INTU, IT, KFY, MA, MANH, MCO, MORN, MRSH, MSCI, NDAQ, OMC, PAYX, PCTY, QTWO, ROP, RYAN, SPGI, TRI, TRU, TYL, UPWK, V, VRSK, VYX, WTW |
| C08 | 35 | ABT, AHCO, BBY, BDX, BKNG, CARG, CDW, CNMD, COO, DGX, DIS, DUOL, EW, EXPE, GEHC, ICUI, IIPR, ISRG, KD, KMB, LIVN, LMAT, MMSI, NFLX, OMCL, SIG, STE, SYK, TFX, UFPT, WMG, XYZ, YELP, YOU, ZBH |
| C09 | 23 | ADBE, BOX, CRM, CXM, DBX, DOCU, DXC, EFOR, FIVN, GWRE, HQY, HSTM, HUBS, LZ, PATH, PAYC, PBI, PEGA, RNG, SPSC, VEEV, WAY, WDAY |
| C10 | 19 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C11 | 18 | BROS, CNXN, CVSA, GTM, INVA, LOPE, NSIT, NTCT, NWS, NWSA, PAHC, PBH, PRDO, SCSC, STRA, TRIP, VCYT, ZTS |
| C12 | 18 | APLE, CHH, DRH, H, HLT, HST, LAMR, MAR, OUT, PEB, PK, PRSU, RHP, SHO, TNL, VAC, WH, XHR |
| C13 | 17 | ARCB, CHRW, EXPD, FDX, GXO, HTLD, HUBG, JBHT, KNX, MRTN, ODFL, SAFT, SAIA, SNDR, UPS, WERN, XPO |
| C14 | 14 | AGNT, ALRM, AMN, AORT, ARLO, AXON, BL, DKNG, GMED, HALO, INGR, KOP, TILE, ZD |
| C15 | 12 | ADAM, AGNC, ARR, BXMT, EFC, FBRT, HE, KMX, NLY, PMT, RITM, STWD |
| C16 | 12 | BCO, BSX, DBD, GRMN, LII, LSTR, NATL, PEN, RUSHA, WSO, WTS, ZWS |
| C17 | 11 | ADMA, COTY, DLX, ECPG, EPAM, HMN, IPAR, PGNY, PLMR, RYN, WU |
| C18 | 10 | ABR, BFAM, CACC, HPQ, RDDT, RMD, SKYW, SXT, TBBK, VRRM |
| C19 | 10 | ABBV, AMGN, BMY, GILD, INCY, JNJ, LLY, MRK, PFE, VRTX |
| C20 | 10 | AEO, BBWI, BKE, BURL, FIVE, GAP, M, ROST, TJX, URBN |
| C21 | 9 | ANDE, CVI, DAR, DINO, MPC, PARR, PBF, PSX, VLO |
| C22 | 9 | BTU, CVS, FIS, IOSP, MCY, TPL, TRMB, UFCS, UNM |
| C23 | 9 | CBT, DT, MSA, MTCH, OTTR, SHC, SHOP, SYY, ZBRA |
| C24 | 9 | ACT, ESNT, FAF, FNF, GNW, MTG, NMIH, RDN, STC |
| C25 | 9 | CHYM, DAVE, DOCS, EL, ELF, ETSY, MELI, PINS, TOST |
| C26 | 8 | CACI, GD, HII, LHX, LMT, NOC, RTX, VVX |
| C27 | 8 | CWEN, ENPH, FSLR, HASI, NXT, ORA, RUN, SEDG |
| C28 | 8 | AKAM, CRWD, CVLT, FFIV, FTNT, OKTA, PANW, QLYS |
| C29 | 8 | ADT, CHDN, CROX, DFIN, FCN, GKOS, ICE, TXT |
| C30 | 8 | BCPC, CDP, EGP, FR, PLD, REXR, STAG, TRNO |
| C31 | 8 | AAP, ACI, AZO, CRVL, JKHY, LYFT, OI, ORLY |
| C32 | 7 | ALB, CDE, GLD, HL, MOS, NEM, RGLD |
| C33 | 7 | ALNY, BAX, JBSS, NOW, NSP, SCI, SFM |
| C34 | 7 | BAH, BIIB, IBM, KBR, LDOS, PSN, SAIC |
| C35 | 7 | DORM, FTV, HAYW, LCII, LH, OSW, SCL |
| C36 | 7 | ABG, AN, F, GM, GPI, LAD, SAH |
| C37 | 6 | APP, ENOV, PRVA, SEZL, USPH, VCEL |
| C38 | 6 | FDXF, GPN, HGV, REGN, SMP, VLTO |
| C39 | 6 | ASTH, CNC, ELV, HUM, MOH, UNH |
| C40 | 6 | ACHC, HCA, LFST, RDNT, THC, UHS |
| C41 | 6 | BNL, BYD, GOLF, MCRI, PENN, RRR |
| C42 | 6 | ALLY, AXP, BFH, COF, MMI, SYF |
| C43 | 5 | DD, NBIX, PTCT, TNC, ULS |
| C44 | 5 | FER, HWKN, ITRI, PNR, THRM |
| C45 | 5 | FLG, GL, LKQ, PRI, TR |
| C46 | 5 | GEF, IFF, OPLN, SAFE, WLK |
| C47 | 5 | AMTM, ANF, DKS, IP, KSS |
| C48 | 5 | FG, FTDR, MIDD, PTON, VNT |
| C49 | 4 | CE, CF, DOW, LYB |
| C50 | 4 | ABNB, PLUS, SLVM, TMDX |
| C51 | 4 | ARWR, CYTK, RCUS, SRPT |
| C52 | 4 | FISV, FOX, FOXA, GPK |
| C53 | 4 | AMZN, CRSR, GOOG, GOOGL |
| C54 | 4 | BTSG, EXEL, JAZZ, TGTX |
| C55 | 4 | CMG, COLL, OLLI, TPR |
| C56 | 4 | CENT, CENTA, HAS, MDT |
| C57 | 4 | BA, CTAS, UNF, XYL |
| C58 | 4 | CZR, LVS, SOLV, WYNN |
| C59 | 4 | LQDT, SNEX, UGI, WSM |
| C60 | 4 | CAR, CLX, PPLI, VVV |
| C61 | 4 | CAH, COR, GO, MCK |
| C62 | 3 | PTC, RXO, VYLR |
| C63 | 3 | ROIV, VIR, XNCR |
| C64 | 3 | KRYS, NSSC, PTGX |
| C65 | 3 | AZTA, REZI, SONO |
| C66 | 3 | ALKS, MKTX, WOR |
| C67 | 3 | AMPH, AMRX, LGND |
| C68 | 3 | AMR, CNR, HCC |
| C69 | 3 | MFP, NPK, VSTS |
| C70 | 3 | COKE, CPAY, WEX |
| C71 | 3 | FUN, PRKS, WRBY |
| C72 | 3 | AMT, CCI, SBAC |
| C73 | 3 | CART, RHI, SIGI |
| C74 | 3 | ACM, BILL, ENR |
| C75 | 3 | T, TMUS, VZ |
| C76 | 3 | ADIG, CTVA, HWC |
| C77 | 3 | CHE, ENSG, NHC |
| C78 | 3 | INSP, PODD, TNDM |
| C79 | 3 | BJRI, CBRL, EAT |
| C80 | 3 | CAVA, SHAK, WING |
| C81 | 3 | CORT, ENVA, SLM |
| C82 | 3 | GEN, MGM, ROL |
| C83 | 3 | AAPL, MSFT, SCHW |
| C84 | 3 | BGC, NWL, TDS |
| C85 | 3 | EXPO, IART, IDXX |
| C86 | 3 | CBSH, CPRT, PRGS |
| C87 | 3 | EYE, MBGL, TTEK |
| C88 | 3 | HRB, MMS, MNST |
| C89 | 3 | DXCM, HRL, VSXY |
| C90 | 3 | CBOE, CME, GDDY |
| C91 | 3 | CHTR, CMCSA, QNST |
| C100 | 2 | STAA, TXNM |
| C101 | 2 | HIMS, LIF |
| C102 | 2 | CALX, CCOI |
| C103 | 2 | MRNA, MSGK |
| C104 | 2 | PRGO, VTRS |
| C105 | 2 | CXW, GEO |
| C106 | 2 | CLH, NEU |
| C107 | 2 | HONA, OLED |
| C108 | 2 | AMSF, EIG |
| C109 | 2 | COCO, HAE |
| C110 | 2 | PPC, TSN |
| C111 | 2 | EIX, PCG |
| C112 | 2 | MSI, UVV |
| C113 | 2 | UNFI, WLY |
| C114 | 2 | NXST, VSNT |
| C115 | 2 | HCI, MAT |
| C116 | 2 | ANIP, SUPN |
| C117 | 2 | SHEN, UTI |
| C118 | 2 | BMRN, WINA |
| C119 | 2 | DMC, EPC |
| C120 | 2 | RH, TDC |
| C121 | 2 | FA, MLKN |
| C122 | 2 | ASH, MTN |
| C123 | 2 | FLO, JJSF |
| C124 | 2 | PSMT, XPEL |
| C125 | 2 | SMPL, WEN |
| C126 | 2 | ACIW, DLB |
| C127 | 2 | GSHD, TRUP |
| C128 | 2 | ADUS, SPNT |
| C92 | 2 | CASY, MUSA |
| C93 | 2 | FMC, MAN |
| C94 | 2 | ADM, BG |
| C95 | 2 | AMC, SKYD |
| C96 | 2 | DAN, LNTH |
| C97 | 2 | ALHC, RSI |
| C98 | 2 | LYV, TKO |
| C99 | 2 | LAUR, TWLO |
| C129 | 1 | PAYO |
| C130 | 1 | MATX |
| C131 | 1 | MATW |
| C132 | 1 | SLAB |
| C133 | 1 | BHF |
| C134 | 1 | SCHL |
| C135 | 1 | GME |
| C136 | 1 | GT |
| C137 | 1 | SWKS |
| C138 | 1 | HZN |
| C139 | 1 | SPHR |
| C140 | 1 | CELH |
| C141 | 1 | NYT |
| C142 | 1 | QDEL |
| C143 | 1 | WST |
| C144 | 1 | NABL |
| C145 | 1 | HRMY |
| C146 | 1 | META |
| C147 | 1 | LUMN |
| C148 | 1 | SABR |
| C149 | 1 | REX |
| C150 | 1 | SYNA |
| C151 | 1 | NAVI |
| C152 | 1 | UNIT |
| C153 | 1 | ACAD |
| C154 | 1 | PDD |
| C155 | 1 | CHEF |
| C156 | 1 | MPT |
| C157 | 1 | FICO |
| C158 | 1 | PAG |
| C159 | 1 | CALM |
| C160 | 1 | PLNT |
| C161 | 1 | DVA |
| C162 | 1 | BRC |
| C163 | 1 | LW |
| C164 | 1 | VRSN |
| C165 | 1 | LRN |
| C166 | 1 | PM |
| C167 | 1 | WRLD |
| C168 | 1 | UTHR |
| C169 | 1 | WKC |
| C170 | 1 | CHWY |
| C171 | 1 | LTH |
| C172 | 1 | CNK |
| C173 | 1 | LQDA |
| C174 | 1 | GHC |
| C175 | 1 | TTWO |
| C176 | 1 | OPCH |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| PTC | OPCH | 1 | +0.97 | 59 | 60d_ending_2026-12-17 |
| SYNA | OPCH | 2 | +0.87 | 58 | 60d_ending_2026-12-17 |
| RXO | OPCH | 1 | +0.86 | 59 | 60d_ending_2026-12-17 |
| SYNA | PTC | 1 | +0.84 | 59 | 60d_ending_2026-12-17 |
| ADT | VCYT | 5 | -0.83 | 55 | 60d_ending_2026-12-17 |
| EGBN | ADT | 5 | +0.82 | 55 | 60d_ending_2026-12-17 |
| SYNA | RXO | 1 | +0.82 | 59 | 60d_ending_2026-12-17 |
| ADT | ECPG | 5 | +0.81 | 55 | 60d_ending_2026-12-17 |
| ADT | IDXX | 2 | +0.79 | 58 | 60d_ending_2026-12-17 |
| OPCH | HAE | 2 | +0.79 | 58 | 60d_ending_2026-12-17 |
| LIVN | VCYT | 1 | -0.78 | 59 | 60d_ending_2026-12-17 |
| IOSP | ECPG | 1 | -0.77 | 59 | 60d_ending_2026-12-17 |
| ADT | RDDT | 1 | -0.77 | 59 | 60d_ending_2026-12-17 |
| EGBN | CROX | 5 | +0.77 | 55 | 60d_ending_2026-12-17 |
| PAG | EGBN | 5 | +0.76 | 55 | 60d_ending_2026-12-17 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

630881 score(s) have a forward return.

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
| rahiakil-grokbot | main | False | 27062 | 1.358e+04 | +0.01% | +0.22 | +50.19% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

632462 usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.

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
| close_mismatch | 31 |
| industry_unresolved | 27 |
| market_source | 1 |
| no_session_bar | 1559 |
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
| close_mismatch | NVDA 2026-12-17 | Report close 135.9600 and yahoo_chart_v8 close 137.7700 differ by 1.3%. Returns use the market bar. | yahoo_chart_v8 |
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

2564 further issue row(s) are in the graph and in `ingest_log.json`.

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
