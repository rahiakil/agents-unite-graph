# Agents Unite graph report

Generated 2026-12-16 17:51 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | 122f152f8744 |

Price window requested: 2021-06-14 to 2026-12-17. Yahoo chart bars loaded for 1513 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **NaT**.

## Analysis notes

- Stored 128742 of 1134771 eligible correlation pairs. Pairs with absolute rho below 0.50 are omitted, except the 15 highest and 10 lowest. The median uses every eligible pair. Clusters use the full matrix.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 632959 |
| Batch cohort (open batch/ ref) | 0 |
| Main cohort | 632959 |
| Provisional (not on main) | 0 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 632953 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 1595 | 632959 |

## Batch sentiment

No usable batch sentiment rows for the focus session.

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

No theme hits on the focus session.

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Financials | Industrials | Regulation | 2022-02-16 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-02-16 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-02-16 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-02-16 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-02-16 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-02-16 | 2026-12-07 | 6460 |
| Financials | Industrials | Regulation | 2022-02-16 | 2026-12-08 | 6460 |
| Financials | Industrials | Regulation | 2022-02-16 | 2026-12-10 | 6460 |
| Financials | Industrials | Regulation | 2022-02-16 | 2026-12-11 | 6460 |
| Financials | Industrials | Regulation | 2022-02-16 | 2026-12-14 | 6460 |
| Financials | Industrials | Regulation | 2022-02-16 | 2026-12-15 | 6460 |
| Financials | Industrials | Regulation | 2022-02-18 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-03-01 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-03-01 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-03-01 | 2026-12-07 | 6460 |
| Financials | Industrials | Regulation | 2022-03-01 | 2026-12-15 | 6460 |
| Financials | Industrials | Regulation | 2022-03-15 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-06-09 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-06-09 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-07-13 | 2026-12-09 | 6460 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

No co-mentions on the focus session.

## Return correlation and lead/lag

Window `60d_ending_2026-12-16` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.23. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.
Stored correlation edges: 128742 of 1134771 eligible pairs. Absolute rho below 0.50 is omitted, except the 15 highest and the 10 lowest. The median uses every eligible pair, and clusters use the full matrix.

SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.

