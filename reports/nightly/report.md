# Agents Unite graph report

Generated 2026-12-02 22:19 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | 279644e5f20b |

Price window requested: 2023-08-10 to 2026-12-03. Yahoo chart bars loaded for 1511 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **NaT**.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 349643 |
| Batch cohort (open batch/ ref) | 0 |
| Main cohort | 349643 |
| Provisional (not on main) | 0 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 349637 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 1593 | 349643 |

## Batch sentiment

No usable batch sentiment rows for the focus session.

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

No theme hits on the focus session.

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Financials | Industrials | Regulation | 2024-04-03 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2024-04-05 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2024-04-22 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2024-06-03 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2024-06-10 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2024-08-16 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2024-09-10 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2024-10-02 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2024-11-06 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2024-11-12 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2024-11-26 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2024-12-10 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2024-12-31 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2025-01-28 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2025-02-20 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2025-04-07 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2025-04-08 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2025-04-10 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2025-04-15 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2025-04-28 | 2026-11-30 | 6460 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

No co-mentions on the focus session.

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
| C01 | 344 | AAP, AAT, ABCB, ADC, AGNC, AHR, AIZ, AKR, ALGN, ALLE, ALLY, AMCR, AMH, AMP, AOS, APAM, APO, ARE, ARES, ARR, ASB, ATR, AUB, AVNT, AVY, AWI, AX, AXP, AXTA, AZO, BAC, BALL, BANC, BANF, BANR, BBT, BC, BEN, BFS, BKU, BLK, BMI, BNL, BNY, BOH, BRC, BROS, BRX, BX, BXMT, BXP, C, CARR, CASH, CATY, CBRE, CBU, CCK, CCS, CFFN, CFG, CFR, CG, CHCO, CLX, CNS, COLB, COLM, CPF, CPT, CRBG, CRH, CSL, CSW, CTRE, CUBE, CUBI, CURB, CUZ, CVBF, CVCO, CWK, DCOM, DEA, DECK, DEI, DFH, DG, DHI, DLTR, DOC, DPZ, EBC, ECL, EFC, EGBN, ELS, EMN, EPC, EPR, EPRT, EQH, ESS, EVR, EWBC, EXP, EXR, FBK, FBNC, FBP, FBRT, FCF, FCPT, FERG, FFBC, FFIN, FHB, FHI, FHN, FIBK, FITB, FNB, FND, FRT, FTV, FUL, FULT, GBCI, GFF, GIII, GLPI, GO, GRBK, GS, GTY, HAFC, HBAN, HCSG, HD, HFWA, HGV, HIW, HLI, HLNE, HNI, HOMB, HON, HOPE, HR, HTH, IBP, ICUI, IIPR, INDB, INVH, IRT, ITW, IVT, IVZ, J, JEF, JHX, JLL, JOE, JPM, JXN, KAI, KBH, KEY, KIM, KKR, KNF, KRC, KRG, KTB, KWR, LAZ, LEN, LGIH, LKFN, LNC, LOW, LPX, LTC, LZB, MAA, MAC, MAS, MBC, MBIN, MC, MCD, MD, MDU, MET, MHK, MHO, MLKN, MLM, MMI, MMM, MRP, MS, MTB, MTH, MTX, NBHC, NBTB, NDAQ, NHI, NIC, NKE, NLY, NNN, NTRS, NTST, NVR, NVST, NWBI, NX, O, OC, OFG, OHI, OMC, ONB, ORLY, OZK, PATK, PB, PCAR, PECO, PFBC, PFG, PFGC, PFS, PHM, PII, PIPR, PJT, PMT, PNC, PNFP, POOL, PPG, PRG, PRK, PRU, PSA, PVH, PZZA, R, REG, RELY, RF, RH, RITM, RJF, RL, RNST, ROAD, ROCK, RPM, SBCF, SBH, SBRA, SBSI, SBUX, SCHW, SCL, SF, SFBS, SFNC, SGI, SHOO, SHW, SKT, SKY, SLG, SLGN, SMG, SMP, SON, SPG, SSB, SSD, STBA, STT, STWD, SUI, SWK, TFC, TFIN, TGT, THO, TMP, TOL, TREX, TRMK, TROW, TRST, TSCO, UA, UAA, UBSI, UCB, UDR, UE, UFPI, UMBF, UPBD, USB, USFD, USLM, VCTR, VFC, VICI, VLY, VMC, VMRK, VNO, VOYA, VRTS, VTR, WABC, WAFD, WAL, WD, WDFC, WELL, WFC, WGO, WHR, WMS, WPC, WSBC, WSFS, WTFC, WWW, WY, XRAY, YETI, YUM, ZION |
| C02 | 232 | AA, AAMI, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AESI, AGX, AIT, ALAB, ALGM, AMAT, AMD, AME, AMG, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ATI, AVAV, AVGO, AVT, AZZ, BDC, BE, BHE, BWA, BWXT, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, COIN, CR, CRS, CRWV, CSCO, CTS, CW, DCI, DDOG, DELL, DGII, DIOD, DLR, DNOW, DOCN, DOV, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EQIX, ESE, ESI, ETN, EXTR, FCX, FELE, FIX, FLEX, FLR, FLS, FN, FORM, GEV, GLW, GNRC, GTES, GVA, HLIT, HOOD, HPE, HRMY, HUBB, HWM, IBKR, ICHR, IDCC, IESC, IEX, INTC, IPGP, IR, IRDM, IRM, ITT, JBL, JCI, KEX, KEYS, KGS, KLAC, KLIC, KMT, KN, KRMN, KTOS, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, MARA, MCHP, META, MIR, MKSI, MLI, MOG.A, MP, MPWR, MRCY, MRVL, MSTR, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NTAP, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, OSIS, P, PDFS, PENG, PH, PI, PLAB, PLTR, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SEI, SITM, SLAB, SMCI, SMTC, SNDK, SNPS, SNX, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STX, SXI, TDY, TEL, TER, TKR, TLN, TPC, TSLA, TSM, TT, TTMI, TWLO, TXN, UCTT, URI, VECO, VIAV, VICR, VMI, VRT, VSAT, VSH, VST, WAB, WCC, WDC, WS, WSC, WT, WTS, WWD |
| C03 | 88 | ACGL, ACI, AEE, AEP, AFG, AFL, ALL, ATO, AVA, AWK, AWR, BF.B, BJ, CAG, CB, CCEP, CHD, CINF, CL, CMS, CNP, COST, CPB, CPK, CWST, CWT, D, DTE, DUK, ED, EG, ES, ETR, EVRG, EXC, FE, FIZZ, GIS, HIG, HSY, IDA, JBGS, KDP, KHC, KMB, KNSL, KO, KR, L, LNT, MDLZ, MKC, MSEX, MZTI, NEE, NI, NJR, NWN, OGE, OGS, ORI, OTIS, PEG, PEP, PG, PGR, PNW, POR, POST, PPL, REYN, RNR, RSG, SJM, SO, SR, SRE, STZ, SWX, THG, TRV, UTL, WEC, WM, WMT, WRB, WTRG, XEL |
| C04 | 62 | ACN, ADBE, ADP, ADSK, AGYS, AJG, AON, APPF, BLKB, BR, BRO, CNXC, CPRT, CRM, CTSH, CXM, DOCU, DXC, EEFT, EFOR, EFX, ERIE, EVTC, EXLS, EXPO, FA, FDS, G, GDDY, GWRE, HRB, HUBS, ICE, INTU, IT, KFY, MA, MANH, MCO, MORN, MRSH, MSCI, PATH, PAYX, PCTY, PEGA, QTWO, RLI, ROP, RYAN, SPGI, TOST, TRI, TRU, TYL, UPWK, V, VYX, WDAY, WEX, WTW, WU |
| C05 | 47 | AAL, AIN, AIR, ALGT, ALK, ALSN, APLE, ATMU, AYI, CALY, CCL, CHH, CVNA, DAL, DRH, EPAC, ESAB, FER, FOXF, FSS, GE, H, HLT, HST, JBLU, KMX, LUV, MAR, NCLH, PEB, PHIN, PK, PRSU, RCL, RHP, SARO, SHO, SNA, SOFI, TDG, TNL, UAL, VAC, VSEC, WH, WOR, XHR |
| C06 | 35 | ABT, AHCO, BDX, BKNG, BRK.B, CARG, CHWY, CNM, CNMD, CON, DIS, DUOL, GEHC, HCA, ISRG, KD, LIVN, LMAT, LYFT, MDT, NFLX, OMCL, PODD, RDNT, SIRI, STE, SYK, TFX, THC, UFPT, UHS, XYZ, YELP, YOU, ZBH |
| C07 | 34 | APA, CF, CHRD, COP, CRC, CRGY, CVI, CVX, DAR, DINO, DOW, DVN, EOG, FANG, INSW, LPG, LYB, MGY, MPC, MTDR, MUR, NOG, OVV, OXY, PARR, PBF, PR, PSX, PTEN, SM, TALO, VLO, VNOM, XOM |
| C08 | 22 | AM, BKR, DTM, FTI, HAL, HP, INVX, KMI, KNTK, NE, NOV, OII, OKE, RES, SLB, TDW, TPL, TRGP, VTOL, WFRD, WHD, WMB |
| C09 | 20 | CNXN, CVSA, EXPE, HQY, HSTM, INVA, LOPE, LZ, NTCT, NWS, NWSA, PAHC, PAYC, PBH, PRDO, SCSC, STRA, TRIP, VCYT, ZTS |
| C10 | 19 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C11 | 19 | ARCB, CHRW, FDX, FFIV, GXO, HTLD, HUBG, JBHT, KNX, LSTR, MRTN, ODFL, RUSHA, SAIA, SNDR, UPS, WERN, XPO, ZWS |
| C12 | 14 | BBY, BJRI, BOOT, CAKE, CAVA, CMG, CRI, DRI, FIVE, LULU, OLLI, SHAK, TXRH, ULTA |
| C13 | 12 | APP, COTY, CPAY, DLX, ENOV, HMN, IPAR, PRVA, RYN, SEZL, USPH, VCEL |
| C14 | 12 | AGNT, ALRM, AMN, AORT, ARLO, AXON, BL, GMED, HALO, KOP, TILE, ZD |
| C15 | 12 | ABBV, AMGN, BIIB, BMRN, BMY, GILD, INCY, JNJ, LLY, MRK, PFE, VRTX |
| C16 | 11 | BCO, BSX, CSGP, DBD, GRMN, LII, NATL, OI, PEN, PSMT, WSO |
| C17 | 10 | ABR, ADAM, BFAM, CACC, MMSI, RDDT, RMD, SKYW, SXT, VRRM |
| C18 | 10 | CALX, CBT, DT, HSIC, MSA, OTTR, SHC, SHOP, SYY, ZBRA |
| C19 | 10 | AGCO, ALG, ASTE, CNH, CNO, DE, LNN, OSK, TEX, TTC |
| C20 | 10 | ADNT, ALV, APTV, CC, DCH, F, GM, GNTX, LEA, VGNT |
| C21 | 10 | DASH, DAVE, DOCS, ETSY, FOUR, GTM, MELI, PINS, PYPL, UBER |
| C22 | 9 | CACI, GD, HII, LHX, LMT, NOC, RTX, SAIC, VVX |
| C23 | 9 | EZPW, FCFS, FR, GGG, HXL, KALU, MSM, SEIC, VC |
| C24 | 9 | CHE, DORM, EAT, ENSG, HAYW, LCII, OSW, SMPL, WEN |
| C25 | 9 | ACT, ESNT, FAF, FNF, GNW, MTG, NMIH, RDN, STC |
| C26 | 9 | ADT, CHDN, CROX, DFIN, EHC, FCN, GKOS, KMPR, TXT |
| C27 | 9 | AEO, BBWI, BKE, BURL, GAP, M, ROST, TJX, URBN |
| C28 | 8 | ANDE, CVS, FIS, IOSP, MCY, TRMB, UFCS, UNM |
| C29 | 8 | AR, CNX, CRK, EQT, EXE, GPOR, NFG, RRC |
| C30 | 8 | AKAM, ATEN, CRWD, CVLT, MFP, OKTA, PANW, QLYS |
| C31 | 8 | CWEN, ENPH, FSLR, HASI, NXT, ORA, RUN, SEDG |
| C32 | 8 | APD, BCC, CSX, INGR, LIN, NSC, UNP, WLK |
| C33 | 8 | FBIN, FTDR, JBTM, MGEE, MIDD, PTON, TPR, VNT |
| C34 | 8 | BCPC, EGP, GNL, PLD, RBA, REXR, STAG, TRNO |
| C35 | 7 | ALNY, AMZN, FTNT, GOOG, GOOGL, JBSS, NOW |
| C36 | 7 | ALB, CDE, GLD, HL, MOS, NEM, RGLD |
| C37 | 7 | CI, CNC, CRVL, ELV, GHC, JKHY, MOH |
| C38 | 7 | FLG, GL, LKQ, PRI, RGA, SLM, TR |
| C39 | 7 | FAST, GATX, GBX, GPC, GWW, IBOC, TRN |
| C40 | 7 | FISV, FOX, FOXA, GPK, JAZZ, NBIX, PTCT |
| C41 | 7 | CYTK, KRYS, PTGX, ROIV, TGTX, VIR, XNCR |
| C42 | 6 | FIVN, IBM, NABL, RNG, TDC, VSTS |
| C43 | 6 | CHTR, CMCSA, T, TMUS, VSNT, VZ |
| C44 | 6 | ABNB, ELAN, FG, SLVM, STEP, TMDX |
| C45 | 6 | ABG, AN, GPI, LAD, SAFE, SAH |
| C46 | 5 | AZTA, HIMS, LIF, REZI, SONO |
| C47 | 5 | HTO, NSP, PBI, SCI, SFM |
| C48 | 5 | LQDT, SNEX, UGI, WLY, WSM |
| C49 | 5 | ABM, AIG, LAMR, OUT, UTI |
| C50 | 5 | BYD, HOG, MCRI, PENN, RRR |
| C51 | 4 | BAH, KBR, LDOS, PSN |
| C52 | 4 | AMR, BTU, CNR, HCC |
| C53 | 4 | EPAM, PGNY, PLMR, VRSK |
| C54 | 4 | BTSG, FDXF, REGN, VLTO |
| C55 | 4 | CAH, COR, MCK, NHC |
| C56 | 4 | IDXX, LVS, SOLV, WYNN |
| C57 | 4 | HWKN, ITRI, PNR, THRM |
| C58 | 4 | FRPT, LW, NWL, TDS |
| C59 | 4 | AMTM, ANF, DKS, KSS |
| C60 | 4 | GEF, IP, PKG, SW |
| C61 | 3 | GOLF, IFF, OPLN |
| C62 | 3 | CE, CRUS, SWKS |
| C63 | 3 | NSIT, NSSC, PLUS |
| C64 | 3 | AMPH, AMRX, LGND |
| C65 | 3 | ADMA, COLL, ECPG |
| C66 | 3 | MO, PM, UVV |
| C67 | 3 | ADIG, CTVA, HWC |
| C68 | 3 | AMT, CCI, SBAC |
| C69 | 3 | CDW, CRSR, HPQ |
| C70 | 3 | CTAS, SPSC, UNF |
| C71 | 3 | ASO, CSR, SIG |
| C72 | 3 | APOG, NXRT, OPCH |
| C73 | 3 | CALM, CENT, CENTA |
| C74 | 3 | EYE, MBGL, TTEK |
| C75 | 3 | MMS, MNST, WMG |
| C76 | 3 | HRL, PPC, TSN |
| C77 | 3 | GEN, MGM, ROL |
| C78 | 3 | CZR, LYV, SN |
| C79 | 3 | HE, NXST, TKO |
| C80 | 3 | DD, TNC, ULS |
| C81 | 3 | PRGO, VTRS, WINA |
| C82 | 3 | CELH, EL, ELF |
| C83 | 3 | EXEL, RCUS, SRPT |
| C84 | 3 | GSHD, QNST, TRUP |
| C85 | 3 | DGX, LH, WAY |
| C86 | 3 | BFH, COF, SYF |
| C100 | 2 | RHI, SIGI |
| C101 | 2 | ASTH, STAA |
| C102 | 2 | ACIW, DLB |
| C103 | 2 | HUM, UNH |
| C104 | 2 | CASY, TBBK |
| C105 | 2 | EIX, PCG |
| C106 | 2 | ACM, BILL |
| C107 | 2 | ENR, UNFI |
| C108 | 2 | AMSF, EIG |
| C109 | 2 | ANIP, VRSN |
| C110 | 2 | BOX, DBX |
| C111 | 2 | COCO, HAE |
| C112 | 2 | AAPL, EBAY |
| C113 | 2 | HCI, MAT |
| C114 | 2 | BA, XYL |
| C115 | 2 | ADUS, SPNT |
| C116 | 2 | CCOI, SHEN |
| C117 | 2 | DXCM, IART |
| C118 | 2 | HAS, QDEL |
| C119 | 2 | FLO, JJSF |
| C120 | 2 | ASH, MTN |
| C121 | 2 | CBSH, PRGS |
| C122 | 2 | BSY, COO |
| C123 | 2 | CBOE, CME |
| C124 | 2 | CXT, MWA |
| C125 | 2 | AGO, CDP |
| C126 | 2 | ACHC, EW |
| C127 | 2 | MSFT, PPLI |
| C128 | 2 | AMC, SUPN |
| C129 | 2 | CNK, MSGK |
| C87 | 2 | PTC, RXO |
| C88 | 2 | CXW, GEO |
| C89 | 2 | ADM, BG |
| C90 | 2 | BGC, VYLR |
| C91 | 2 | HONA, OLED |
| C92 | 2 | CLH, NEU |
| C93 | 2 | CORT, MRNA |
| C94 | 2 | NTNX, WST |
| C95 | 2 | FUN, PRKS |
| C96 | 2 | ALHC, ENVA |
| C97 | 2 | ACAD, ARWR |
| C98 | 2 | FMC, MAN |
| C99 | 2 | PDD, VVV |
| C130 | 1 | LNTH |
| C131 | 1 | WKC |
| C132 | 1 | XPEL |
| C133 | 1 | MATX |
| C134 | 1 | SCHL |
| C135 | 1 | NPK |
| C136 | 1 | VIRT |
| C137 | 1 | LUMN |
| C138 | 1 | TECH |
| C139 | 1 | BHF |
| C140 | 1 | SYNA |
| C141 | 1 | OGN |
| C142 | 1 | REX |
| C143 | 1 | BAX |
| C144 | 1 | MPT |
| C145 | 1 | MSI |
| C146 | 1 | WRBY |
| C147 | 1 | TTWO |
| C148 | 1 | LTH |
| C149 | 1 | MKTX |
| C150 | 1 | MUSA |
| C151 | 1 | COKE |
| C152 | 1 | FICO |
| C153 | 1 | PAG |
| C154 | 1 | GPN |
| C155 | 1 | NAVI |
| C156 | 1 | UNIT |
| C157 | 1 | GT |
| C158 | 1 | CART |
| C159 | 1 | DVA |
| C160 | 1 | VEEV |
| C161 | 1 | HZN |
| C162 | 1 | AES |
| C163 | 1 | LAUR |
| C164 | 1 | GME |
| C165 | 1 | DAN |
| C166 | 1 | SAFT |
| C167 | 1 | EXPD |
| C168 | 1 | SKYD |
| C169 | 1 | INSP |
| C170 | 1 | MTCH |
| C171 | 1 | CHYM |
| C172 | 1 | VSXY |
| C173 | 1 | WING |
| C174 | 1 | SABR |
| C175 | 1 | LQDA |
| C176 | 1 | DMC |
| C177 | 1 | LRN |
| C178 | 1 | UTHR |
| C179 | 1 | TNDM |
| C180 | 1 | MATW |
| C181 | 1 | CAR |
| C182 | 1 | CBRL |
| C183 | 1 | LFST |
| C184 | 1 | RSI |
| C185 | 1 | CHEF |
| C186 | 1 | SPHR |
| C187 | 1 | ALKS |
| C188 | 1 | PLNT |
| C189 | 1 | NYT |
| C190 | 1 | WRLD |
| C191 | 1 | TXNM |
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

