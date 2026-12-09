# Agents Unite graph report

Generated 2026-12-09 15:25 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | 7dd55bfd26ba |

Price window requested: 2021-06-17 to 2026-12-10. Yahoo chart bars loaded for 1512 symbol(s). Yahoo failed for: CHYM. Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **NaT**.

## Analysis notes

- Stored 112993 of 1134771 eligible correlation pairs. Pairs with absolute rho below 0.50 are omitted, except the 15 highest and 10 lowest. The median uses every eligible pair. Clusters use the full matrix.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 623376 |
| Batch cohort (open batch/ ref) | 0 |
| Main cohort | 623376 |
| Provisional (not on main) | 0 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 623370 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 1595 | 623376 |

## Batch sentiment

No usable batch sentiment rows for the focus session.

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

No theme hits on the focus session.

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Financials | Industrials | Regulation | 2022-01-31 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-01-31 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-01-31 | 2026-12-07 | 6460 |
| Financials | Industrials | Regulation | 2022-03-14 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-03-14 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-03-30 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-04-28 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-04-28 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-05-03 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-05-03 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-05-03 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-05-03 | 2026-12-07 | 6460 |
| Financials | Industrials | Regulation | 2022-05-23 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-06-17 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-07-18 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-08-12 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-08-12 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-08-12 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-08-12 | 2026-12-07 | 6460 |
| Financials | Industrials | Regulation | 2022-09-23 | 2026-12-03 | 6460 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

No co-mentions on the focus session.

## Return correlation and lead/lag

Window `60d_ending_2026-12-09` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.21. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.
Stored correlation edges: 112993 of 1134771 eligible pairs. Absolute rho below 0.50 is omitted, except the 15 highest and the 10 lowest. The median uses every eligible pair, and clusters use the full matrix.

SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.