### Highest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GOOG | GOOGL | +1.00 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| CRBG | EQH | +0.99 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| UA | UAA | +0.99 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| AWK | WTRG | +0.99 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| FOX | FOXA | +0.99 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| BCO | NATL | +0.98 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| NWS | NWSA | +0.98 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| STX | WDC | +0.98 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| D | NEE | +0.98 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| CENT | CENTA | +0.97 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| ARW | AVT | +0.96 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| DAL | UAL | +0.96 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| AMAT | LRCX | +0.96 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| ACLS | VECO | +0.96 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| MA | V | +0.96 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GIS | VIAV | -0.69 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| ADT | JBSS | -0.69 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| COHU | GIS | -0.69 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| ADMA | VCYT | -0.69 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| GIS | KEYS | -0.70 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| ECPG | VCYT | -0.70 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| ADT | NOW | -0.71 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| FORM | GIS | -0.72 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| GIS | TTMI | -0.72 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |
| EPAM | VCYT | -0.74 | 60 | 60d_ending_2026-12-16 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 288 | AAT, ABCB, ABM, AIZ, ALGN, ALLE, ALLY, AMCR, AMP, AOS, APAM, APO, APOG, ARE, ARES, ASB, ASO, AUB, AVNT, AVY, AX, AXP, BAC, BANC, BANF, BANR, BBT, BBWI, BBY, BC, BCC, BCO, BFH, BKNG, BKU, BLK, BMI, BNY, BOH, BOOT, BX, BXP, C, CARG, CASH, CATY, CBRE, CBU, CCS, CFFN, CFG, CFR, CG, CHCO, CNM, CNS, COF, COLB, COLM, CPF, CRH, CRI, CSL, CSX, CUBI, CURB, CUZ, CVBF, CVCO, CWK, DCOM, DEA, DECK, DEI, DFH, DG, DGX, DHI, DLTR, DRI, EBC, ECL, EEFT, EGBN, EMN, EPC, EVR, EVTC, EWBC, EXP, EXPE, FBIN, FBK, FBNC, FBP, FCF, FFBC, FFIN, FHB, FHI, FHN, FIBK, FITB, FNB, FND, FOUR, FTV, FUL, FULT, GATX, GBCI, GBX, GIII, GRBK, HAFC, HBAN, HCSG, HD, HFWA, HIW, HLI, HLNE, HNI, HOG, HOMB, HOPE, HSIC, HTH, IBOC, IBP, ICUI, INDB, ITW, JEF, JHX, JOE, JPM, KAI, KBH, KEY, KKR, KNF, KRC, KTB, LAZ, LEN, LGIH, LKFN, LOW, LPX, LULU, LZB, MA, MAC, MAS, MBC, MBIN, MC, MCO, MHK, MHO, MLKN, MLM, MMI, MMM, MRP, MSCI, MTB, MTH, MZTI, NATL, NBHC, NBTB, NDAQ, NFLX, NIC, NKE, NSC, NTRS, NVR, NVST, NWBI, NX, OC, OFG, OMC, ONB, OZK, PATK, PB, PFBC, PFGC, PFS, PHM, PII, PIPR, PJT, PKG, PNC, PNFP, POOL, PPG, PRG, PRK, PVH, PYPL, PZZA, R, RF, RJF, RNST, RPM, SBCF, SBH, SBSI, SBUX, SCL, SF, SFBS, SFNC, SGI, SHW, SKY, SLG, SMG, SON, SPGI, SSB, SSD, STBA, STEP, STT, SW, SWK, SYF, TFC, TFIN, TGT, THO, TMP, TOL, TOST, TREX, TRMK, TRN, TROW, TRST, TSCO, TXRH, UA, UAA, UBER, UBSI, UCB, UFPI, UFPT, ULTA, UMBF, UNP, UPBD, USB, USFD, USLM, V, VFC, VLY, VMC, VNO, VRTS, VYX, WABC, WAFD, WAL, WD, WDFC, WFC, WGO, WHR, WMG, WSBC, WSFS, WTFC, WWW, XRAY, XYZ, YELP, YETI, ZION |
| C02 | 241 | AA, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AESI, AGX, AIN, AIT, ALAB, ALGM, AMAT, AMD, AME, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ASTE, ATI, AVAV, AVGO, AVT, AZZ, BDC, BE, BEN, BHE, BTU, BWA, BWXT, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, COIN, CR, CRS, CRSR, CRWV, CSCO, CTS, CW, DCI, DDOG, DELL, DGII, DIOD, DLR, DNOW, DOCN, DOV, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EPAC, EQIX, ESE, ESI, ETN, EXTR, FCX, FELE, FIX, FLEX, FLR, FLS, FN, FORM, FSS, GEV, GLW, GNRC, GS, GTES, GVA, HLIT, HOOD, HPE, HRMY, HUBB, HWM, IBKR, ICHR, IESC, IEX, INTC, IPGP, IR, IRDM, IRM, ITT, IVZ, IWM, JBL, JCI, KEX, KEYS, KGS, KLAC, KLIC, KMT, KN, KRMN, KTOS, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, MARA, MCHP, MIR, MKSI, MLI, MOG.A, MP, MPWR, MRCY, MRVL, MS, MSTR, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NTAP, NTNX, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, P, PDFS, PENG, PH, PI, PLTR, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SEI, SITM, SMCI, SMTC, SNDK, SNPS, SNX, SOFI, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STX, SXI, TDY, TEL, TER, TEX, TKR, TLN, TPC, TPL, TSLA, TSM, TT, TTMI, TXN, UCTT, URI, VCTR, VECO, VIAV, VICR, VMI, VRT, VSAT, VSH, VST, VSTS, WAB, WCC, WDC, WS, WSC, WT, WTS, WWD |
| C03 | 89 | ACGL, ACN, ADBE, ADP, ADSK, AFG, AFL, AIG, AJG, ALL, AON, APPF, ATR, AWK, BALL, BF.B, BJ, BR, BRO, BSY, CAG, CB, CCEP, CCK, CHD, CINF, CL, CNXC, COST, CPB, CSGP, CTSH, CWST, EFX, EG, ERIE, EXLS, FDS, FIZZ, G, GDDY, GIS, HIG, HSTM, HSY, INTU, IT, KDP, KHC, KMPR, KNSL, KO, KR, L, LZ, MDLZ, MORN, MRSH, ORI, OTIS, PAYC, PAYX, PCTY, PEP, PG, PGR, POST, QTWO, RLI, RNR, ROP, RSG, RYAN, SJM, SLGN, STZ, THG, TRI, TRU, TRV, TYL, UPWK, VRSK, WDAY, WM, WMT, WRB, WTRG, WTW |
| C04 | 74 | ADC, AGNC, AHR, AKR, AMH, ARR, AWR, BFS, BNL, BRX, BSX, BXMT, CPT, CSR, CTRE, CUBE, CWT, DOC, DPZ, EFC, ELS, EPR, EPRT, ESS, EXR, EYE, FBRT, FCPT, FRT, GLPI, GTY, HR, HTO, INVH, IRT, IVT, KIM, KRG, LII, LTC, MAA, MCD, MKC, MSEX, NHI, NLY, NNN, NTST, NXRT, O, OHI, PECO, PEN, PMT, PSA, REG, REYN, RITM, SBRA, SKT, SPG, STWD, SUI, TTEK, UDR, UE, VICI, VMRK, VTR, WELL, WPC, WSO, WY, YUM |
| C05 | 55 | AAL, AAMI, ADNT, AIR, ALGT, ALK, ALSN, ALV, AMG, APTV, ATMU, AXTA, AYI, CALY, CARR, CAVA, CCL, CRUS, CSW, CVNA, CWEN, CXT, DAL, DAN, DASH, DCH, ESAB, FOXF, GE, GFF, GNTX, HASI, IDCC, J, JBLU, KMX, KWR, LEA, LUV, MFP, MTX, NCLH, OSIS, OSK, PCAR, PHIN, RCL, SARO, SEIC, SNA, TDG, UAL, VC, VGNT, VSEC |
| C06 | 54 | AM, APA, AR, BKR, CHRD, CNX, COP, CRC, CRGY, CRK, CVX, DOW, DTM, DVN, EOG, EQT, EXE, FANG, FTI, GPOR, HAL, HP, INSW, INVX, KMI, KNTK, LPG, LYB, MGY, MTDR, MUR, NE, NFG, NOG, NOV, OII, OKE, OVV, OXY, PR, PTEN, RES, RRC, SLB, SM, TALO, TDW, TRGP, VNOM, VTOL, WFRD, WHD, WMB, XOM |
| C07 | 38 | AEE, AEP, AGO, ATO, AVA, CMS, CNP, CPK, D, DTE, DUK, ED, ES, ETR, EVRG, EXC, FE, IDA, JBGS, LNT, MGEE, NEE, NI, NJR, NWN, OGE, OGS, PEG, PNW, POR, PPL, SO, SR, SRE, SWX, UTL, WEC, XEL |
| C08 | 29 | BROS, CNXN, CVSA, DAVE, FERG, HON, INVA, LOPE, MELI, NSIT, NTCT, NWS, NWSA, PAHC, PBH, PLUS, PRDO, RELY, RL, ROAD, ROCK, SCSC, SHOO, STRA, TRIP, UTI, VCYT, WMS, ZTS |
| C09 | 23 | ABT, AHCO, BDX, CDW, CNMD, COO, DUOL, EW, GEHC, INSP, ISRG, KD, KMB, LIVN, LMAT, MMSI, OMCL, PODD, STE, SYK, TFX, YOU, ZBH |
| C10 | 19 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C11 | 18 | ARCB, CHRW, FDX, GXO, HTLD, HUBG, JBHT, KNX, LSTR, MRTN, ODFL, RUSHA, SAIA, SNDR, UPS, WERN, XPO, ZWS |
| C12 | 18 | APLE, CHH, DRH, H, HLT, HST, LAMR, MAR, OUT, PEB, PK, PRSU, RHP, SHO, TNL, VAC, WH, XHR |
| C13 | 17 | AGYS, BLKB, BOX, CRM, CXM, DBX, DOCU, FIVN, GTM, GWRE, HUBS, MANH, PATH, PEGA, PINS, RNG, SPSC |
| C14 | 16 | ASTH, BRK.B, CI, CNC, CON, CRVL, ELV, GHC, HCA, JKHY, LYFT, MD, MOH, RDNT, THC, UHS |
| C15 | 14 | AGNT, ALRM, AMN, AORT, ARLO, AXON, BL, DKNG, GMED, HALO, INGR, KOP, TILE, ZD |
| C16 | 14 | CNO, CRBG, EQH, GL, JXN, LNC, MDU, MET, PFG, PRI, PRU, RGA, SUPN, VOYA |
| C17 | 13 | AGCO, ALG, APD, AWI, CBT, CNH, DE, LIN, LNN, MSA, OTTR, TTC, WLK |
| C18 | 11 | ABBV, AMGN, BMRN, BMY, GILD, INCY, JNJ, LLY, MRK, PFE, VRTX |
| C19 | 11 | CHE, DORM, EAT, ENSG, HAYW, JLL, LCII, LH, OSW, SMPL, WEN |
| C20 | 11 | ADT, CHDN, CROX, DFIN, EHC, FCN, GKOS, ICE, MO, RBA, TXT |
| C21 | 10 | ABR, ADAM, BFAM, CACC, RDDT, RMD, SKYW, SXT, TBBK, VRRM |
| C22 | 10 | AEO, BKE, BURL, GAP, IART, M, ROST, SIG, TJX, URBN |
| C23 | 9 | DD, FISV, FOX, FOXA, GPK, NBIX, PTCT, TNC, ULS |
| C24 | 9 | AKAM, ATEN, CRWD, CVLT, FFIV, FTNT, OKTA, PANW, QLYS |
| C25 | 9 | ADMA, COTY, DLX, ECPG, EPAM, HMN, IPAR, PLMR, RYN |
| C26 | 9 | ACT, ESNT, FAF, FNF, GNW, MTG, NMIH, RDN, STC |
| C27 | 8 | CACI, GD, HII, LHX, LMT, NOC, RTX, VVX |
| C28 | 8 | ANDE, CVS, FIS, IOSP, MCY, TRMB, UFCS, UNM |
| C29 | 8 | CVI, DAR, DINO, MPC, PARR, PBF, PSX, VLO |
| C30 | 8 | EXEL, JAZZ, KRYS, PTGX, ROIV, TGTX, VIR, XNCR |
| C31 | 8 | BCPC, CDP, EGP, FR, PLD, REXR, STAG, TRNO |
| C32 | 8 | ABG, AN, F, GM, GPI, LAD, SAFE, SAH |
| C33 | 8 | FAST, GNL, GWW, JBTM, MWA, SIRI, TPR, WU |
| C34 | 7 | ALNY, BAX, JBSS, NOW, NSP, SCI, SFM |
| C35 | 7 | ALB, CDE, GLD, HL, MOS, NEM, RGLD |
| C36 | 7 | ACHC, APP, ENOV, PGNY, PRVA, USPH, VCEL |
| C37 | 7 | BAH, BIIB, IBM, KBR, LDOS, PSN, SAIC |
| C38 | 7 | CLX, FG, FTDR, MIDD, PPLI, PTON, VNT |
| C39 | 6 | EZPW, FCFS, GGG, HXL, KALU, MSM |
| C40 | 6 | FDXF, GPN, HGV, REGN, SMP, VLTO |
| C41 | 6 | CALX, DT, MTCH, SHC, SYY, ZBRA |
| C42 | 5 | ENPH, FSLR, NXT, RUN, SEDG |
| C43 | 5 | FER, HWKN, ITRI, PNR, THRM |
| C44 | 5 | ABNB, ELAN, SLVM, SOLV, TMDX |
| C45 | 5 | DXC, EFOR, HQY, VEEV, WAY |
| C46 | 5 | DIS, IIPR, LYV, SN, TKO |
| C47 | 5 | AMTM, ANF, DKS, IP, KSS |
| C48 | 5 | CAH, COR, GO, MCK, NHC |
| C49 | 5 | AAP, ACI, AZO, OI, ORLY |
| C50 | 4 | LQDT, SNEX, UGI, WSM |
| C51 | 4 | SHEN, T, TMUS, VZ |
| C52 | 4 | ARWR, CYTK, RCUS, SRPT |
| C53 | 4 | DOCS, EBAY, ETSY, PBI |
| C54 | 4 | BYD, LVS, PENN, WYNN |
| C55 | 4 | FLG, GPC, LKQ, TR |
| C56 | 4 | FRPT, LW, NWL, TDS |
| C57 | 3 | PTC, RXO, VYLR |
| C58 | 3 | GOLF, IFF, OPLN |
| C59 | 3 | AMZN, GOOG, GOOGL |
| C60 | 3 | CORT, ENVA, SLM |
| C61 | 3 | AZTA, REZI, SONO |
| C62 | 3 | AMPH, AMRX, LGND |
| C63 | 3 | AMR, CNR, HCC |
| C64 | 3 | CC, CE, SWKS |
| C65 | 3 | HONA, OLED, VIRT |
| C66 | 3 | BGC, HAS, QDEL |
| C67 | 3 | ALKS, MKTX, WOR |
| C68 | 3 | AMT, CCI, SBAC |
| C69 | 3 | FUN, PRKS, WRBY |
| C70 | 3 | CPAY, FA, WEX |
| C71 | 3 | DXCM, HRL, VSXY |
| C72 | 3 | ACM, BILL, ENR |
| C73 | 3 | CELH, EL, ELF |
| C74 | 3 | PRGO, VTRS, WINA |
| C75 | 3 | ADIG, CTVA, HWC |
| C76 | 3 | CENT, CENTA, MDT |
| C77 | 3 | GSHD, QNST, TRUP |
| C78 | 3 | KFY, RHI, SIGI |
| C79 | 3 | HPQ, RH, TDC |
| C80 | 3 | BJRI, CAKE, CBRL |
| C81 | 3 | CHYM, SEZL, SHOP |
| C82 | 3 | AAPL, MSFT, SCHW |
| C83 | 3 | CMG, FIVE, OLLI |
| C84 | 3 | GEN, MGM, ROL |
| C85 | 3 | CBSH, CPRT, PRGS |
| C86 | 3 | HRB, MMS, MNST |
| C100 | 2 | HUM, UNH |
| C101 | 2 | COCO, HAE |
| C102 | 2 | COKE, COLL |
| C103 | 2 | MSI, UVV |
| C104 | 2 | FMC, MAN |
| C105 | 2 | MRNA, MSGK |
| C106 | 2 | CTAS, UNF |
| C107 | 2 | BA, XYL |
| C108 | 2 | CBOE, CME |
| C109 | 2 | PPC, TSN |
| C110 | 2 | ANIP, VRSN |
| C111 | 2 | UNFI, WLY |
| C112 | 2 | NXST, VSNT |
| C113 | 2 | MCRI, RRR |
| C114 | 2 | DBD, GRMN |
| C115 | 2 | ACIW, DLB |
| C116 | 2 | SHAK, WING |
| C117 | 2 | ASH, MTN |
| C118 | 2 | FLO, JJSF |
| C119 | 2 | CHTR, CMCSA |
| C120 | 2 | EXPO, IDXX |
| C121 | 2 | CAR, VVV |
| C122 | 2 | ADUS, SPNT |
| C123 | 2 | PSMT, XPEL |
| C87 | 2 | CASY, MUSA |
| C88 | 2 | HCI, MAT |
| C89 | 2 | GEF, NPK |
| C90 | 2 | ADM, BG |
| C91 | 2 | CXW, GEO |
| C92 | 2 | AMSF, EIG |
| C93 | 2 | STAA, TXNM |
| C94 | 2 | HIMS, LIF |
| C95 | 2 | ORA, PLAB |
| C96 | 2 | LAUR, TWLO |
| C97 | 2 | CLH, NEU |
| C98 | 2 | HE, SAFT |
| C99 | 2 | EIX, PCG |
| C124 | 1 | MATW |
| C125 | 1 | SLAB |
| C126 | 1 | CF |
| C127 | 1 | MATX |
| C128 | 1 | MPT |
| C129 | 1 | CHEF |
| C130 | 1 | HZN |
| C131 | 1 | PAYO |
| C132 | 1 | SYNA |
| C133 | 1 | PM |
| C134 | 1 | WRLD |
| C135 | 1 | ALHC |
| C136 | 1 | RSI |
| C137 | 1 | LFST |
| C138 | 1 | LNTH |
| C139 | 1 | BRC |
| C140 | 1 | NABL |
| C141 | 1 | WST |
| C142 | 1 | NSSC |
| C143 | 1 | META |
| C144 | 1 | LUMN |
| C145 | 1 | SABR |
| C146 | 1 | EXPD |
| C147 | 1 | CCOI |
| C148 | 1 | PLNT |
| C149 | 1 | BHF |
| C150 | 1 | SCHL |
| C151 | 1 | GME |
| C152 | 1 | REX |
| C153 | 1 | FICO |
| C154 | 1 | PAG |
| C155 | 1 | BTSG |
| C156 | 1 | CHWY |
| C157 | 1 | GT |
| C158 | 1 | NYT |
| C159 | 1 | CNK |
| C160 | 1 | SPHR |
| C161 | 1 | TTWO |
| C162 | 1 | CALM |
| C163 | 1 | DVA |
| C164 | 1 | NAVI |
| C165 | 1 | UTHR |
| C166 | 1 | CART |
| C167 | 1 | CZR |
| C168 | 1 | LTH |
| C169 | 1 | WKC |
| C170 | 1 | TNDM |
| C171 | 1 | DMC |
| C172 | 1 | LRN |
| C173 | 1 | AMC |
| C174 | 1 | SKYD |
| C175 | 1 | LQDA |
| C176 | 1 | MBGL |
| C177 | 1 | ACAD |
| C178 | 1 | UNIT |
| C179 | 1 | PDD |
| C180 | 1 | OPCH |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| PTC | OPCH | 1 | +0.97 | 59 | 60d_ending_2026-12-16 |
| SYNA | OPCH | 2 | +0.87 | 58 | 60d_ending_2026-12-16 |
| RXO | OPCH | 1 | +0.86 | 59 | 60d_ending_2026-12-16 |
| SYNA | PTC | 1 | +0.83 | 59 | 60d_ending_2026-12-16 |
| ADT | VCYT | 5 | -0.82 | 55 | 60d_ending_2026-12-16 |
| EGBN | ADT | 5 | +0.82 | 55 | 60d_ending_2026-12-16 |
| SYNA | RXO | 1 | +0.82 | 59 | 60d_ending_2026-12-16 |
| ADT | ECPG | 5 | +0.81 | 55 | 60d_ending_2026-12-16 |
| OPCH | HAE | 2 | +0.80 | 58 | 60d_ending_2026-12-16 |
| ADT | IDXX | 2 | +0.79 | 58 | 60d_ending_2026-12-16 |
| LIVN | VCYT | 1 | -0.78 | 59 | 60d_ending_2026-12-16 |
| PAG | EGBN | 5 | +0.77 | 55 | 60d_ending_2026-12-16 |
| ADT | RDDT | 1 | -0.77 | 59 | 60d_ending_2026-12-16 |
| VCYT | ADIG | 5 | +0.76 | 55 | 60d_ending_2026-12-16 |
| EGBN | CROX | 5 | +0.76 | 55 | 60d_ending_2026-12-16 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