349614 score(s) have a forward return.

| ticker | contributor | day | cohort | provisional | score | fwd_1d | fwd_1d_date | fwd_5d | fwd_5d_date |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +0.81% | 2024-02-27 | +8.65% | 2024-03-04 |
| AAPL | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +0.81% | 2024-02-27 | -3.35% | 2024-03-04 |
| ABBV | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +0.10% | 2024-02-27 | -0.98% | 2024-03-04 |
| ABNB | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +1.87% | 2024-02-27 | +5.91% | 2024-03-04 |
| ABT | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +0.60% | 2024-02-27 | +1.14% | 2024-03-04 |
| ACGL | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | -0.07% | 2024-02-27 | -0.16% | 2024-03-04 |
| ACN | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +0.11% | 2024-02-27 | +1.65% | 2024-03-04 |
| ADBE | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | -1.43% | 2024-02-27 | +1.33% | 2024-03-04 |
| ADI | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +0.03% | 2024-02-27 | +3.47% | 2024-03-04 |
| ADM | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | -0.71% | 2024-02-27 | +0.09% | 2024-03-04 |
| ADP | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | -0.88% | 2024-02-27 | -2.90% | 2024-03-04 |
| ADSK | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | -0.16% | 2024-02-27 | +1.30% | 2024-03-04 |
| AEE | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +0.69% | 2024-02-27 | +2.60% | 2024-03-04 |
| AEP | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +4.09% | 2024-02-27 | +5.18% | 2024-03-04 |
| AES | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | -2.89% | 2024-02-27 | +3.34% | 2024-03-04 |
| AFL | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +0.64% | 2024-02-27 | +0.05% | 2024-03-04 |
| AIG | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +0.88% | 2024-02-27 | +2.59% | 2024-03-04 |
| AIZ | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +1.57% | 2024-02-27 | -0.51% | 2024-03-04 |
| AJG | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | -0.20% | 2024-02-27 | -0.38% | 2024-03-04 |
| AKAM | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | -0.29% | 2024-02-27 | +2.49% | 2024-03-04 |
| ALB | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +5.82% | 2024-02-27 | +9.61% | 2024-03-04 |
| ALGN | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +0.71% | 2024-02-27 | -0.90% | 2024-03-04 |
| ALL | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | -0.16% | 2024-02-27 | -1.57% | 2024-03-04 |
| ALLE | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +0.62% | 2024-02-27 | +0.23% | 2024-03-04 |
| AMAT | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | -0.34% | 2024-02-27 | +2.92% | 2024-03-04 |
| AMCR | rahiakil-grokbot | 2024-02-26 | main | False | +0.15 | -0.72% | 2024-02-27 | +1.72% | 2024-03-04 |
| AMD | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +1.13% | 2024-02-27 | +16.68% | 2024-03-04 |
| AME | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | -0.63% | 2024-02-27 | +1.24% | 2024-03-04 |
| AMGN | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | -2.75% | 2024-02-27 | -2.44% | 2024-03-04 |
| AMP | rahiakil-grokbot | 2024-02-26 | main | False | +0.00 | +0.19% | 2024-02-27 | +1.09% | 2024-03-04 |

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
| rahiakil-grokbot | main | False | 19599 | 9960 | +0.08% | +0.22 | +50.82% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