### Highest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GOOG | GOOGL | +1.00 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| CRBG | EQH | +0.99 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| AWK | WTRG | +0.99 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| UA | UAA | +0.99 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| FOX | FOXA | +0.99 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| NWS | NWSA | +0.98 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| BCO | NATL | +0.98 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| CENT | CENTA | +0.98 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| STX | WDC | +0.97 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| D | NEE | +0.97 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| ARW | AVT | +0.97 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| AMAT | LRCX | +0.96 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| QQQ | SPY | +0.96 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| DAL | UAL | +0.96 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| MA | V | +0.96 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| TTMI | WTRG | -0.70 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| GIS | VIAV | -0.70 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| COHU | GIS | -0.70 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| ADMA | VCYT | -0.70 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| ECPG | VCYT | -0.70 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| GIS | KEYS | -0.71 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| EPAM | VCYT | -0.71 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| FORM | GIS | -0.72 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| ADT | NOW | -0.73 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |
| GIS | TTMI | -0.73 | 60 | 60d_ending_2026-12-09 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 344 | AAL, AAT, ABCB, ADC, AGNC, AGO, AHR, AKR, ALGN, ALGT, ALK, ALLE, ALLY, AMCR, AMH, AMP, AOS, APAM, APO, ARE, ARES, ARR, ASB, ASO, AUB, AX, AXP, BAC, BANC, BANF, BANR, BBT, BBY, BC, BCC, BEN, BFS, BKNG, BKU, BLK, BMI, BNL, BNY, BOH, BRC, BRX, BX, BXMT, BXP, BYD, C, CARG, CASH, CATY, CBRE, CBU, CCL, CCS, CFFN, CFG, CFR, CG, CHCO, CLX, COLB, COLM, CPF, CPT, CRBG, CRH, CRI, CSL, CSR, CSW, CTRE, CUBE, CUBI, CURB, CUZ, CVBF, CVCO, CVNA, CWK, DAL, DASH, DCOM, DEA, DECK, DEI, DFH, DHI, DIS, DOC, EBC, ECL, EFC, EGBN, ELS, EPR, EPRT, EQH, ESS, EVR, EVTC, EWBC, EXP, EXR, FBK, FBNC, FBP, FBRT, FCF, FCPT, FERG, FFBC, FFIN, FHB, FHI, FHN, FIBK, FITB, FNB, FND, FOUR, FOXF, FRT, FULT, GBCI, GFF, GIII, GLPI, GRBK, GS, GTY, HAFC, HBAN, HCSG, HD, HFWA, HIW, HLI, HLNE, HNI, HOG, HOMB, HOPE, HR, HSIC, HTH, IBOC, IBP, ICUI, IIPR, INDB, INVH, IRT, IVT, IVZ, IWM, JBLU, JEF, JHX, JLL, JOE, JPM, JXN, KBH, KEY, KIM, KKR, KMB, KMX, KNF, KRC, KRG, KTB, KWR, LAZ, LEN, LGIH, LKFN, LNC, LOW, LPX, LTC, LULU, LUV, LZB, MA, MAA, MAC, MAS, MBC, MBIN, MC, MET, MHK, MHO, MKC, MLKN, MLM, MMM, MRP, MS, MTB, MTH, NBHC, NBTB, NCLH, NFLX, NHI, NIC, NKE, NLY, NNN, NTRS, NTST, NVR, NVST, NWBI, NX, NXST, O, OC, OFG, OHI, OMC, ONB, OZK, PATK, PB, PECO, PENN, PFBC, PFG, PFGC, PFS, PHM, PII, PIPR, PJT, PMT, PNC, PNFP, POOL, PPG, PPLI, PRG, PRK, PRU, PSA, PVH, PYPL, R, RCL, REG, RF, RH, RITM, RJF, RL, RNST, RPM, SBCF, SBH, SBRA, SBSI, SBUX, SF, SFBS, SFNC, SGI, SHW, SIRI, SKT, SKY, SLG, SMG, SOFI, SON, SPG, SSB, SSD, STBA, STT, STWD, SUI, SWK, TFC, TFIN, THO, TMP, TOL, TOST, TREX, TRMK, TROW, TRST, TSCO, UA, UAA, UAL, UBER, UBSI, UCB, UDR, UE, UFPI, UFPT, ULTA, UMBF, UPBD, USB, USFD, V, VCTR, VFC, VICI, VLY, VMC, VMRK, VNO, VOYA, VRTS, VSNT, VTR, WABC, WAFD, WAL, WD, WDFC, WELL, WFC, WGO, WHR, WPC, WSBC, WSFS, WTFC, WWW, XYZ, YELP, YETI, ZION |
| C02 | 222 | AA, AAMI, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AGX, AIT, ALAB, ALGM, AMAT, AMD, AME, AMG, AMKR, ANET, AOSL, APH, ARM, ARMK, AROC, ARW, ASML, ATI, AVAV, AVGO, AVT, AZZ, BDC, BE, BHE, BWA, BWXT, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, COIN, CR, CRS, CRSR, CRWV, CTS, CW, DAN, DCH, DDOG, DELL, DGII, DIOD, DLR, DNOW, DOCN, DOV, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EQIX, ESE, ESI, ETN, EXTR, FCX, FIX, FLEX, FLR, FN, FORM, GEV, GLW, GNRC, GTES, HLIT, HOOD, HPE, HRMY, HUBB, HWM, IBKR, ICHR, IESC, IEX, INTC, IPGP, IRDM, IRM, ITT, JBL, JCI, KEYS, KGS, KLAC, KLIC, KMT, KN, KRMN, KTOS, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, MARA, MCHP, MKSI, MOG.A, MP, MPWR, MRCY, MRVL, MSTR, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NTAP, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, P, PDFS, PENG, PH, PI, PLAB, PLTR, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SEI, SITM, SLAB, SMCI, SMTC, SNDK, SNPS, SNX, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STX, SXI, TDY, TEL, TER, TKR, TLN, TPC, TSLA, TSM, TT, TTMI, TWLO, TXN, UCTT, URI, UTI, VECO, VGNT, VIAV, VICR, VMI, VRT, VSAT, VSH, VST, WAB, WCC, WDC, WS, WSC, WT, WWD |
| C03 | 74 | ACGL, ACI, ADP, AFG, AFL, AIG, AJG, ALL, AON, ATR, AVY, AWK, BALL, BF.B, BJ, BRO, CAG, CB, CCEP, CCK, CHD, CINF, CL, COST, CPB, CPRT, CSGP, CWST, EFX, EG, ERIE, FIZZ, GIS, HIG, HRB, HSY, KDP, KFY, KHC, KNSL, KO, KR, L, MDLZ, MMS, MNST, MRSH, MZTI, ORI, OTIS, PAYX, PEP, PG, PGR, POST, REYN, RLI, RNR, ROP, RSG, RYAN, SJM, SLGN, STZ, THG, TRU, TRV, TYL, WM, WMT, WRB, WTRG, WTW, WY |
| C04 | 50 | AM, APA, AR, BKR, CHRD, CNX, COP, CRC, CRGY, CRK, CVX, DTM, DVN, EOG, EQT, EXE, FANG, FTI, GPOR, HAL, HP, INVX, KMI, KNTK, MGY, MTDR, MUR, NE, NFG, NOG, NOV, OII, OKE, OVV, OXY, PR, PTEN, RES, RRC, SLB, SM, TALO, TDW, TRGP, VNOM, VTOL, WFRD, WHD, WMB, XOM |
| C05 | 40 | ADNT, AGCO, ALG, ALV, APD, APTV, AVNT, AWI, AXTA, CALY, CBT, CNH, CNO, CNS, CSX, DE, EMN, FAST, FTV, FUL, GATX, GBX, GNTX, GWW, ITW, J, KAI, LEA, LNN, MSA, MTX, NSC, OSK, OTTR, PHIN, SCL, TRN, TTC, UNP, VC |
| C06 | 39 | AEE, AEP, ATO, AVA, AWR, CMS, CNP, CPK, CWT, D, DTE, DUK, ED, ES, ETR, EVRG, EXC, FE, IDA, JBGS, LNT, MGEE, MSEX, NEE, NI, NJR, NWN, OGE, OGS, PEG, PNW, PPL, SO, SR, SRE, SWX, UTL, WEC, XEL |
| C07 | 33 | AIN, AIR, ALSN, APG, ASTE, ATMU, AYI, CARR, CRUS, CXT, DCI, DD, EPAC, ESAB, FELE, FLS, FSS, GE, GVA, HXL, IDCC, IR, MIR, MLI, OSIS, SARO, SEIC, SNA, TDG, TEX, TNC, USLM, VSEC |
| C08 | 28 | AHCO, BDX, CDW, CNMD, CON, COO, CRVL, DUOL, HCA, ISRG, JKHY, KD, LIVN, LMAT, LYFT, MCD, MD, MDT, OMCL, RDNT, STE, SYK, TFX, THC, UHS, YOU, YUM, ZBH |
| C09 | 27 | BROS, CNXN, CVSA, DAVE, EXPE, GTM, HON, INVA, LOPE, MDU, MELI, NTCT, NWS, NWSA, PAHC, PBH, PRDO, RELY, ROAD, ROCK, SCSC, SHOO, STRA, TRIP, VCYT, WMS, ZTS |
| C10 | 26 | ACN, ADBE, AGYS, BLKB, CNXC, CRM, CTSH, CXM, DXC, EFOR, EXLS, EXPO, G, GWRE, HSTM, HUBS, IT, LZ, MANH, PATH, PAYC, PCTY, PEGA, PINS, TRI, WDAY |
| C11 | 20 | ARCB, CHRW, FDX, GXO, HTLD, HUBG, JBHT, KNX, LSTR, MRTN, ODFL, PCAR, RUSHA, SAIA, SNDR, UPS, WERN, WTS, XPO, ZWS |
| C12 | 19 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C13 | 19 | ADSK, APPF, BSY, DOCS, EEFT, FDS, HQY, ICE, INTU, MCO, MORN, MSCI, NDAQ, QTWO, SPGI, UPWK, VEEV, VYX, WAY |
| C14 | 18 | ABBV, AMGN, BMRN, BMY, CI, DG, DLTR, EPC, GILD, GO, INCY, JNJ, LLY, MRK, PFE, TGT, VRTX, WINA |
| C15 | 16 | APLE, CHH, DRH, H, HLT, HST, MAR, PEB, PK, PRSU, RHP, SHO, TNL, VAC, WH, XHR |
| C16 | 14 | AGNT, ALRM, AMN, AORT, ARLO, AXON, BL, DKNG, GMED, HALO, INGR, KOP, TILE, ZD |
| C17 | 13 | APP, COTY, CPAY, DLX, ENOV, HMN, IPAR, MSI, PRVA, RYN, USPH, VCEL, WU |
| C18 | 12 | AKAM, ATEN, CRWD, CSCO, CVLT, FFIV, FTNT, MFP, NTNX, OKTA, PANW, QLYS |
| C19 | 11 | BCO, BSX, DBD, EYE, GRMN, LII, NATL, PEN, PSMT, WSO, XYL |
| C20 | 10 | ABR, ADAM, BFAM, CACC, MMSI, RDDT, RMD, SKYW, SXT, TBBK |
| C21 | 10 | CHE, DORM, EAT, ENSG, GEHC, HAYW, LCII, OSW, SMPL, WEN |
| C22 | 10 | ADT, BOOT, CHDN, CROX, DFIN, FCN, GKOS, KMPR, RBA, TXT |
| C23 | 9 | ACT, ESNT, FAF, FNF, GNW, MTG, NMIH, RDN, STC |
| C24 | 9 | AEO, BBWI, BKE, BURL, GAP, M, ROST, TJX, URBN |
| C25 | 8 | ANDE, CVS, FIS, IOSP, MCY, TRMB, UFCS, UNM |
| C26 | 8 | CVI, DAR, DINO, MPC, PARR, PBF, PSX, VLO |
| C27 | 8 | CWEN, ENPH, FSLR, HASI, NXT, ORA, RUN, SEDG |
| C28 | 8 | EZPW, FCFS, FR, GGG, KALU, MRNA, MSGK, MSM |
| C29 | 8 | CACI, GD, HII, LHX, LMT, NOC, RTX, VVX |
| C30 | 8 | ALNY, BAX, JBSS, NOW, NSP, PBI, SCI, SFM |
| C31 | 7 | CALX, DT, MTCH, SHC, SHOP, SYY, ZBRA |
| C32 | 7 | ALB, CDE, GLD, HL, MOS, NEM, RGLD |
| C33 | 7 | ADMA, COLL, ECPG, EPAM, PGNY, PLMR, VRSK |
| C34 | 7 | BCPC, CDP, EGP, PLD, REXR, STAG, TRNO |
| C35 | 6 | KRYS, PTGX, ROIV, TGTX, VIR, XNCR |
| C36 | 6 | LAMR, LQDT, OUT, SNEX, UGI, WSM |
| C37 | 6 | FDXF, GPN, HGV, REGN, SMP, VLTO |
| C38 | 6 | AIZ, FLG, GL, LKQ, PRI, TR |
| C39 | 6 | BJRI, CAKE, DRI, FIVE, OLLI, TXRH |
| C40 | 6 | ABG, AN, GPI, LAD, SAFE, SAH |
| C41 | 6 | CAR, FBIN, FG, FTDR, HE, VNT |
| C42 | 5 | ALKS, ARWR, CYTK, RCUS, SRPT |
| C43 | 5 | FER, HWKN, ITRI, PNR, THRM |
| C44 | 5 | BAH, KBR, LDOS, PSN, SAIC |
| C45 | 5 | CNC, ELV, GHC, MOH, TSN |
| C46 | 5 | ABNB, ELAN, SLVM, STEP, TMDX |
| C47 | 5 | AAP, AZO, OI, ORLY, XRAY |
| C48 | 5 | ABT, CNM, DXCM, PODD, TNDM |
| C49 | 5 | GNL, MWA, PTON, PZZA, TPR |
| C50 | 4 | AESI, EXPD, KEX, TPL |
| C51 | 4 | EXEL, JAZZ, NBIX, PTCT |
| C52 | 4 | AMR, BTU, CNR, HCC |
| C53 | 4 | FISV, FOX, FOXA, GPK |
| C54 | 4 | FRPT, LW, NWL, TDS |
| C55 | 4 | ACHC, EW, JBTM, MIDD |
| C56 | 4 | IDXX, LVS, SOLV, WYNN |
| C57 | 4 | EHC, MO, PM, UVV |
| C58 | 4 | GEF, IP, PKG, SW |
| C59 | 4 | AMTM, ANF, DKS, KSS |
| C60 | 4 | CAH, COR, MCK, NHC |
| C61 | 3 | CF, DOW, LYB |
| C62 | 3 | PTC, RXO, VYLR |
| C63 | 3 | CELH, EL, ELF |
| C64 | 3 | AZTA, REZI, SONO |
| C65 | 3 | AMPH, AMRX, LGND |
| C66 | 3 | FIVN, RNG, VSTS |
| C67 | 3 | IBM, NABL, TDC |
| C68 | 3 | CC, CE, SWKS |
| C69 | 3 | HONA, OLED, VIRT |
| C70 | 3 | NSIT, NSSC, PLUS |
| C71 | 3 | COCO, EBAY, HAE |
| C72 | 3 | FUN, PRKS, WRBY |
| C73 | 3 | GSHD, QNST, TRUP |
| C74 | 3 | AMT, CCI, SBAC |
| C75 | 3 | CART, RHI, SIGI |
| C76 | 3 | ACM, BILL, ENR |
| C77 | 3 | BFH, COF, SYF |
| C78 | 3 | CENT, CENTA, HAS |
| C79 | 3 | ADIG, CTVA, HWC |
| C80 | 3 | GOLF, IFF, OPLN |
| C81 | 3 | APOG, NXRT, OPCH |
| C82 | 3 | T, TMUS, VZ |
| C83 | 3 | CTAS, SPSC, UNF |
| C84 | 3 | CBOE, CME, GDDY |
| C85 | 3 | BOX, DBX, DOCU |
| C86 | 3 | ASTH, DVA, STAA |
| C87 | 3 | GEN, MGM, ROL |
| C88 | 3 | ABM, BRK.B, RGA |
| C89 | 3 | BR, CHTR, CMCSA |
| C90 | 3 | CAVA, CMG, TKO |
| C91 | 3 | CZR, LYV, SN |
| C92 | 3 | F, GM, GPC |
| C93 | 3 | AMZN, GOOG, GOOGL |
| C94 | 3 | ADM, BG, HPQ |
| C100 | 2 | AAPL, MSFT |
| C101 | 2 | MCRI, RRR |
| C102 | 2 | BGC, QDEL |
| C103 | 2 | AMC, SUPN |
| C104 | 2 | CXW, GEO |
| C105 | 2 | CORT, SLM |
| C106 | 2 | CLH, NEU |
| C107 | 2 | META, ULS |
| C108 | 2 | ANIP, VRSN |
| C109 | 2 | PLNT, SEZL |
| C110 | 2 | FMC, MAN |
| C111 | 2 | ADUS, SPNT |
| C112 | 2 | HUM, UNH |
| C113 | 2 | AMSF, EIG |
| C114 | 2 | ENVA, WRLD |
| C115 | 2 | HRL, VSXY |
| C116 | 2 | CBRL, MATW |
| C117 | 2 | UNFI, WLY |
| C118 | 2 | DMC, LRN |
| C119 | 2 | CBSH, PRGS |
| C120 | 2 | PRGO, VTRS |
| C121 | 2 | ACIW, DLB |
| C122 | 2 | FA, WEX |
| C123 | 2 | DGX, LH |
| C124 | 2 | MBGL, TTEK |
| C125 | 2 | HTO, POR |
| C126 | 2 | SHAK, WING |
| C127 | 2 | ASH, MTN |
| C128 | 2 | ETSY, MMI |
| C129 | 2 | FLO, JJSF |
| C130 | 2 | IART, SIG |
| C131 | 2 | DPZ, WMG |
| C132 | 2 | LIN, WLK |
| C95 | 2 | CASY, MUSA |
| C96 | 2 | INSW, LPG |
| C97 | 2 | EIX, PCG |
| C98 | 2 | HIMS, LIF |
| C99 | 2 | CCOI, SHEN |
| C133 | 1 | MATX |
| C134 | 1 | SCHL |
| C135 | 1 | UTHR |
| C136 | 1 | SABR |
| C137 | 1 | TXNM |
| C138 | 1 | REX |
| C139 | 1 | SKYD |
| C140 | 1 | WST |
| C141 | 1 | LAUR |
| C142 | 1 | NPK |
| C143 | 1 | GT |
| C144 | 1 | SAFT |
| C145 | 1 | LUMN |
| C146 | 1 | BHF |
| C147 | 1 | SYNA |
| C148 | 1 | OGN |
| C149 | 1 | GME |
| C150 | 1 | ACAD |
| C151 | 1 | TTWO |
| C152 | 1 | INSP |
| C153 | 1 | SCHW |
| C154 | 1 | PDD |
| C155 | 1 | VVV |
| C156 | 1 | NAVI |
| C157 | 1 | UNIT |
| C158 | 1 | CNK |
| C159 | 1 | HZN |
| C160 | 1 | SPHR |
| C161 | 1 | BTSG |
| C162 | 1 | MKTX |
| C163 | 1 | FICO |
| C164 | 1 | PAG |
| C165 | 1 | BIIB |
| C166 | 1 | NYT |
| C167 | 1 | CALM |
| C168 | 1 | WKC |
| C169 | 1 | LNTH |
| C170 | 1 | LTH |
| C171 | 1 | ALHC |
| C172 | 1 | RSI |
| C173 | 1 | PPC |
| C174 | 1 | VRRM |
| C175 | 1 | HCI |
| C176 | 1 | MAT |
| C177 | 1 | XPEL |
| C178 | 1 | COKE |
| C179 | 1 | LFST |
| C180 | 1 | BA |
| C181 | 1 | LQDA |
| C182 | 1 | WOR |
| C183 | 1 | CHWY |
| C184 | 1 | MPT |
| C185 | 1 | CHEF |
| C186 | 1 | PAYO |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| PTC | OPCH | 1 | +0.95 | 59 | 60d_ending_2026-12-09 |
| EGBN | ADT | 5 | +0.83 | 55 | 60d_ending_2026-12-09 |
| RXO | OPCH | 1 | +0.83 | 59 | 60d_ending_2026-12-09 |
| ADT | VCYT | 5 | -0.81 | 55 | 60d_ending_2026-12-09 |
| OPCH | HAE | 2 | +0.80 | 58 | 60d_ending_2026-12-09 |
| ADT | ECPG | 5 | +0.79 | 55 | 60d_ending_2026-12-09 |
| LIVN | VCYT | 1 | -0.79 | 59 | 60d_ending_2026-12-09 |
| PAG | EGBN | 5 | +0.79 | 55 | 60d_ending_2026-12-09 |
| ADT | IDXX | 2 | +0.78 | 58 | 60d_ending_2026-12-09 |
| IOSP | ECPG | 1 | -0.77 | 59 | 60d_ending_2026-12-09 |
| EGBN | CROX | 5 | +0.77 | 55 | 60d_ending_2026-12-09 |
| IOSP | VCYT | 1 | +0.77 | 59 | 60d_ending_2026-12-09 |
| VCYT | ADIG | 5 | +0.76 | 55 | 60d_ending_2026-12-09 |
| JBSS | VCYT | 5 | +0.75 | 55 | 60d_ending_2026-12-09 |
| LSTR | YOU | 5 | -0.75 | 55 | 60d_ending_2026-12-09 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

