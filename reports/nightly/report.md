# Agents Unite graph report

Generated 2026-12-10 23:52 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | 2e776c1a71ee |

Price window requested: 2021-06-17 to 2026-12-11. Yahoo chart bars loaded for 1513 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **NaT**.

## Analysis notes

- Stored 124672 of 1136278 eligible correlation pairs. Pairs with absolute rho below 0.50 are omitted, except the 15 highest and 10 lowest. The median uses every eligible pair. Clusters use the full matrix.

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

Window `60d_ending_2026-12-10` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.23. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.
Stored correlation edges: 124672 of 1136278 eligible pairs. Absolute rho below 0.50 is omitted, except the 15 highest and the 10 lowest. The median uses every eligible pair, and clusters use the full matrix.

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
| STX | WDC | +0.98 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| D | NEE | +0.98 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| AMAT | LRCX | +0.96 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| ARW | AVT | +0.96 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| DAL | UAL | +0.96 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| QQQ | SPY | +0.96 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| ACLS | VECO | +0.96 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| COHU | GIS | -0.69 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| ECPG | VCYT | -0.69 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| AWK | TTMI | -0.69 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| GIS | VIAV | -0.70 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| TTMI | WTRG | -0.70 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| GIS | KEYS | -0.71 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| FORM | GIS | -0.71 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| ADT | NOW | -0.72 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| EPAM | VCYT | -0.73 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |
| GIS | TTMI | -0.74 | 60 | 60d_ending_2026-12-10 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 291 | AAT, ABCB, ADNT, AIZ, ALGN, ALLE, ALV, AMCR, AMP, AOS, APAM, APD, APO, APTV, ARES, ASB, ASO, ATR, AUB, AVNT, AVY, AWI, AX, AXTA, BAC, BALL, BANC, BANF, BANR, BBT, BBY, BC, BCC, BKNG, BKU, BLK, BMI, BNY, BOH, BX, BXP, C, CARG, CASH, CATY, CBRE, CBSH, CBT, CBU, CCK, CCS, CFFN, CFG, CFR, CG, CHCO, CNM, CNO, CNS, COLB, CPF, CRBG, CRH, CSL, CSW, CSX, CURB, CUZ, CVBF, CVCO, CWK, DCOM, DECK, DEI, DFH, DHI, DORM, EBC, ECL, EGBN, EMN, EQH, EVR, EVTC, EWBC, EXP, EXPE, FBIN, FBK, FBNC, FBP, FCF, FFBC, FFIN, FHB, FHI, FHN, FIBK, FITB, FNB, FND, FOUR, FTV, FUL, FULT, GATX, GBCI, GBX, GFF, GIII, GL, GNL, GNTX, GPC, GRBK, HAFC, HAYW, HBAN, HCSG, HD, HFWA, HIW, HLI, HLNE, HNI, HOMB, HOPE, HSIC, HTH, IBOC, IBP, IIPR, INDB, ITW, JEF, JHX, JLL, JOE, JPM, JXN, KAI, KBH, KDP, KEY, KKR, KNF, KRC, KTB, KWR, LAZ, LCII, LEA, LEN, LGIH, LKFN, LNC, LOW, LPX, LULU, LZB, MA, MAS, MBC, MBIN, MC, MET, MHK, MHO, MLKN, MLM, MMM, MRP, MSA, MTB, MTH, MTX, NBHC, NBTB, NDAQ, NIC, NKE, NSC, NTRS, NVR, NVST, NWBI, NX, OC, OFG, OMC, ONB, OSK, OTIS, OTTR, OZK, PATK, PB, PFBC, PFG, PFS, PHM, PII, PIPR, PJT, PNC, PNFP, POOL, POST, PPG, PRI, PRK, PRU, PVH, PYPL, PZZA, R, RF, RGA, RH, RJF, RNST, RPM, SBCF, SBH, SBSI, SBUX, SCL, SF, SFBS, SFNC, SGI, SHW, SKY, SLG, SLGN, SMG, SMPL, SON, SSB, SSD, STBA, STT, SWK, TFC, TFIN, THO, TMP, TOL, TOST, TREX, TRMK, TRN, TROW, TRST, TTC, UA, UAA, UBER, UBSI, UCB, UFPI, ULTA, UMBF, UNP, USB, V, VFC, VLY, VMC, VNO, VOYA, VRTS, WABC, WAFD, WAL, WD, WDFC, WFC, WGO, WHR, WOR, WSBC, WSFS, WTFC, WWW, WY, XRAY, XYZ, YELP, YETI, ZION |
| C02 | 241 | AA, AAMI, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AGX, AIN, AIT, AKAM, ALAB, ALGM, AMAT, AMD, AME, AMG, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ASTE, ATEN, ATI, AVAV, AVGO, AVT, AZZ, BDC, BE, BEN, BHE, BWA, BWXT, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, COIN, CR, CRS, CRWV, CSCO, CTS, CW, DDOG, DELL, DGII, DIOD, DLR, DNOW, DOCN, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EPAC, EQIX, ESE, ESI, ETN, EXTR, FCX, FELE, FIX, FLEX, FLR, FLS, FN, FORM, GEV, GLW, GNRC, GS, GTES, GVA, HLIT, HOOD, HPE, HRMY, HUBB, HWM, HXL, IBKR, ICHR, IESC, IEX, INTC, IPGP, IR, IRDM, IRM, ITT, IVZ, IWM, JBL, JCI, KEYS, KGS, KLAC, KLIC, KMT, KN, KRMN, KTOS, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, LUMN, MARA, MCHP, MIR, MKSI, MLI, MOG.A, MP, MPWR, MRCY, MRVL, MS, MSTR, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NSIT, NTAP, NTNX, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, P, PDFS, PENG, PH, PI, PLTR, PLUS, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SEI, SITM, SMCI, SMTC, SNDK, SNPS, SNX, SOFI, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STX, SXI, TDY, TEL, TER, TEX, TKR, TLN, TPC, TSLA, TSM, TT, TTMI, TWLO, TXN, UCTT, URI, UTI, VCTR, VECO, VIAV, VICR, VMI, VRT, VSAT, VSH, VST, WAB, WCC, WDC, WS, WSC, WT, WWD |
| C03 | 145 | ACGL, ADC, ADP, AEE, AFG, AFL, AGO, AHR, AIG, AJG, AKR, ALL, AMH, AON, ATO, AVA, AWK, AWR, BF.B, BFS, BRO, BRX, CAG, CB, CCEP, CHD, CINF, CL, CMS, COLM, COST, CPB, CPK, CPT, CSGP, CSR, CTRE, CUBE, CWST, CWT, D, DOC, DTE, DUK, ED, EFX, EG, EHC, ELS, EPR, EPRT, ERIE, ES, ESS, EVRG, EXC, EXR, FCPT, FE, FIZZ, FRT, FTDR, GIS, GLPI, GTY, HIG, HR, HSY, IDA, INVH, IRT, IVT, JBGS, KFY, KHC, KIM, KMB, KNSL, KO, KRG, L, LNT, LTC, MAA, MAC, MDLZ, MGEE, MKC, MO, MRSH, MSEX, NEE, NHI, NJR, NNN, NTST, NWN, O, OGE, OGS, OHI, ORI, PAYX, PECO, PEP, PG, PGR, POR, PPL, PSA, REG, REYN, RLI, RNR, ROP, RSG, RYAN, SBRA, SJM, SKT, SO, SPG, SR, STZ, SUI, THG, TRU, TRV, TSCO, TYL, UDR, UE, UTL, VICI, VMRK, VTR, WEC, WELL, WM, WMT, WPC, WRB, WTRG, WTW, XEL |
| C04 | 53 | AAL, AIR, ALGT, ALK, ALSN, APLE, ATMU, AYI, CALY, CARR, CCL, CHH, CVNA, CWEN, CXT, DAL, DASH, DCI, DOV, DRH, ESAB, FERG, FOXF, FSS, GE, H, HASI, HLT, HON, HST, IDCC, J, JBLU, LUV, MAR, NCLH, OSIS, PEB, PHIN, PK, RCL, RHP, SARO, SEIC, SHO, SNA, TDG, TNL, UAL, USLM, VSEC, WH, XHR |
| C05 | 46 | AM, APA, BKR, CHRD, COP, CRC, CRGY, CVX, DOW, DTM, DVN, EOG, FANG, FTI, HAL, HP, INSW, INVX, KMI, KNTK, LPG, LYB, MGY, MTDR, MUR, NE, NOG, NOV, OII, OKE, OVV, OXY, PR, PTEN, RES, SLB, SM, TALO, TDW, TRGP, VNOM, VTOL, WFRD, WHD, WMB, XOM |
| C06 | 44 | ACN, ADBE, ADSK, AGYS, APPF, BLKB, BSY, CME, CNXC, CRM, CTSH, CXM, DOCS, DXC, EFOR, EXLS, EXPO, FDS, G, GDDY, GWRE, HQY, HSTM, HUBS, ICE, INTU, IT, LZ, MANH, MCO, MORN, MSCI, PATH, PAYC, PCTY, PEGA, QTWO, SPGI, TRI, UPWK, VEEV, VYX, WAY, WDAY |
| C07 | 38 | ABM, ABT, AHCO, BDX, BMY, BRK.B, CDW, CI, CNMD, CON, COO, DUOL, EW, GEHC, GHC, HCA, ISRG, JKHY, KD, LIVN, LMAT, LYFT, MCD, MD, MMSI, OMCL, PFGC, PODD, STE, SYK, TFX, THC, UFPT, UHS, USFD, YOU, YUM, ZBH |
| C08 | 26 | BROS, CNXN, CVSA, DAVE, GTM, INVA, LOPE, MDU, MELI, NTCT, NWS, NWSA, PAHC, PBH, PRDO, RELY, RL, ROAD, ROCK, SCSC, SHOO, STRA, TRIP, VCYT, WMS, ZTS |
| C09 | 21 | ARCB, CHRW, FDX, GXO, HTLD, HUBG, JBHT, KNX, LSTR, MRTN, ODFL, PCAR, RUSHA, SAFT, SAIA, SNDR, UPS, WERN, WTS, XPO, ZWS |
| C10 | 20 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MRNA, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C11 | 15 | AGCO, ALG, CC, CE, CNH, CRUS, DCH, DE, GEF, IP, LNN, PKG, SW, SWKS, VGNT |
| C12 | 15 | AGNT, ALRM, AMN, AORT, ARLO, AXON, BL, DKNG, GMED, HALO, INGR, KOP, TILE, WLK, ZD |
| C13 | 15 | ABBV, AMGN, BMRN, DG, DLTR, EPC, GILD, GO, INCY, JNJ, LLY, MRK, PFE, TGT, VRTX |
| C14 | 13 | ADMA, APP, COTY, CPAY, DLX, ECPG, ENOV, HMN, IPAR, RYN, USPH, VCEL, VNT |
| C15 | 13 | AGNC, ARE, ARR, BXMT, CDP, DEA, EFC, FBRT, NLY, NXRT, PMT, RITM, STWD |
| C16 | 12 | ADT, BOOT, CHDN, CROX, DFIN, FCN, GKOS, KMPR, PRG, RBA, TXT, UPBD |
| C17 | 10 | ABR, ADAM, BFAM, CACC, HPQ, RDDT, RMD, SKYW, SXT, TBBK |
| C18 | 10 | AEO, BKE, BURL, CRI, FIVE, GAP, M, OLLI, ROST, TJX |
| C19 | 9 | ACT, ESNT, FAF, FNF, GNW, MTG, NMIH, RDN, STC |
| C20 | 9 | AEP, APOG, CNP, ETR, NI, PEG, PNW, SRE, SWX |
| C21 | 8 | ALKS, ARWR, CYTK, KRYS, PTGX, RCUS, SRPT, TGTX |
| C22 | 8 | ANDE, CVS, FIS, IOSP, MCY, TRMB, UFCS, UNM |
| C23 | 8 | CVI, DAR, DINO, MPC, PARR, PBF, PSX, VLO |
| C24 | 8 | AR, CNX, CRK, EQT, EXE, GPOR, NFG, RRC |
| C25 | 8 | ALNY, BAX, HTO, JBSS, NOW, NSP, SCI, SFM |
| C26 | 8 | CACI, GD, HII, LHX, LMT, NOC, RTX, VVX |
| C27 | 8 | BNL, BYD, GOLF, HOG, MCRI, PENN, RRR, SAFE |
| C28 | 8 | BCPC, EGP, FAST, GWW, PLD, REXR, STAG, TRNO |
| C29 | 8 | BCO, BSX, DBD, GRMN, LII, NATL, PEN, WSO |
| C30 | 7 | DD, EXEL, JAZZ, NBIX, PTCT, TNC, ULS |
| C31 | 7 | ALB, CDE, GLD, HL, MOS, NEM, RGLD |
| C32 | 7 | CRWD, CVLT, FFIV, FTNT, OKTA, PANW, QLYS |
| C33 | 7 | CALX, DT, MTCH, SHC, SHOP, SYY, ZBRA |
| C34 | 7 | EEFT, JBTM, MIDD, MWA, PTON, TPR, WU |
| C35 | 6 | ABNB, CHYM, ELAN, SLVM, STEP, TMDX |
| C36 | 6 | EZPW, FCFS, FR, GGG, KALU, MSM |
| C37 | 6 | FIVN, IBM, NABL, RNG, TDC, VSTS |
| C38 | 6 | FDXF, GPN, HGV, REGN, SMP, VLTO |
| C39 | 6 | LAMR, LQDT, OUT, SNEX, UGI, WSM |
| C40 | 6 | ALLY, AXP, BFH, COF, MMI, SYF |
| C41 | 5 | ENPH, FSLR, NXT, RUN, SEDG |
| C42 | 5 | FER, HWKN, ITRI, PNR, THRM |
| C43 | 5 | BAH, KBR, LDOS, PSN, SAIC |
| C44 | 5 | CNC, ELV, HUM, MOH, UNH |
| C45 | 5 | CHE, EAT, ENSG, OSW, WEN |
| C46 | 5 | ABG, AN, GPI, LAD, SAH |
| C47 | 5 | AMTM, ANF, DKS, KSS, MZTI |
| C48 | 5 | AAP, ACI, AZO, OI, ORLY |
| C49 | 5 | DPZ, HRB, MMS, MNST, WMG |
| C50 | 5 | FLG, LKQ, SLM, TR, VC |
| C51 | 4 | FG, ROIV, VIR, XNCR |
| C52 | 4 | AZTA, CRSR, REZI, SONO |
| C53 | 4 | AMR, BTU, CNR, HCC |
| C54 | 4 | AESI, EXPD, KEX, TPL |
| C55 | 4 | EPAM, PGNY, PLMR, VRSK |
| C56 | 4 | CART, CUBI, RHI, SIGI |
| C57 | 4 | FISV, FOX, FOXA, GPK |
| C58 | 4 | DIS, NFLX, NXST, VSNT |
| C59 | 4 | BR, CHTR, CMCSA, CPRT |
| C60 | 4 | CAH, COR, MCK, NHC |
| C61 | 4 | BJRI, CAKE, DRI, TXRH |
| C62 | 4 | CZR, LYV, SIRI, SN |
| C63 | 4 | FRPT, LW, NWL, TDS |
| C64 | 4 | IDXX, LVS, SOLV, WYNN |
| C65 | 3 | AMC, CNK, MSGK |
| C66 | 3 | AMPH, AMRX, LGND |
| C67 | 3 | CELH, EL, ELF |
| C68 | 3 | DAN, MFP, NPK |
| C69 | 3 | HONA, OLED, VIRT |
| C70 | 3 | PTC, RXO, VYLR |
| C71 | 3 | AMZN, GOOG, GOOGL |
| C72 | 3 | FUN, PRKS, WRBY |
| C73 | 3 | T, TMUS, VZ |
| C74 | 3 | AMT, CCI, SBAC |
| C75 | 3 | DXCM, HRL, VSXY |
| C76 | 3 | ACM, BILL, ENR |
| C77 | 3 | BJ, KR, PM |
| C78 | 3 | ADIG, CTVA, HWC |
| C79 | 3 | DMC, ICUI, LRN |
| C80 | 3 | CTAS, SPSC, UNF |
| C81 | 3 | GSHD, QNST, TRUP |
| C82 | 3 | BOX, DBX, DOCU |
| C83 | 3 | ASTH, DVA, STAA |
| C84 | 3 | LIN, PRGS, RDNT |
| C85 | 3 | CENT, CENTA, MDT |
| C86 | 3 | EYE, MBGL, TTEK |
| C87 | 3 | CAVA, CMG, TKO |
| C88 | 3 | GEN, MGM, ROL |
| C89 | 3 | HE, KMX, WINA |
| C90 | 3 | BBWI, TNDM, URBN |
| C100 | 2 | PDD, VVV |
| C101 | 2 | PLNT, SEZL |
| C102 | 2 | ACHC, PRVA |
| C103 | 2 | COKE, COLL |
| C104 | 2 | COCO, HAE |
| C105 | 2 | ANIP, VRSN |
| C106 | 2 | FMC, MAN |
| C107 | 2 | PPC, TSN |
| C108 | 2 | HCI, MAT |
| C109 | 2 | ALHC, RSI |
| C110 | 2 | AMSF, EIG |
| C111 | 2 | ADUS, SPNT |
| C112 | 2 | DGX, LH |
| C113 | 2 | ACIW, DLB |
| C114 | 2 | BGC, PSMT |
| C115 | 2 | CCOI, SHEN |
| C116 | 2 | UNFI, WLY |
| C117 | 2 | AAPL, MSFT |
| C118 | 2 | F, GM |
| C119 | 2 | BA, XYL |
| C120 | 2 | EBAY, ETSY |
| C121 | 2 | HAS, PBI |
| C122 | 2 | FA, WEX |
| C123 | 2 | PRSU, VAC |
| C124 | 2 | ENVA, WRLD |
| C125 | 2 | EIX, PCG |
| C126 | 2 | ASH, MTN |
| C127 | 2 | SHAK, WING |
| C128 | 2 | IART, SIG |
| C129 | 2 | FLO, JJSF |
| C130 | 2 | CLX, PPLI |
| C91 | 2 | PRGO, VTRS |
| C92 | 2 | CORT, SUPN |
| C93 | 2 | HIMS, LIF |
| C94 | 2 | CLH, NEU |
| C95 | 2 | ORA, PLAB |
| C96 | 2 | CASY, MUSA |
| C97 | 2 | IFF, OPLN |
| C98 | 2 | CXW, GEO |
| C99 | 2 | ADM, BG |
| C131 | 1 | SKYD |
| C132 | 1 | SPHR |
| C133 | 1 | GME |
| C134 | 1 | WST |
| C135 | 1 | BTSG |
| C136 | 1 | NSSC |
| C137 | 1 | META |
| C138 | 1 | BHF |
| C139 | 1 | SABR |
| C140 | 1 | BRC |
| C141 | 1 | REX |
| C142 | 1 | SYNA |
| C143 | 1 | SCHL |
| C144 | 1 | CF |
| C145 | 1 | MATX |
| C146 | 1 | MPT |
| C147 | 1 | CHEF |
| C148 | 1 | UNIT |
| C149 | 1 | LNTH |
| C150 | 1 | LTH |
| C151 | 1 | WKC |
| C152 | 1 | INSP |
| C153 | 1 | MSI |
| C154 | 1 | UVV |
| C155 | 1 | ACAD |
| C156 | 1 | TTWO |
| C157 | 1 | BIIB |
| C158 | 1 | NYT |
| C159 | 1 | MKTX |
| C160 | 1 | CBOE |
| C161 | 1 | FICO |
| C162 | 1 | PAG |
| C163 | 1 | CBRL |
| C164 | 1 | VRRM |
| C165 | 1 | XPEL |
| C166 | 1 | LFST |
| C167 | 1 | GT |
| C168 | 1 | LAUR |
| C169 | 1 | UTHR |
| C170 | 1 | SCHW |
| C171 | 1 | TXNM |
| C172 | 1 | PINS |
| C173 | 1 | LQDA |
| C174 | 1 | QDEL |
| C175 | 1 | CALM |
| C176 | 1 | HZN |
| C177 | 1 | NAVI |
| C178 | 1 | CAR |
| C179 | 1 | CRVL |
| C180 | 1 | CHWY |
| C181 | 1 | OGN |
| C182 | 1 | OPCH |
| C183 | 1 | MATW |
| C184 | 1 | SLAB |
| C185 | 1 | PAYO |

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
| PAG | EGBN | 5 | +0.78 | 55 | 60d_ending_2026-12-10 |
| ADT | IDXX | 2 | +0.78 | 58 | 60d_ending_2026-12-10 |
| IOSP | ECPG | 1 | -0.78 | 59 | 60d_ending_2026-12-10 |
| SYNA | RXO | 1 | +0.78 | 59 | 60d_ending_2026-12-10 |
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
| au-elena-fund | main | False | 10 | 3 | -0.59% | +0.42 | +30.00% |
| au-jordan-retail | main | False | 15 | 11 | +0.21% | +0.28 | +73.33% |
| au-leo-quant | main | False | 17 | 12 | +0.22% | +0.27 | +70.59% |
| au-marcus-fund | main | False | 13 | 11 | +0.68% | +0.17 | +84.62% |
| au-mira-retail | main | False | 8 | 5 | -0.22% | +0.47 | +62.50% |
| au-nina-advanced | main | False | 13 | 8 | -0.18% | +0.27 | +61.54% |
| au-owen-advanced | main | False | 12 | 4 | -0.28% | +0.14 | +33.33% |
| au-priya-quant | main | False | 15 | 12 | -1.11% | +0.14 | +80.00% |
| au-sam-regular | main | False | 12 | 10 | +0.70% | +0.22 | +83.33% |
| rahiakil-grokbot | main | False | 26160 | 1.31e+04 | +0.00% | +0.22 | +50.08% |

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
