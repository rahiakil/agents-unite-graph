# Agents Unite graph report

Generated 2026-12-22 14:52 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | 9979a555321b |

Price window requested: 2021-06-17 to 2026-12-23. Yahoo chart bars loaded for 1513 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **NaT**.

## Analysis notes

- Stored 129419 of 1131760 eligible correlation pairs. Pairs with absolute rho below 0.50 are omitted, except the 15 highest and 10 lowest. The median uses every eligible pair. Clusters use the full matrix.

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
| 1595 | 632461 |

## Batch sentiment

No usable batch sentiment rows for the focus session.

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

No theme hits on the focus session.

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Financials | Industrials | Regulation | 2022-03-03 | 2026-12-21 | 6460 |
| Financials | Industrials | Regulation | 2022-05-04 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-05-04 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-05-04 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-05-04 | 2026-12-17 | 6460 |
| Financials | Industrials | Regulation | 2022-05-04 | 2026-12-18 | 6460 |
| Financials | Industrials | Regulation | 2022-05-04 | 2026-12-21 | 6460 |
| Financials | Industrials | Regulation | 2022-06-13 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-06-13 | 2026-12-18 | 6460 |
| Financials | Industrials | Regulation | 2022-06-13 | 2026-12-21 | 6460 |
| Financials | Industrials | Regulation | 2022-07-08 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-07-08 | 2026-12-10 | 6460 |
| Financials | Industrials | Regulation | 2022-07-08 | 2026-12-17 | 6460 |
| Financials | Industrials | Regulation | 2022-07-08 | 2026-12-18 | 6460 |
| Financials | Industrials | Regulation | 2022-08-02 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-08-02 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-08-02 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-08-02 | 2026-12-10 | 6460 |
| Financials | Industrials | Regulation | 2022-08-02 | 2026-12-18 | 6460 |
| Financials | Industrials | Regulation | 2022-08-02 | 2026-12-21 | 6460 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

No co-mentions on the focus session.

## Return correlation and lead/lag

Window `60d_ending_2026-12-22` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.24. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.
Stored correlation edges: 129419 of 1131760 eligible pairs. Absolute rho below 0.50 is omitted, except the 15 highest and the 10 lowest. The median uses every eligible pair, and clusters use the full matrix.

SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.

