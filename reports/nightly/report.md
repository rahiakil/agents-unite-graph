# Agents Unite graph report

Generated 2026-12-26 14:02 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | 6f818791f054 |

Price window requested: 2021-06-17 to 2026-12-27. Yahoo chart bars loaded for 1513 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **NaT**.

## Analysis notes

- Stored 130977 of 1131760 eligible correlation pairs. Pairs with absolute rho below 0.50 are omitted, except the 15 highest and 10 lowest. The median uses every eligible pair. Clusters use the full matrix.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 632446 |
| Batch cohort (open batch/ ref) | 0 |
| Main cohort | 632446 |
| Provisional (not on main) | 0 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 632440 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 1596 | 632446 |

## Batch sentiment

No usable batch sentiment rows for the focus session.

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

No theme hits on the focus session.

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Financials | Industrials | Regulation | 2022-04-05 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-04-05 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-04-05 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-04-05 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-04-05 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-04-05 | 2026-12-07 | 6460 |
| Financials | Industrials | Regulation | 2022-04-05 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-04-05 | 2026-12-10 | 6460 |
| Financials | Industrials | Regulation | 2022-04-05 | 2026-12-11 | 6460 |
| Financials | Industrials | Regulation | 2022-04-05 | 2026-12-22 | 6460 |
| Financials | Industrials | Regulation | 2022-04-05 | 2026-12-23 | 6460 |
| Financials | Industrials | Regulation | 2022-05-20 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-05-20 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-05-20 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-05-20 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-05-20 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-05-20 | 2026-12-08 | 6460 |
| Financials | Industrials | Regulation | 2022-05-20 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-05-20 | 2026-12-24 | 6460 |
| Financials | Industrials | Regulation | 2022-06-16 | 2026-12-02 | 6460 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

No co-mentions on the focus session.

## Return correlation and lead/lag

Window `60d_ending_2026-12-24` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.24. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.
Stored correlation edges: 130977 of 1131760 eligible pairs. Absolute rho below 0.50 is omitted, except the 15 highest and the 10 lowest. The median uses every eligible pair, and clusters use the full matrix.

SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.