621809 score(s) have a forward return.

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
| au-elena-fund | main | False | 8 | 4 | +0.36% | +0.42 | +50.00% |
| au-jordan-retail | main | False | 13 | 11 | +0.99% | +0.25 | +84.62% |
| au-leo-quant | main | False | 16 | 12 | +0.45% | +0.27 | +75.00% |
| au-marcus-fund | main | False | 13 | 11 | +0.75% | +0.17 | +84.62% |
| au-mira-retail | main | False | 6 | 5 | +1.43% | +0.49 | +83.33% |
| au-nina-advanced | main | False | 11 | 8 | +0.17% | +0.31 | +72.73% |
| au-owen-advanced | main | False | 10 | 5 | +0.20% | +0.06 | +50.00% |
| au-priya-quant | main | False | 14 | 11 | -0.90% | +0.17 | +78.57% |
| au-sam-regular | main | False | 10 | 9 | +1.01% | +0.29 | +90.00% |
| rahiakil-grokbot | main | False | 25294 | 1.27e+04 | +0.01% | +0.22 | +50.21% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

623370 usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.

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
| close_mismatch | 23 |
| industry_unresolved | 27 |
| market_source | 2 |
| no_session_bar | 1557 |
| sector_mismatch | 1 |
| sector_unresolved | 984 |
| username_mismatch | 1 |