631389 score(s) have a forward return.

| ticker | contributor | day | cohort | provisional | score | fwd_1d | fwd_1d_date | fwd_5d | fwd_5d_date |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | -1.86% | 2022-01-03 | -8.96% | 2022-01-07 |
| AAPL | rahiakil-grokbot | 2021-12-31 | main | False | +0.44 | +2.50% | 2022-01-03 | -3.04% | 2022-01-07 |
| ABBV | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | +0.01% | 2022-01-03 | -0.38% | 2022-01-07 |
| ABNB | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | +3.72% | 2022-01-03 | -0.26% | 2022-01-07 |
| ABT | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | -1.21% | 2022-01-03 | -3.68% | 2022-01-07 |
| ACGL | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | +0.22% | 2022-01-03 | +1.39% | 2022-01-07 |
| ACN | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | -1.77% | 2022-01-03 | -10.57% | 2022-01-07 |
| ADBE | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | -0.47% | 2022-01-03 | -9.94% | 2022-01-07 |
| ADI | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | +0.79% | 2022-01-03 | -3.94% | 2022-01-07 |
| ADM | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | +0.44% | 2022-01-03 | +3.28% | 2022-01-07 |
| ADP | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | -1.04% | 2022-01-03 | -3.14% | 2022-01-07 |
| ADSK | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | +0.90% | 2022-01-03 | -6.71% | 2022-01-07 |
| AEE | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | -0.48% | 2022-01-03 | -0.87% | 2022-01-07 |
| AEP | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | -0.40% | 2022-01-03 | +2.06% | 2022-01-07 |
| AFL | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | -0.21% | 2022-01-03 | +6.46% | 2022-01-07 |
| AIG | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | +0.93% | 2022-01-03 | +6.82% | 2022-01-07 |
| AIZ | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | +0.26% | 2022-01-03 | +1.85% | 2022-01-07 |
| AJG | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | -1.74% | 2022-01-03 | -2.54% | 2022-01-07 |
| AKAM | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | +0.40% | 2022-01-03 | -5.55% | 2022-01-07 |
| ALB | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | +1.24% | 2022-01-03 | +0.96% | 2022-01-07 |
| ALGN | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | -1.39% | 2022-01-03 | -16.77% | 2022-01-07 |
| ALL | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | +0.53% | 2022-01-03 | +7.05% | 2022-01-07 |
| ALLE | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | -2.33% | 2022-01-03 | -4.39% | 2022-01-07 |
| AMAT | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | +1.63% | 2022-01-03 | -4.16% | 2022-01-07 |
| AMCR | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | -1.08% | 2022-01-03 | +0.92% | 2022-01-07 |
| AMD | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | +4.41% | 2022-01-03 | -8.27% | 2022-01-07 |
| AME | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | -2.29% | 2022-01-03 | -3.17% | 2022-01-07 |
| AMGN | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | +0.76% | 2022-01-03 | +1.03% | 2022-01-07 |
| AMP | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | +0.86% | 2022-01-03 | +5.86% | 2022-01-07 |
| AMT | rahiakil-grokbot | 2021-12-31 | main | False | +0.00 | -2.09% | 2022-01-03 | -8.86% | 2022-01-07 |