### Highest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GOOG | GOOGL | +1.00 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| UA | UAA | +0.99 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| FOX | FOXA | +0.99 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| CRBG | EQH | +0.99 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| AWK | WTRG | +0.99 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| STX | WDC | +0.98 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| BCO | NATL | +0.98 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| NWS | NWSA | +0.98 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| D | NEE | +0.98 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| CENT | CENTA | +0.97 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| ACLS | VECO | +0.97 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| ARW | AVT | +0.97 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| MA | V | +0.96 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| AMAT | LRCX | +0.96 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| DAL | UAL | +0.96 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| COHU | VRSK | -0.68 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| GIS | KEYS | -0.69 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| ADT | SFM | -0.69 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| TTMI | WTRG | -0.69 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| GIS | TTMI | -0.70 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| ADMA | VCYT | -0.71 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| FORM | GIS | -0.72 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| ADT | NOW | -0.72 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| EPAM | VCYT | -0.72 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |
| ECPG | VCYT | -0.74 | 60 | 60d_ending_2026-12-22 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 349 | AAT, ABCB, ABM, ADC, AGO, AHR, AIN, AIZ, AKR, ALGN, ALLE, AMCR, AMH, AMP, AOS, APAM, APD, APO, APPF, ARE, ARES, ASB, ATR, AUB, AVNT, AVY, AWI, AX, AXTA, BAC, BALL, BANC, BANF, BANR, BBT, BC, BCC, BCO, BFS, BKU, BLK, BMI, BNL, BNY, BOH, BRK.B, BRX, BSX, BX, BXP, C, CASH, CATY, CBRE, CBSH, CBU, CC, CCK, CCS, CDP, CFFN, CFG, CFR, CG, CHCO, CNM, CNO, CNS, COLB, CPF, CPK, CPT, CRBG, CRH, CSL, CSR, CSX, CTRE, CUBE, CUBI, CURB, CUZ, CVBF, CVCO, CWEN, CWK, DCOM, DEA, DECK, DEI, DFH, DHI, DOC, EBC, ECL, EEFT, EGBN, EGP, ELS, EMN, EPAC, EPR, EPRT, EQH, ESS, EVR, EVTC, EWBC, EXP, EXR, FAST, FBIN, FBK, FBNC, FBP, FCF, FCPT, FFBC, FFIN, FHB, FHI, FHN, FIBK, FITB, FNB, FND, FOUR, FRT, FTDR, FUL, FULT, GATX, GBCI, GBX, GIII, GLPI, GNL, GRBK, GTY, GWW, GXO, HAFC, HASI, HBAN, HCSG, HD, HFWA, HIW, HLI, HLNE, HOMB, HOPE, HR, HSIC, HTH, IBOC, IBP, INDB, INVH, IRT, ITW, IVT, JEF, JHX, JOE, JPM, JXN, KAI, KBH, KEY, KIM, KKR, KNF, KRC, KRG, KTB, LAZ, LEN, LGIH, LIN, LKFN, LNC, LOW, LPX, LTC, LULU, LZB, MA, MAA, MAC, MAS, MBC, MBIN, MC, MCO, MD, MET, MHK, MHO, MLM, MMM, MRP, MSCI, MTB, MTH, MTX, MWA, MZTI, NATL, NBHC, NBTB, NDAQ, NHI, NIC, NKE, NNN, NSC, NTRS, NTST, NVR, NVST, NWBI, NX, NXRT, O, OC, OFG, OHI, OMC, ONB, OTIS, OZK, PATK, PB, PCAR, PECO, PEN, PFBC, PFG, PFS, PHIN, PHM, PII, PIPR, PJT, PKG, PLD, PNC, PNFP, POOL, PPG, PRI, PRK, PRU, PSA, PYPL, PZZA, R, RBA, REG, REXR, RF, RGA, RJF, RNST, RPM, SBCF, SBH, SBRA, SBSI, SBUX, SEIC, SF, SFBS, SFNC, SGI, SHW, SKT, SKY, SLG, SLGN, SMG, SNA, SON, SPG, SPGI, SSB, SSD, STAG, STBA, STT, SUI, SW, SWK, TFC, TFIN, THO, TMP, TOL, TOST, TREX, TRMK, TRN, TRNO, TROW, TRST, TTC, UA, UAA, UBER, UBSI, UCB, UDR, UE, UFPI, ULTA, UMBF, UNP, USB, V, VFC, VICI, VLY, VMC, VMRK, VNO, VOYA, VRTS, VTR, VYX, WABC, WAFD, WAL, WD, WDFC, WELL, WFC, WGO, WHR, WPC, WSBC, WSFS, WTFC, WWW, WY, XRAY, XYZ, YETI, ZION |
| C02 | 235 | AA, AAMI, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AESI, AGX, AIT, ALAB, ALGM, AMAT, AMD, AME, AMG, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ATI, AVAV, AVGO, AVT, AZZ, BDC, BE, BEN, BHE, BWA, BWXT, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, COIN, CR, CRS, CRWV, CSCO, CTS, CW, DCI, DDOG, DELL, DGII, DIOD, DLR, DNOW, DOCN, DOV, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EQIX, ESE, ESI, ETN, EXTR, FCX, FIX, FLEX, FLR, FLS, FN, FORM, GEV, GLW, GNRC, GS, GTES, GVA, HLIT, HOOD, HPE, HUBB, HWM, IBKR, ICHR, IESC, IEX, INTC, IPGP, IR, IRM, ITT, IVZ, IWM, JBL, JCI, KEX, KEYS, KGS, KLAC, KLIC, KN, KRMN, KTOS, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, LUMN, MARA, MCHP, META, MIR, MKSI, MLI, MOG.A, MP, MPWR, MRCY, MRVL, MS, MSTR, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NTAP, NTCT, NTNX, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, P, PDFS, PENG, PH, PI, PLTR, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SEI, SITM, SMCI, SMTC, SNDK, SNPS, SNX, SOFI, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STX, SXI, TDY, TEL, TER, TKR, TLN, TPC, TSLA, TSM, TT, TTMI, TWLO, TXN, UCTT, URI, VCTR, VECO, VIAV, VICR, VIRT, VMI, VRT, VSAT, VSH, VST, WAB, WCC, WDC, WS, WSC, WT, WTS, WWD |
| C03 | 81 | ACGL, ACI, AEE, AFG, AFL, AIG, ALL, ATO, AVA, AWK, BF.B, BJ, CAG, CB, CCEP, CHD, CI, CINF, CL, CMS, COST, CPB, CSGP, CWST, D, DTE, DUK, ED, EG, EHC, ES, ETR, EVRG, EXC, FE, GIS, HIG, HSY, IDA, KHC, KMB, KMPR, KNSL, KO, KR, L, LNT, MDLZ, MGEE, MKC, MO, NEE, NI, NJR, NWN, OGE, OGS, ORI, PEG, PEP, PG, PGR, POR, POST, PPL, RLI, RNR, RSG, SJM, SO, SR, STZ, THG, TRV, UTL, WEC, WM, WMT, WRB, WTRG, XEL |
| C04 | 53 | ACN, ADBE, ADP, ADSK, AGYS, AJG, AON, BLKB, BOX, BR, BRO, BSY, CME, CNXC, CRM, CTSH, CXM, DBX, DOCU, EFX, ERIE, EXLS, EXPO, FDS, G, GDDY, GWRE, HUBS, INTU, IT, KFY, MANH, MORN, MRSH, NSP, PATH, PAYC, PAYX, PCTY, PEGA, QTWO, ROL, ROP, RYAN, SPSC, TRI, TRU, TYL, UPWK, VRSK, WDAY, WEX, WTW |
| C05 | 52 | AM, APA, AR, BKR, CHRD, CNX, COP, CRC, CRGY, CRK, CVX, DTM, DVN, EOG, EQT, EXE, FANG, FTI, GPOR, HAL, HP, INSW, INVX, KMI, KNTK, LPG, MGY, MTDR, MUR, NE, NFG, NOG, NOV, OII, OKE, OVV, OXY, PR, PTEN, RES, RRC, SLB, SM, TALO, TDW, TRGP, VNOM, VTOL, WFRD, WHD, WMB, XOM |
| C06 | 33 | AGCO, AIR, ALG, ALSN, ASTE, ATMU, AYI, CARR, CNH, CRUS, CSW, CXT, DE, ELAN, ESAB, FELE, FERG, FSS, GE, GFF, HON, IDCC, KMT, KWR, LNN, MFP, OSIS, OSK, SARO, TDG, TEX, USLM, VSEC |
| C07 | 33 | ABT, AHCO, BBY, BCPC, BDX, BKNG, CARG, CDW, CNMD, COO, DGX, DIS, DUOL, EW, GEHC, ICUI, IIPR, ISRG, KD, LIVN, LMAT, MMSI, NFLX, OMCL, PPLI, SIRI, STE, SYK, TFX, UFPT, YELP, YOU, ZBH |
| C08 | 26 | BROS, CNXN, CVSA, DAVE, EXPE, GTM, INVA, LOPE, MELI, NSIT, NWS, NWSA, PAHC, PBH, PRDO, RELY, ROAD, ROCK, SCSC, SHOO, STRA, TRIP, UTI, VCYT, WMS, ZTS |
| C09 | 22 | AAL, ALGT, ALK, CALY, CAVA, CCL, CHH, CVNA, DAL, DASH, FOXF, H, HLT, JBLU, LUV, MAR, NCLH, RCL, SN, TNL, UAL, WH |
| C10 | 19 | CON, DG, DLTR, DRI, FLG, GL, GPC, KDP, LKQ, MCD, PFGC, PRG, REYN, SYY, TGT, TR, TXRH, USFD, YUM |
| C11 | 18 | A, AVTR, BIO, BRKR, CRL, DHR, FTRE, ILMN, IQV, MEDP, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C12 | 16 | ARCB, CHRW, EXPD, FDX, HTLD, HUBG, JBHT, KNX, MRTN, ODFL, SAFT, SAIA, SNDR, UPS, WERN, XPO |
| C13 | 14 | AEO, ALRM, BBWI, BKE, BURL, CRI, FIVE, GAP, M, PVH, RL, ROST, TJX, URBN |
| C14 | 13 | ADMA, APP, COTY, CPAY, DLX, ECPG, ENOV, EPAM, HMN, IPAR, RYN, USPH, VCEL |
| C15 | 13 | ADAM, AGNC, AGNT, ARR, BXMT, EFC, FBRT, MMI, NAVI, NLY, PMT, RITM, STWD |
| C16 | 12 | AMN, AORT, ARLO, AXON, BL, DKNG, GMED, HALO, INGR, KOP, TILE, ZD |
| C17 | 12 | APLE, DRH, HST, J, PEB, PK, PRSU, RHP, SHO, VAC, VSTS, XHR |
| C18 | 11 | ABR, BFAM, CACC, HPQ, LAUR, RDDT, RMD, SKYW, SXT, TBBK, VRRM |
| C19 | 11 | ABBV, AMGN, BMRN, BMY, GILD, INCY, JNJ, LLY, MRK, PFE, VRTX |
| C20 | 11 | ADT, BOOT, CHDN, CROX, DFIN, FCN, GEN, GKOS, ICE, TXT, UPBD |
| C21 | 11 | ADNT, ALV, APTV, DCH, F, GM, GNTX, GT, LEA, VC, VGNT |
| C22 | 10 | CYTK, JAZZ, KRYS, PTGX, RCUS, ROIV, SRPT, TGTX, VIR, XNCR |
| C23 | 10 | CHE, DORM, ENSG, FTV, HAYW, JLL, LCII, LH, OSW, SCL |
| C24 | 9 | ANDE, CVI, DAR, DINO, MPC, PARR, PBF, PSX, VLO |
| C25 | 9 | BTU, CVS, FIS, IOSP, MCY, TPL, TRMB, UFCS, UNM |
| C26 | 9 | AKAM, ATEN, CRWD, CVLT, FFIV, FTNT, OKTA, PANW, QLYS |
| C27 | 9 | ACT, ESNT, FAF, FNF, GNW, MTG, NMIH, RDN, STC |
| C28 | 9 | DOCS, DXC, EFOR, HQY, HSTM, LZ, PBI, VEEV, WAY |
| C29 | 9 | CALX, CBT, DT, MSA, MTCH, OTTR, SHC, SHOP, ZBRA |
| C30 | 8 | CACI, GD, HII, LHX, LMT, NOC, RTX, VVX |
| C31 | 8 | ASTH, CNC, ELV, HCA, MOH, RDNT, THC, UHS |
| C32 | 8 | ABNB, FG, MIDD, PLUS, SLVM, STEP, TMDX, VNT |
| C33 | 8 | BYD, CZR, LVS, MCRI, MGM, PENN, RRR, WYNN |
| C34 | 8 | ASO, CLX, COLM, EPC, EYE, HOG, TSCO, TTEK |
| C35 | 7 | EZPW, FCFS, FR, GGG, HXL, KALU, MSM |
| C36 | 7 | ALB, CDE, GLD, HL, MOS, NEM, RGLD |
| C37 | 7 | BAH, BIIB, IBM, KBR, LDOS, PSN, SAIC |
| C38 | 7 | AAP, AZO, CRVL, JKHY, LYFT, OI, ORLY |
| C39 | 7 | DBD, GRMN, LII, LSTR, RUSHA, WSO, ZWS |
| C40 | 6 | AEP, CNP, MDU, PNW, SRE, SWX |
| C41 | 6 | GOLF, HNI, IFF, OPLN, SAFE, WLK |
| C42 | 6 | ALNY, BAX, JBSS, NOW, SCI, SFM |
| C43 | 6 | LAMR, LQDT, OUT, SNEX, UGI, WSM |
| C44 | 5 | FER, HWKN, ITRI, PNR, THRM |
| C45 | 5 | ENPH, FSLR, NXT, RUN, SEDG |
| C46 | 5 | FDXF, GPN, HGV, SMP, VLTO |
| C47 | 5 | DD, NBIX, PTCT, TNC, ULS |
| C48 | 5 | CAH, COR, GO, MCK, NHC |
| C49 | 5 | ALLY, AXP, BFH, COF, SYF |
| C50 | 5 | ABG, AN, GPI, LAD, SAH |
| C51 | 5 | AMTM, ANF, DKS, IP, KSS |
| C52 | 4 | CE, CF, DOW, LYB |
| C53 | 4 | AMZN, CRSR, GOOG, GOOGL |
| C54 | 4 | AWR, CWT, HTO, MSEX |
| C55 | 4 | FIVN, NABL, RNG, TDC |
| C56 | 4 | CPRT, DXCM, HRL, VSXY |
| C57 | 4 | FISV, FOX, FOXA, GPK |
| C58 | 4 | CHYM, EBAY, ETSY, SEZL |
| C59 | 4 | BA, CTAS, UNF, XYL |
| C60 | 4 | CMG, COLL, OLLI, TPR |
| C61 | 4 | BJRI, CAKE, CBRL, EAT |
| C62 | 4 | FRPT, LW, NWL, TDS |
| C63 | 3 | AZTA, REZI, SONO |
| C64 | 3 | ALKS, CCOI, WOR |
| C65 | 3 | AMR, CNR, HCC |
| C66 | 3 | AMPH, AMRX, LGND |
| C67 | 3 | ADIG, CTVA, HWC |
| C68 | 3 | PTC, RXO, VYLR |
| C69 | 3 | JBGS, PLMR, WU |
| C70 | 3 | FUN, PRKS, WRBY |
| C71 | 3 | COKE, PRGO, VTRS |
| C72 | 3 | FIZZ, GME, RH |
| C73 | 3 | BTSG, EXEL, REGN |
| C74 | 3 | CART, RHI, SIGI |
| C75 | 3 | ACM, BILL, ENR |
| C76 | 3 | T, TMUS, VZ |
| C77 | 3 | AMT, CCI, SBAC |
| C78 | 3 | ANIP, SUPN, VRSN |
| C79 | 3 | AAPL, MSFT, SCHW |
| C80 | 3 | CHTR, CMCSA, QNST |
| C81 | 3 | CENT, CENTA, MDT |
| C82 | 3 | CELH, EL, ELF |
| C83 | 3 | HRB, MMS, MNST |
| C84 | 3 | CORT, ENVA, SLM |
| C85 | 3 | HE, KMX, WINA |
| C86 | 3 | IDXX, JBTM, SOLV |
| C100 | 2 | HCI, MAT |
| C101 | 2 | PRGS, SCHL |
| C102 | 2 | MSI, UVV |
| C103 | 2 | ACHC, PGNY |
| C104 | 2 | EIX, PCG |
| C105 | 2 | FMC, MAN |
| C106 | 2 | PPC, TSN |
| C107 | 2 | APOG, OPCH |
| C108 | 2 | NXST, VSNT |
| C109 | 2 | DMC, SHEN |
| C110 | 2 | AMSF, EIG |
| C111 | 2 | ACIW, DLB |
| C112 | 2 | HUM, UNH |
| C113 | 2 | LYV, TKO |
| C114 | 2 | UNFI, WLY |
| C115 | 2 | FA, MLKN |
| C116 | 2 | ASH, MTN |
| C117 | 2 | CALM, JJSF |
| C118 | 2 | PODD, TNDM |
| C119 | 2 | DPZ, WMG |
| C120 | 2 | ADUS, SPNT |
| C121 | 2 | GSHD, TRUP |
| C122 | 2 | GHC, SMPL |
| C123 | 2 | BGC, PSMT |
| C124 | 2 | SHAK, WING |
| C125 | 2 | CAR, VVV |
| C126 | 2 | IART, SIG |
| C87 | 2 | CASY, MUSA |
| C88 | 2 | ACAD, ARWR |
| C89 | 2 | ADM, BG |
| C90 | 2 | GEF, NPK |
| C91 | 2 | ALHC, RSI |
| C92 | 2 | STAA, TXNM |
| C93 | 2 | HIMS, LIF |
| C94 | 2 | CXW, GEO |
| C95 | 2 | MRNA, MSGK |
| C96 | 2 | HONA, OLED |
| C97 | 2 | CLH, NEU |
| C98 | 2 | ORA, PLAB |
| C99 | 2 | PINS, PTON |
| C127 | 1 | MATW |
| C128 | 1 | SLAB |
| C129 | 1 | SPHR |
| C130 | 1 | UNIT |
| C131 | 1 | PDD |
| C132 | 1 | PAYO |
| C133 | 1 | MATX |
| C134 | 1 | REX |
| C135 | 1 | LNTH |
| C136 | 1 | NSSC |
| C137 | 1 | CERT |
| C138 | 1 | WST |
| C139 | 1 | HRMY |
| C140 | 1 | DAN |
| C141 | 1 | SWKS |
| C142 | 1 | AMC |
| C143 | 1 | SKYD |
| C144 | 1 | SYNA |
| C145 | 1 | CHEF |
| C146 | 1 | MPT |
| C147 | 1 | WKC |
| C148 | 1 | FICO |
| C149 | 1 | PAG |
| C150 | 1 | PRVA |
| C151 | 1 | LTH |
| C152 | 1 | PLNT |
| C153 | 1 | BHF |
| C154 | 1 | CBOE |
| C155 | 1 | HAE |
| C156 | 1 | PM |
| C157 | 1 | COCO |
| C158 | 1 | BRC |
| C159 | 1 | CHWY |
| C160 | 1 | CNK |
| C161 | 1 | NYT |
| C162 | 1 | DVA |
| C163 | 1 | FLO |
| C164 | 1 | TTWO |
| C165 | 1 | HZN |
| C166 | 1 | HAS |
| C167 | 1 | QDEL |
| C168 | 1 | INSP |
| C169 | 1 | LQDA |
| C170 | 1 | WRLD |
| C171 | 1 | SABR |
| C172 | 1 | WEN |
| C173 | 1 | LFST |
| C174 | 1 | LRN |
| C175 | 1 | UTHR |
| C176 | 1 | XPEL |
| C177 | 1 | MBGL |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| PTC | OPCH | 1 | +0.98 | 59 | 60d_ending_2026-12-22 |
| SYNA | OPCH | 2 | +0.94 | 58 | 60d_ending_2026-12-22 |
| SYNA | PTC | 1 | +0.89 | 59 | 60d_ending_2026-12-22 |
| SYNA | RXO | 1 | +0.88 | 59 | 60d_ending_2026-12-22 |
| RXO | OPCH | 1 | +0.86 | 59 | 60d_ending_2026-12-22 |
| ADT | VCYT | 5 | -0.83 | 55 | 60d_ending_2026-12-22 |
| ADT | ECPG | 5 | +0.82 | 55 | 60d_ending_2026-12-22 |
| EGBN | ADT | 5 | +0.81 | 55 | 60d_ending_2026-12-22 |
| LIVN | VCYT | 1 | -0.80 | 59 | 60d_ending_2026-12-22 |
| ADT | IDXX | 2 | +0.79 | 58 | 60d_ending_2026-12-22 |
| OPCH | HAE | 2 | +0.79 | 58 | 60d_ending_2026-12-22 |
| ADT | ADMA | 5 | +0.78 | 55 | 60d_ending_2026-12-22 |
| PAG | EGBN | 5 | +0.78 | 55 | 60d_ending_2026-12-22 |
| IOSP | ECPG | 1 | -0.76 | 59 | 60d_ending_2026-12-22 |
| LQDA | SYNA | 2 | -0.76 | 58 | 60d_ending_2026-12-22 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