| kind | target | message | source |
| --- | --- | --- | --- |
| close_mismatch | AMAT 2026-11-25 | Report close 322.0400 and yahoo_chart_v8 close 311.1800 differ by 3.5%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | AMD 2026-11-25 | Report close 424.5400 and yahoo_chart_v8 close 406.0300 differ by 4.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | BA 2026-11-25 | Report close 167.2400 and yahoo_chart_v8 close 164.5300 differ by 1.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | BAC 2026-12-03 | Report close 46.6500 and yahoo_chart_v8 close 47.4900 differ by 1.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | CBSH 2026-11-25 | Report close 51.4500 and yahoo_chart_v8 close 54.0200 differ by 4.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | CBSH 2026-11-27 | Report close 51.5800 and yahoo_chart_v8 close 54.1600 differ by 4.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | JPM 2026-11-25 | Report close 322.9600 and yahoo_chart_v8 close 316.7400 differ by 2.0%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | META 2026-11-25 | Report close 628.9600 and yahoo_chart_v8 close 609.8900 differ by 3.1%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | MSTR 2026-12-03 | Report close 64.7300 and yahoo_chart_v8 close 70.9600 differ by 8.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | MU 2026-11-25 | Report close 646.9500 and yahoo_chart_v8 close 601.2500 differ by 7.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | PFE 2026-12-03 | Report close 28.7700 and yahoo_chart_v8 close 28.3200 differ by 1.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | PLTR 2026-11-25 | Report close 172.1700 and yahoo_chart_v8 close 163.5900 differ by 5.2%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | PYPL 2026-11-25 | Report close 59.1400 and yahoo_chart_v8 close 57.8100 differ by 2.3%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | QCOM 2026-12-03 | Report close 166.0100 and yahoo_chart_v8 close 169.0300 differ by 1.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | QQQ 2026-12-03 | Report close 657.4700 and yahoo_chart_v8 close 672.1600 differ by 2.2%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | RTX 2026-11-25 | Report close 198.4800 and yahoo_chart_v8 close 196.1900 differ by 1.2%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | SITM 2026-11-25 | Report close 386.1300 and yahoo_chart_v8 close 128.7100 differ by 200.0%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | SITM 2026-11-27 | Report close 413.3100 and yahoo_chart_v8 close 137.7700 differ by 200.0%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | SITM 2026-11-30 | Report close 440.9500 and yahoo_chart_v8 close 146.9833 differ by 200.0%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | SITM 2026-12-01 | Report close 463.5000 and yahoo_chart_v8 close 154.5000 differ by 200.0%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | SITM 2026-12-02 | Report close 452.8000 and yahoo_chart_v8 close 150.9333 differ by 200.0%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | SOFI 2026-11-25 | Report close 13.3700 and yahoo_chart_v8 close 13.0700 differ by 2.3%. Returns use the market bar. | yahoo_chart_v8 |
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
| industry_unresolved | ETSY | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | GLD | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | GME | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | HIMS | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | HUBS | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | IWM | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | LYFT | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |

2555 further issue row(s) are in the graph and in `ingest_log.json`.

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