![Score against the next session](charts/forward_1d.png)

| contributor | cohort | provisional | calls | sign_aligned_1d | avg_fwd_1d | avg_score | hit_rate_1d |
| --- | --- | --- | --- | --- | --- | --- | --- |
| au-elena-fund | main | False | 13 | 4 | -0.61% | +0.35 | +30.77% |
| au-jordan-retail | main | False | 21 | 16 | +0.19% | +0.15 | +76.19% |
| au-leo-quant | main | False | 22 | 15 | -0.24% | +0.11 | +68.18% |
| au-marcus-fund | main | False | 16 | 13 | +0.58% | +0.05 | +81.25% |
| au-mira-retail | main | False | 12 | 8 | -0.58% | +0.16 | +66.67% |
| au-nina-advanced | main | False | 19 | 12 | -1.09% | +0.07 | +63.16% |
| au-owen-advanced | main | False | 17 | 7 | -0.17% | +0.17 | +41.18% |
| au-priya-quant | main | False | 21 | 12 | -0.15% | +0.03 | +57.14% |
| au-sam-regular | main | False | 16 | 11 | +0.26% | +0.18 | +68.75% |
| rahiakil-grokbot | main | False | 27063 | 1.346e+04 | -0.03% | +0.22 | +49.72% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

632953 usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.