630862 score(s) have a forward return.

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
| au-elena-fund | main | False | 12 | 3 | -0.65% | +0.40 | +25.00% |
| au-jordan-retail | main | False | 20 | 15 | +0.39% | +0.22 | +75.00% |
| au-leo-quant | main | False | 22 | 15 | -0.30% | +0.17 | +68.18% |
| au-marcus-fund | main | False | 15 | 12 | +0.87% | +0.12 | +80.00% |
| au-mira-retail | main | False | 10 | 6 | -0.05% | +0.29 | +60.00% |
| au-nina-advanced | main | False | 19 | 12 | -0.57% | +0.07 | +63.16% |
| au-owen-advanced | main | False | 15 | 6 | -0.24% | +0.15 | +40.00% |
| au-priya-quant | main | False | 21 | 13 | -0.86% | +0.15 | +61.90% |
| au-sam-regular | main | False | 17 | 12 | +0.26% | +0.20 | +70.59% |
| rahiakil-grokbot | main | False | 27241 | 1.369e+04 | -0.01% | +0.22 | +50.24% |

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
| close_mismatch | 34 |
| industry_unresolved | 27 |
| market_source | 1 |
| no_session_bar | 1583 |
| sector_mismatch | 1 |
| sector_unresolved | 984 |
| username_mismatch | 1 |