### Highest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GOOG | GOOGL | +1.00 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| CRBG | EQH | +0.99 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| UA | UAA | +0.99 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| FOX | FOXA | +0.99 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| AWK | WTRG | +0.99 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| STX | WDC | +0.98 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| BCO | NATL | +0.98 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| NWS | NWSA | +0.98 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| D | NEE | +0.98 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| CENT | CENTA | +0.97 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| ACLS | VECO | +0.97 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| ARW | AVT | +0.97 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| AMAT | LRCX | +0.96 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| MA | V | +0.96 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| QQQ | SPY | +0.96 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GIS | SANM | -0.69 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| COHU | VRSK | -0.69 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| GIS | KEYS | -0.70 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| GIS | NVT | -0.70 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| FORM | GIS | -0.71 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| ADMA | VCYT | -0.71 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| GIS | TTMI | -0.71 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| EPAM | VCYT | -0.72 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| ADT | NOW | -0.72 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| ECPG | VCYT | -0.73 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 344 | AAPL, AAT, ABCB, ABM, ABT, AIZ, ALGN, ALLE, ALRM, AMCR, AMP, AOS, APAM, APO, APPF, ARE, ARES, ASB, ASO, AUB, AVY, AWI, AX, BAC, BALL, BANC, BANF, BANR, BBT, BBWI, BBY, BC, BCC, BCO, BDX, BEN, BKNG, BKU, BLK, BMI, BNY, BOH, BX, BXP, C, CAKE, CALY, CARG, CASH, CATY, CAVA, CBRE, CBSH, CBU, CCK, CCL, CCS, CFFN, CFG, CFR, CG, CHCO, CHH, CHYM, CNM, CNMD, CNO, CNS, COLB, CON, COO, COR, CPF, CRBG, CRH, CSL, CSX, CUBI, CURB, CUZ, CVBF, CVCO, CVNA, CWK, DASH, DCOM, DEA, DECK, DEI, DFH, DG, DGX, DHI, DIS, DLTR, DRI, DUOL, EBAY, EBC, ECL, EEFT, EGBN, EQH, ETSY, EVR, EVTC, EW, EWBC, EXP, FBIN, FBK, FBNC, FBP, FCF, FFBC, FFIN, FHB, FHI, FHN, FIBK, FITB, FNB, FND, FOUR, FTDR, FUL, FULT, GBCI, GEHC, GIII, GL, GOLF, GPC, GRBK, GS, H, HAFC, HBAN, HCSG, HD, HFWA, HIW, HLI, HLNE, HLT, HNI, HOG, HOMB, HOPE, HSIC, HTH, IBOC, IBP, ICUI, IIPR, INDB, ISRG, ITW, IVZ, IWM, JBTM, JEF, JHX, JOE, JPM, JXN, KBH, KD, KEY, KKR, KNF, KRC, KTB, LAZ, LEN, LGIH, LII, LIVN, LKFN, LMAT, LNC, LOW, LPX, LULU, LZB, MA, MAC, MAR, MAS, MBC, MBIN, MC, MCD, MCO, MD, MET, MHK, MHO, MLKN, MLM, MMM, MRP, MS, MSCI, MTB, MTH, MZTI, NATL, NBHC, NBTB, NCLH, NDAQ, NIC, NKE, NSC, NTRS, NVR, NVST, NWBI, NX, NXST, OC, OFG, OMC, OMCL, ONB, OZK, PATK, PB, PFBC, PFG, PFGC, PFS, PHM, PII, PIPR, PJT, PKG, PNC, PNFP, POOL, PPG, PPLI, PRG, PRI, PRK, PRU, PVH, PYPL, PZZA, R, RCL, REYN, RF, RGA, RJF, RL, RNST, RPM, SBCF, SBH, SBSI, SBUX, SF, SFBS, SFNC, SGI, SHW, SIRI, SKY, SLG, SMG, SOLV, SON, SPGI, SSB, SSD, STBA, STE, STT, SW, SWK, SYK, TFC, TFIN, TFX, TGT, THO, TMP, TNL, TOL, TOST, TREX, TRMK, TROW, TRST, TTC, TXRH, UA, UAA, UBER, UBSI, UCB, UFPI, UFPT, ULTA, UMBF, UNP, USB, USFD, V, VCTR, VFC, VLY, VMC, VNO, VOYA, VRTS, VYX, WABC, WAFD, WAL, WD, WDFC, WFC, WGO, WH, WHR, WSBC, WSFS, WSM, WSO, WT, WTFC, WWW, WY, XRAY, XYZ, YELP, YETI, YUM, ZBH, ZION, ZTS |
| C02 | 243 | AA, AAMI, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AESI, AGX, AIT, ALAB, ALGM, ALSN, AMAT, AMD, AME, AMG, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ASTE, ATI, AVGO, AVT, AZZ, BDC, BE, BHE, BWA, BWXT, CARR, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, COIN, CR, CRS, CRSR, CRWV, CSCO, CTS, CW, DAN, DCI, DDOG, DELL, DGII, DIOD, DLR, DNOW, DOCN, DOV, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EQIX, ESE, ESI, ETN, EZPW, FCFS, FCX, FELE, FERG, FIX, FLEX, FLR, FLS, FN, FORM, FSS, GEV, GGG, GLW, GNRC, GTES, GVA, HLIT, HON, HOOD, HPE, HUBB, HWM, HXL, IBKR, ICHR, IDCC, IESC, IEX, INTC, IPGP, IR, IRM, ITT, JBL, JCI, KALU, KEX, KEYS, KGS, KLAC, KLIC, KMT, KN, KTOS, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, MARA, MCHP, META, MFP, MIR, MKSI, MLI, MOG.A, MP, MPWR, MRCY, MRVL, MSM, MSTR, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NTAP, NTCT, NTNX, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, OSK, P, PDFS, PENG, PH, PI, PLTR, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SEI, SITM, SMCI, SMTC, SNDK, SNPS, SNX, SOFI, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STX, SXI, TDY, TEL, TER, TEX, TKR, TLN, TPC, TSLA, TSM, TT, TTMI, TWLO, TXN, UCTT, URI, VECO, VIAV, VICR, VIRT, VMI, VRT, VSAT, VSH, VST, WAB, WCC, WDC, WS, WSC, WWD |
| C03 | 133 | ACGL, ADC, AEE, AEP, AFG, AFL, AHR, AIG, AKR, ALL, AMH, ATO, AVA, AWK, BF.B, BFS, BNL, BRX, BSX, CAG, CB, CCEP, CHD, CINF, CL, CMS, COST, CPB, CPK, CPT, CSGP, CSR, CTRE, CUBE, CWST, D, DOC, DPZ, DTE, DUK, ED, EG, EHC, ELS, EPR, EPRT, ES, ESS, ETR, EVRG, EXC, EXR, FCPT, FE, FRT, GIS, GLPI, GTY, HIG, HR, HSY, IDA, INVH, IRT, IVT, KHC, KIM, KMB, KMPR, KNSL, KO, KR, KRG, L, LNT, LTC, MAA, MDLZ, MGEE, MKC, MO, NEE, NHI, NI, NJR, NNN, NTST, NWN, O, OGE, OGS, OHI, ORI, OTIS, PECO, PEG, PEN, PEP, PG, PGR, POR, POST, PPL, PSA, RBA, REG, RLI, RNR, RSG, SBRA, SJM, SKT, SO, SPG, SR, STZ, SUI, THG, TRV, UDR, UE, UTL, VICI, VMRK, VTR, WEC, WELL, WM, WMT, WPC, WRB, WTRG, XEL |
| C04 | 53 | ADNT, AGCO, AIN, ALG, ALV, APD, APTV, ARCB, AVNT, AXTA, CC, CHRW, CNH, CRUS, CSW, DCH, DE, EMN, EPAC, F, FAST, FDX, GATX, GBX, GFF, GM, GNTX, GWW, GXO, HTLD, JBHT, KAI, KNX, KWR, LEA, LIN, LNN, MRTN, MTX, MWA, ODFL, PCAR, PHIN, SAIA, SEIC, SNA, SNDR, TRN, UPS, VC, VGNT, WERN, XPO |
| C05 | 52 | AM, APA, AR, BKR, CHRD, CNX, COP, CRC, CRGY, CRK, CVX, DTM, DVN, EOG, EQT, EXE, FANG, FTI, GPOR, HAL, HP, INSW, INVX, KMI, KNTK, LPG, MGY, MTDR, MUR, NE, NFG, NOG, NOV, OII, OKE, OVV, OXY, PR, PTEN, RES, RRC, SLB, SM, TALO, TDW, TRGP, VNOM, VTOL, WFRD, WHD, WMB, XOM |
| C06 | 41 | ACN, ADP, ADSK, AGYS, AJG, AON, BLKB, BR, BRO, BSY, CME, CNXC, CTSH, EFX, ERIE, EXLS, EXPO, FDS, G, GDDY, ICE, IT, KFY, MANH, MORN, MRSH, NSP, PAYC, PAYX, PCTY, QTWO, ROL, ROP, RYAN, TRI, TRU, TYL, UPWK, VRSK, WEX, WTW |
| C07 | 26 | BROS, CNXN, CVSA, DAVE, EXPE, GTM, INVA, LAUR, LOPE, MELI, NSIT, NWS, NWSA, PAHC, PBH, PRDO, RELY, ROAD, ROCK, SCSC, SHOO, STRA, TRIP, UTI, VCYT, WMS |
| C08 | 24 | AAL, AIR, ALGT, ALK, ATMU, AYI, CXT, DAL, ELAN, ESAB, FG, FOXF, GE, JBLU, LUV, MIDD, OSIS, SARO, STEP, TDG, UAL, USLM, VNT, VSEC |
| C09 | 19 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C10 | 19 | ADBE, BOX, CRM, CXM, DBX, DOCS, DOCU, DXC, EFOR, FIVN, GWRE, HUBS, PATH, PBI, PEGA, RNG, VEEV, WAY, WDAY |
| C11 | 14 | ADMA, APP, COTY, CPAY, DLX, ECPG, ENOV, EPAM, HMN, IPAR, RYN, SEZL, USPH, VCEL |
| C12 | 14 | ADAM, AGNC, AGNT, ARR, BXMT, EFC, FBRT, MMI, NAVI, NLY, NXRT, PMT, RITM, STWD |
| C13 | 13 | BJRI, CBRL, CHE, DORM, EAT, ENSG, FTV, HAYW, JLL, LCII, LH, OSW, SCL |
| C14 | 11 | ABBV, AMGN, BMRN, BMY, GILD, INCY, JNJ, LLY, MRK, PFE, VRTX |
| C15 | 11 | AMN, AORT, ARLO, AXON, BL, DKNG, GMED, HALO, KOP, TILE, ZD |
| C16 | 10 | AKAM, ATEN, CRWD, CVLT, EXTR, FFIV, FTNT, OKTA, PANW, QLYS |
| C17 | 10 | APLE, DRH, HST, J, PEB, PK, RHP, SHO, VSTS, XHR |
| C18 | 9 | ANDE, CVI, DAR, DINO, MPC, PARR, PBF, PSX, VLO |
| C19 | 9 | BTU, CVS, FIS, IOSP, MCY, TPL, TRMB, UFCS, UNM |
| C20 | 9 | CACI, GD, HII, LHX, LMT, NOC, RTX, TXT, VVX |
| C21 | 9 | ABR, BFAM, CACC, RDDT, RMD, SKYW, SXT, TBBK, VRRM |
| C22 | 9 | ASTH, CI, CNC, ELV, HCA, MOH, RDNT, THC, UHS |
| C23 | 9 | ADT, BOOT, CHDN, CROX, DFIN, FCN, GEN, GKOS, UPBD |
| C24 | 9 | AEO, BKE, BURL, FIVE, GAP, M, ROST, TJX, URBN |
| C25 | 9 | ATR, COLM, FDXF, GPN, HGV, REGN, SLGN, SMP, VLTO |
| C26 | 8 | CYTK, KRYS, PTGX, RCUS, ROIV, SRPT, VIR, XNCR |
| C27 | 8 | BCPC, CDP, EGP, FR, PLD, REXR, STAG, TRNO |
| C28 | 8 | BYD, CZR, LVS, MCRI, MGM, PENN, RRR, WYNN |
| C29 | 8 | AAP, ACI, AZO, CRVL, JKHY, LYFT, OI, ORLY |
| C30 | 7 | ALB, CDE, GLD, HL, MOS, NEM, RGLD |
| C31 | 7 | CWEN, ENPH, FSLR, HASI, NXT, RUN, SEDG |
| C32 | 7 | DD, FISV, GPK, NBIX, PTCT, TNC, ULS |
| C33 | 6 | ALNY, BAX, JBSS, NOW, SCI, SFM |
| C34 | 6 | BRK.B, HQY, HSTM, LZ, SPSC, UTHR |
| C35 | 6 | CALX, DT, MTCH, SHC, SHOP, ZBRA |
| C36 | 6 | DBD, GRMN, LSTR, RUSHA, WTS, ZWS |
| C37 | 6 | ACT, ESNT, GNW, MTG, NMIH, RDN |
| C38 | 6 | ABG, AN, GPI, LAD, SAFE, SAH |
| C39 | 6 | CLX, CRI, EPC, EYE, TSCO, TTEK |
| C40 | 5 | CNP, MDU, PNW, SRE, SWX |
| C41 | 5 | FER, HWKN, ITRI, PNR, THRM |
| C42 | 5 | BAH, KBR, LDOS, PSN, SAIC |
| C43 | 5 | FOX, FOXA, LYV, TKO, WMG |
| C44 | 5 | CBT, KDP, MSA, OTTR, SYY |
| C45 | 5 | LAMR, LQDT, OUT, SNEX, UGI |
| C46 | 5 | AMTM, ANF, DKS, IP, KSS |
| C47 | 5 | ALLY, AXP, BFH, COF, SYF |
| C48 | 4 | CE, CF, DOW, LYB |
| C49 | 4 | AVAV, KRMN, PRSU, VAC |
| C50 | 4 | ABNB, PLUS, SLVM, TMDX |
| C51 | 4 | SHEN, T, TMUS, VZ |
| C52 | 4 | BTSG, EXEL, JAZZ, TGTX |
| C53 | 4 | INSP, MMSI, PODD, TNDM |
| C54 | 4 | CPRT, FAF, FNF, HRL |
| C55 | 4 | BA, CTAS, UNF, XYL |
| C56 | 4 | IFF, INGR, OPLN, WLK |
| C57 | 4 | FLG, LKQ, SMPL, TR |
| C58 | 4 | CDW, HPQ, RH, TDC |
| C59 | 4 | FRPT, LW, NWL, TDS |
| C60 | 4 | GNL, PTON, SN, TPR |
| C61 | 4 | ADUS, PLMR, SPNT, WU |
| C62 | 4 | CAH, GO, MCK, NHC |
| C63 | 4 | AWR, CWT, HTO, MSEX |
| C64 | 3 | AMZN, GOOG, GOOGL |
| C65 | 3 | ANIP, SUPN, VRSN |
| C66 | 3 | CORT, ENVA, SLM |
| C67 | 3 | AZTA, REZI, SONO |
| C68 | 3 | ALKS, CCOI, WOR |
| C69 | 3 | AMPH, AMRX, LGND |
| C70 | 3 | AMR, CNR, HCC |
| C71 | 3 | PTC, RXO, VYLR |
| C72 | 3 | FUN, PRKS, WRBY |
| C73 | 3 | CART, RHI, SIGI |
| C74 | 3 | AMT, CCI, SBAC |
| C75 | 3 | CHTR, CMCSA, QNST |
| C76 | 3 | FA, GSHD, TRUP |
| C77 | 3 | ADIG, CTVA, HWC |
| C78 | 3 | CENT, CENTA, MDT |
| C79 | 3 | ACM, BILL, ENR |
| C80 | 3 | COKE, PRGO, VTRS |
| C81 | 3 | CELH, EL, ELF |
| C82 | 3 | IART, NFLX, SIG |
| C83 | 3 | HE, KMX, WINA |
| C84 | 3 | AGO, GHC, JBGS |
| C85 | 3 | HRB, MMS, MNST |
| C100 | 2 | ACHC, PGNY |
| C101 | 2 | PPC, TSN |
| C102 | 2 | FIZZ, GME |
| C103 | 2 | EIX, PCG |
| C104 | 2 | FMC, MAN |
| C105 | 2 | MRNA, MSGK |
| C106 | 2 | MSFT, SCHW |
| C107 | 2 | UNFI, WLY |
| C108 | 2 | APOG, OPCH |
| C109 | 2 | CALM, JJSF |
| C110 | 2 | AMSF, EIG |
| C111 | 2 | DMC, LRN |
| C112 | 2 | SHAK, WING |
| C113 | 2 | HUM, UNH |
| C114 | 2 | ACIW, DLB |
| C115 | 2 | ALHC, CNK |
| C116 | 2 | AHCO, YOU |
| C117 | 2 | IBM, NABL |
| C118 | 2 | DXCM, VSXY |
| C119 | 2 | PSMT, XPEL |
| C120 | 2 | ASH, MTN |
| C121 | 2 | CMG, OLLI |
| C122 | 2 | CAR, VVV |
| C123 | 2 | AMC, SKYD |
| C124 | 2 | BGC, QDEL |
| C125 | 2 | BJ, INTU |
| C86 | 2 | ACAD, ARWR |
| C87 | 2 | FICO, MAT |
| C88 | 2 | GEF, NPK |
| C89 | 2 | HIMS, LIF |
| C90 | 2 | STAA, TXNM |
| C91 | 2 | CXW, GEO |
| C92 | 2 | ORA, PLAB |
| C93 | 2 | HONA, OLED |
| C94 | 2 | CLH, NEU |
| C95 | 2 | PRGS, SCHL |
| C96 | 2 | MATW, VSNT |
| C97 | 2 | ADM, BG |
| C98 | 2 | CASY, MUSA |
| C99 | 2 | MSI, UVV |
| C126 | 1 | UNIT |
| C127 | 1 | PDD |
| C128 | 1 | MPT |
| C129 | 1 | HCI |
| C130 | 1 | HUBG |
| C131 | 1 | EXPD |
| C132 | 1 | MATX |
| C133 | 1 | SYNA |
| C134 | 1 | WRLD |
| C135 | 1 | CHWY |
| C136 | 1 | NYT |
| C137 | 1 | RSI |
| C138 | 1 | SWKS |
| C139 | 1 | NSSC |
| C140 | 1 | WST |
| C141 | 1 | HRMY |
| C142 | 1 | LUMN |
| C143 | 1 | SLAB |
| C144 | 1 | LFST |
| C145 | 1 | LNTH |
| C146 | 1 | WKC |
| C147 | 1 | PAYO |
| C148 | 1 | REX |
| C149 | 1 | PAG |
| C150 | 1 | SPHR |
| C151 | 1 | COLL |
| C152 | 1 | PRVA |
| C153 | 1 | BHF |
| C154 | 1 | HAE |
| C155 | 1 | PM |
| C156 | 1 | COCO |
| C157 | 1 | PLNT |
| C158 | 1 | CBOE |
| C159 | 1 | CHEF |
| C160 | 1 | LQDA |
| C161 | 1 | MBGL |
| C162 | 1 | HAS |
| C163 | 1 | LTH |
| C164 | 1 | SABR |
| C165 | 1 | FLO |
| C166 | 1 | TTWO |
| C167 | 1 | HZN |
| C168 | 1 | DVA |
| C169 | 1 | BIIB |
| C170 | 1 | PINS |
| C171 | 1 | BRC |
| C172 | 1 | STC |
| C173 | 1 | SAFT |
| C174 | 1 | GT |
| C175 | 1 | WEN |
| C176 | 1 | IDXX |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| PTC | OPCH | 1 | +0.98 | 59 | 60d_ending_2026-12-24 |
| SYNA | OPCH | 2 | +0.94 | 58 | 60d_ending_2026-12-24 |
| SYNA | PTC | 1 | +0.90 | 59 | 60d_ending_2026-12-24 |
| SYNA | RXO | 1 | +0.89 | 59 | 60d_ending_2026-12-24 |
| RXO | OPCH | 1 | +0.87 | 59 | 60d_ending_2026-12-24 |
| ADT | VCYT | 5 | -0.84 | 55 | 60d_ending_2026-12-24 |
| ADT | ECPG | 5 | +0.83 | 55 | 60d_ending_2026-12-24 |
| LIVN | VCYT | 1 | -0.80 | 59 | 60d_ending_2026-12-24 |
| PAG | EGBN | 5 | +0.80 | 55 | 60d_ending_2026-12-24 |
| EGBN | ADT | 5 | +0.80 | 55 | 60d_ending_2026-12-24 |
| ADT | IDXX | 2 | +0.79 | 58 | 60d_ending_2026-12-24 |
| OPCH | HAE | 2 | +0.79 | 58 | 60d_ending_2026-12-24 |
| SFM | VCYT | 5 | +0.78 | 55 | 60d_ending_2026-12-24 |
| HAE | PAG | 5 | +0.78 | 55 | 60d_ending_2026-12-24 |
| CROX | VCYT | 5 | -0.77 | 55 | 60d_ending_2026-12-24 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

629354 score(s) have a forward return.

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
| rahiakil-grokbot | main | False | 26777 | 1.349e+04 | -0.00% | +0.22 | +50.37% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

632440 usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.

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

2588 further issue row(s) are in the graph and in `ingest_log.json`.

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