| ticker | sector | contributor | day | score | session_return | fwd_1d | fwd_5d | provisional |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | Health Care | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.76% | -1.86% | -8.96% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2021-12-31 | +0.44 | -0.35% | +2.50% | -3.04% | False |
| ABBV | Health Care | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.39% | +0.01% | -0.38% | False |
| ABNB | Consumer Discretionary | rahiakil-grokbot | 2021-12-31 | +0.00 | -1.36% | +3.72% | -0.26% | False |
| ABT | Health Care | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.18% | -1.21% | -3.68% | False |
| ACGL | Financials | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.27% | +0.22% | +1.39% | False |
| ACN | Information Technology | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.17% | -1.77% | -10.57% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.61% | -0.47% | -9.94% | False |
| ADI | Information Technology | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.57% | +0.79% | -3.94% | False |
| ADM | Consumer Staples | rahiakil-grokbot | 2021-12-31 | +0.00 | +1.09% | +0.44% | +3.28% | False |
| ADP | Industrials | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.42% | -1.04% | -3.14% | False |
| ADSK | Information Technology | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.18% | +0.90% | -6.71% | False |
| AEE | Utilities | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.06% | -0.48% | -0.87% | False |
| AEP | Utilities | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.32% | -0.40% | +2.06% | False |
| AFL | Financials | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.29% | -0.21% | +6.46% | False |
| AIG | Financials | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.21% | +0.93% | +6.82% | False |
| AIZ | Financials | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.69% | +0.26% | +1.85% | False |
| AJG | Financials | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.54% | -1.74% | -2.54% | False |
| AKAM | Information Technology | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.09% | +0.40% | -5.55% | False |
| ALB | Materials | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.25% | +1.24% | +0.96% | False |
| ALGN | Health Care | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.76% | -1.39% | -16.77% | False |
| ALL | Financials | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.03% | +0.53% | +7.05% | False |
| ALLE | Industrials | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.67% | -2.33% | -4.39% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.39% | +1.63% | -4.16% | False |
| AMCR | Materials | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.42% | -1.08% | +0.92% | False |
| AMD | Information Technology | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.86% | +4.41% | -8.27% | False |
| AME | Industrials | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.39% | -2.29% | -3.17% | False |
| AMGN | Health Care | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.66% | +0.76% | +1.03% | False |
| AMP | Financials | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.10% | +0.86% | +5.86% | False |
| AMT | Real Estate | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.47% | -2.09% | -8.86% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2021-12-31 | +0.26 | -1.14% | +2.21% | -2.50% | False |
| ANET | Information Technology | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.42% | -1.05% | -9.93% | False |
| AON | Financials | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.24% | -2.44% | -5.92% | False |
| AOS | Industrials | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.66% | -2.66% | -3.15% | False |
| APA | Energy | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.63% | +4.35% | +10.34% | False |
| APD | Materials | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.62% | -2.78% | -2.25% | False |
| APH | Information Technology | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.51% | -1.10% | -6.11% | False |
| APO | Financials | rahiakil-grokbot | 2021-12-31 | +0.00 | -0.84% | -1.24% | -4.79% | False |
| APP | Communication Services | rahiakil-grokbot | 2021-12-31 | +0.00 | +0.29% | +0.13% | -14.65% | False |
| APTV | Consumer Discretionary | rahiakil-grokbot | 2021-12-31 | +0.00 | +1.11% | +0.65% | +2.74% | False |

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
| close_mismatch | 42 |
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
| close_mismatch | AMD 2026-12-15 | Report close 408.5000 and yahoo_chart_v8 close 415.7900 differ by 1.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | ARM 2026-12-09 | Report close 153.4300 and yahoo_chart_v8 close 161.1400 differ by 4.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | BA 2026-11-25 | Report close 167.2400 and yahoo_chart_v8 close 164.5300 differ by 1.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | BAC 2026-12-03 | Report close 46.6500 and yahoo_chart_v8 close 47.4900 differ by 1.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | CBSH 2026-11-25 | Report close 51.4500 and yahoo_chart_v8 close 54.0200 differ by 4.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | CBSH 2026-11-27 | Report close 51.5800 and yahoo_chart_v8 close 54.1600 differ by 4.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | COIN 2026-12-09 | Report close 98.6700 and yahoo_chart_v8 close 107.3900 differ by 8.1%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | COIN 2026-12-15 | Report close 94.6900 and yahoo_chart_v8 close 90.3000 differ by 4.9%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | DIS 2026-12-15 | Report close 132.2100 and yahoo_chart_v8 close 129.7200 differ by 1.9%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | GE 2026-12-09 | Report close 334.7100 and yahoo_chart_v8 close 346.1200 differ by 3.3%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | GE 2026-12-15 | Report close 338.4000 and yahoo_chart_v8 close 329.1500 differ by 2.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | INTC 2026-12-15 | Report close 51.8600 and yahoo_chart_v8 close 51.3200 differ by 1.1%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | IWM 2026-12-15 | Report close 260.9200 and yahoo_chart_v8 close 256.5700 differ by 1.7%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | JPM 2026-11-25 | Report close 322.9600 and yahoo_chart_v8 close 316.7400 differ by 2.0%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | JPM 2026-12-15 | Report close 294.0900 and yahoo_chart_v8 close 290.4100 differ by 1.3%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | META 2026-11-25 | Report close 628.9600 and yahoo_chart_v8 close 609.8900 differ by 3.1%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | MSFT 2026-12-15 | Report close 428.1900 and yahoo_chart_v8 close 422.2800 differ by 1.4%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | MSTR 2026-12-03 | Report close 64.7300 and yahoo_chart_v8 close 70.9600 differ by 8.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | MSTR 2026-12-15 | Report close 59.0500 and yahoo_chart_v8 close 56.7600 differ by 4.0%. Returns use the market bar. | yahoo_chart_v8 |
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
| close_mismatch | SOFI 2026-12-15 | Report close 12.4500 and yahoo_chart_v8 close 12.0400 differ by 3.4%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | TSLA 2026-12-09 | Report close 364.7000 and yahoo_chart_v8 close 349.0200 differ by 4.5%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | TSM 2026-12-09 | Report close 337.6400 and yahoo_chart_v8 close 341.4300 differ by 1.1%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | UBER 2026-12-15 | Report close 60.2300 and yahoo_chart_v8 close 57.6100 differ by 4.5%. Returns use the market bar. | yahoo_chart_v8 |

2575 further issue row(s) are in the graph and in `ingest_log.json`.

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