| kind | target | message | source |
| --- | --- | --- | --- |
| close_mismatch | AMAT 2026-11-25 | Report close 322.0400 and yahoo_chart_v8 close 311.1800 differ by 3.5%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | AMD 2026-11-25 | Report close 424.5400 and yahoo_chart_v8 close 406.0300 differ by 4.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | ARM 2026-12-09 | Report close 153.4300 and yahoo_chart_v8 close 161.1400 differ by 4.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | AVGO 2026-12-21 | Report close 394.6200 and yahoo_chart_v8 close 399.7900 differ by 1.3%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | BA 2026-11-25 | Report close 167.2400 and yahoo_chart_v8 close 164.5300 differ by 1.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | BAC 2026-12-03 | Report close 46.6500 and yahoo_chart_v8 close 47.4900 differ by 1.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | CBSH 2026-11-25 | Report close 51.4500 and yahoo_chart_v8 close 54.0200 differ by 4.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | CBSH 2026-11-27 | Report close 51.5800 and yahoo_chart_v8 close 54.1600 differ by 4.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | COIN 2026-12-09 | Report close 98.6700 and yahoo_chart_v8 close 107.3900 differ by 8.1%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | GE 2026-12-09 | Report close 334.7100 and yahoo_chart_v8 close 346.1200 differ by 3.3%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | INTC 2026-12-21 | Report close 58.1200 and yahoo_chart_v8 close 59.2000 differ by 1.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | JPM 2026-11-25 | Report close 322.9600 and yahoo_chart_v8 close 316.7400 differ by 2.0%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | META 2026-11-25 | Report close 628.9600 and yahoo_chart_v8 close 609.8900 differ by 3.1%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | META 2026-12-21 | Report close 712.4600 and yahoo_chart_v8 close 722.4900 differ by 1.4%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | MSTR 2026-12-03 | Report close 64.7300 and yahoo_chart_v8 close 70.9600 differ by 8.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | MU 2026-11-25 | Report close 646.9500 and yahoo_chart_v8 close 601.2500 differ by 7.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | NKE 2026-12-21 | Report close 31.7500 and yahoo_chart_v8 close 32.3900 differ by 2.0%. Returns use the market bar. | yahoo_chart_v8 |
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

2591 further issue row(s) are in the graph and in `ingest_log.json`.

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