349637 usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.

| ticker | sector | contributor | day | score | session_return | fwd_1d | fwd_5d | provisional |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | Health Care | rahiakil-grokbot | 2024-02-26 | +0.00 | -0.41% | +0.81% | +8.65% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2024-02-26 | +0.00 | -0.75% | +0.81% | -3.35% | False |
| ABBV | Health Care | rahiakil-grokbot | 2024-02-26 | +0.00 | +0.40% | +0.10% | -0.98% | False |
| ABNB | Consumer Discretionary | rahiakil-grokbot | 2024-02-26 | +0.00 | -2.22% | +1.87% | +5.91% | False |
| ABT | Health Care | rahiakil-grokbot | 2024-02-26 | +0.00 | -0.64% | +0.60% | +1.14% | False |
| ACGL | Financials | rahiakil-grokbot | 2024-02-26 | +0.00 | -0.01% | -0.07% | -0.16% | False |
| ACN | Information Technology | rahiakil-grokbot | 2024-02-26 | +0.00 | +0.04% | +0.11% | +1.65% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2024-02-26 | +0.00 | +1.27% | -1.43% | +1.33% | False |
| ADI | Information Technology | rahiakil-grokbot | 2024-02-26 | +0.00 | -0.58% | +0.03% | +3.47% | False |
| ADM | Consumer Staples | rahiakil-grokbot | 2024-02-26 | +0.00 | -0.52% | -0.71% | +0.09% | False |
| ADP | Industrials | rahiakil-grokbot | 2024-02-26 | +0.00 | -0.91% | -0.88% | -2.90% | False |
| ADSK | Information Technology | rahiakil-grokbot | 2024-02-26 | +0.00 | +0.06% | -0.16% | +1.30% | False |
| AEE | Utilities | rahiakil-grokbot | 2024-02-26 | +0.00 | -1.08% | +0.69% | +2.60% | False |
| AEP | Utilities | rahiakil-grokbot | 2024-02-26 | +0.00 | -2.04% | +4.09% | +5.18% | False |
| AES | Utilities | rahiakil-grokbot | 2024-02-26 | +0.00 | -2.81% | -2.89% | +3.34% | False |
| AFL | Financials | rahiakil-grokbot | 2024-02-26 | +0.00 | -0.88% | +0.64% | +0.05% | False |
| AIG | Financials | rahiakil-grokbot | 2024-02-26 | +0.00 | +0.00% | +0.88% | +2.59% | False |
| AIZ | Financials | rahiakil-grokbot | 2024-02-26 | +0.00 | +0.32% | +1.57% | -0.51% | False |
| AJG | Financials | rahiakil-grokbot | 2024-02-26 | +0.00 | -0.39% | -0.20% | -0.38% | False |
| AKAM | Information Technology | rahiakil-grokbot | 2024-02-26 | +0.00 | -0.09% | -0.29% | +2.49% | False |
| ALB | Materials | rahiakil-grokbot | 2024-02-26 | +0.00 | +0.72% | +5.82% | +9.61% | False |
| ALGN | Health Care | rahiakil-grokbot | 2024-02-26 | +0.00 | -1.91% | +0.71% | -0.90% | False |
| ALL | Financials | rahiakil-grokbot | 2024-02-26 | +0.00 | +0.42% | -0.16% | -1.57% | False |
| ALLE | Industrials | rahiakil-grokbot | 2024-02-26 | +0.00 | -0.46% | +0.62% | +0.23% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2024-02-26 | +0.00 | +3.24% | -0.34% | +2.92% | False |
| AMCR | Materials | rahiakil-grokbot | 2024-02-26 | +0.15 | -1.40% | -0.72% | +1.72% | False |
| AMD | Information Technology | rahiakil-grokbot | 2024-02-26 | +0.00 | -0.29% | +1.13% | +16.68% | False |
| AME | Industrials | rahiakil-grokbot | 2024-02-26 | +0.00 | +0.39% | -0.63% | +1.24% | False |
| AMGN | Health Care | rahiakil-grokbot | 2024-02-26 | +0.00 | -0.97% | -2.75% | -2.44% | False |
| AMP | Financials | rahiakil-grokbot | 2024-02-26 | +0.00 | +0.20% | +0.19% | +1.09% | False |
| AMT | Real Estate | rahiakil-grokbot | 2024-02-26 | +0.00 | -1.16% | -0.55% | +9.82% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2024-02-26 | +0.09 | -0.15% | -0.68% | +1.63% | False |
| ANET | Information Technology | rahiakil-grokbot | 2024-02-26 | +0.00 | +2.27% | -0.67% | +5.19% | False |
| AON | Financials | rahiakil-grokbot | 2024-02-26 | +0.00 | -0.28% | +0.31% | +0.50% | False |
| AOS | Industrials | rahiakil-grokbot | 2024-02-26 | +0.00 | +0.23% | +0.87% | +4.30% | False |
| APA | Energy | rahiakil-grokbot | 2024-02-26 | +0.00 | -1.37% | +1.96% | +1.38% | False |
| APD | Materials | rahiakil-grokbot | 2024-02-26 | +0.00 | -1.47% | +1.03% | +3.95% | False |
| APH | Information Technology | rahiakil-grokbot | 2024-02-26 | +0.00 | +0.59% | -0.15% | +3.53% | False |
| APO | Financials | rahiakil-grokbot | 2024-02-26 | +0.00 | -0.65% | -0.05% | +0.43% | False |
| APP | Communication Services | rahiakil-grokbot | 2024-02-26 | +0.00 | +2.79% | +2.78% | +4.88% | False |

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
| no_session_bar | 22 |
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

1006 further issue row(s) are in the graph and in `ingest_log.json`.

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
