# Agents Unite graph report

Generated 2026-12-30 14:57 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | 9d0f1547c7bc |

Price window requested: 2021-06-17 to 2026-12-31. Yahoo chart bars loaded for 1513 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **NaT**.

## Analysis notes

- Stored 140439 of 1131760 eligible correlation pairs. Pairs with absolute rho below 0.50 are omitted, except the 15 highest and 10 lowest. The median uses every eligible pair. Clusters use the full matrix.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 632962 |
| Batch cohort (open batch/ ref) | 0 |
| Main cohort | 632962 |
| Provisional (not on main) | 0 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 632956 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 1596 | 632962 |

## Batch sentiment

No usable batch sentiment rows for the focus session.

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

No theme hits on the focus session.

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Financials | Industrials | Regulation | 2022-01-18 | 2026-12-11 | 6460 |
| Financials | Industrials | Regulation | 2022-02-02 | 2026-12-08 | 6460 |
| Financials | Industrials | Regulation | 2022-03-14 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-03-14 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-03-14 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-03-14 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-03-14 | 2026-12-10 | 6460 |
| Financials | Industrials | Regulation | 2022-03-14 | 2026-12-11 | 6460 |
| Financials | Industrials | Regulation | 2022-03-14 | 2026-12-24 | 6460 |
| Financials | Industrials | Regulation | 2022-03-14 | 2026-12-28 | 6460 |
| Financials | Industrials | Regulation | 2022-03-31 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-03-31 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-05-06 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-05-06 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-06-15 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-06-30 | 2026-12-07 | 6460 |
| Financials | Industrials | Regulation | 2022-06-30 | 2026-12-24 | 6460 |
| Financials | Industrials | Regulation | 2022-06-30 | 2026-12-29 | 6460 |
| Financials | Industrials | Regulation | 2022-07-20 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-07-20 | 2026-12-04 | 6460 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

No co-mentions on the focus session.

## Return correlation and lead/lag

Window `60d_ending_2026-12-30` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.24. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.
Stored correlation edges: 140439 of 1131760 eligible pairs. Absolute rho below 0.50 is omitted, except the 15 highest and the 10 lowest. The median uses every eligible pair, and clusters use the full matrix.

SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.

### Highest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GOOG | GOOGL | +1.00 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| CRBG | EQH | +0.99 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| FOX | FOXA | +0.99 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| UA | UAA | +0.99 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| AWK | WTRG | +0.99 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| BCO | NATL | +0.98 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| NWS | NWSA | +0.98 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| STX | WDC | +0.98 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| D | NEE | +0.98 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| CENT | CENTA | +0.97 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| ACLS | VECO | +0.97 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| AMAT | LRCX | +0.96 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| ARW | AVT | +0.96 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| CHRW | RXO | +0.96 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| MA | V | +0.96 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| VIAV | WTRG | -0.70 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| GIS | NVT | -0.71 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| NVT | WTRG | -0.71 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| AWK | TTMI | -0.71 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| GIS | TTMI | -0.72 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| TTMI | WTRG | -0.72 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| ADMA | VCYT | -0.72 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| EPAM | VCYT | -0.73 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| ADT | NOW | -0.73 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |
| ECPG | VCYT | -0.75 | 60 | 60d_ending_2026-12-30 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 398 | AAT, ABCB, ABM, ADC, AGCO, AGO, AHCO, AHR, AIZ, AKR, ALG, ALGN, ALLE, AMCR, AMH, AMP, AOS, APAM, APD, APO, ARE, ARES, ASB, ASO, ATR, AUB, AVNT, AVY, AWI, AX, AXTA, BAC, BALL, BANC, BANF, BANR, BBT, BBWI, BBY, BC, BCC, BCPC, BDX, BFS, BKNG, BKU, BLK, BMI, BNL, BOH, BRK.B, BRX, BSX, BX, BXP, C, CALY, CARG, CARR, CASH, CATY, CBRE, CBU, CC, CCK, CCS, CFFN, CFG, CFR, CG, CHCO, CHYM, CLX, CNH, CNM, CNMD, CNO, CNS, COLB, COLM, CON, COO, COR, CPF, CPT, CRBG, CRH, CSL, CSR, CSX, CTRE, CUBE, CURB, CUZ, CVBF, CVCO, CWK, DCOM, DE, DEA, DECK, DEI, DFH, DG, DGX, DHI, DLTR, DOC, DORM, DRI, DUOL, EBC, ECL, EGBN, ELS, EMN, EPC, EPR, EPRT, EQH, ESS, EVR, EVTC, EW, EWBC, EXP, EXR, FAST, FBIN, FBK, FBNC, FBP, FCF, FCPT, FFBC, FFIN, FHB, FHI, FHN, FIBK, FITB, FLG, FNB, FND, FOUR, FRT, FTDR, FTV, FUL, FULT, GATX, GBCI, GBX, GEHC, GIII, GL, GLPI, GOLF, GPC, GRBK, GTY, GWW, GXO, HAFC, HASI, HAYW, HBAN, HCA, HCSG, HD, HFWA, HIW, HLI, HLNE, HNI, HOG, HOMB, HOPE, HR, HSIC, HTH, IBOC, IBP, ICE, ICUI, INDB, INVH, IRT, ISRG, ITW, IVT, JEF, JHX, JLL, JOE, JPM, JXN, KAI, KBH, KD, KDP, KEY, KIM, KKR, KNF, KRC, KRG, KTB, LCII, LEN, LGIH, LII, LIN, LIVN, LKFN, LKQ, LMAT, LNC, LNN, LOW, LPX, LTC, LULU, LZB, MA, MAA, MAC, MAS, MBC, MBIN, MC, MCD, MCO, MD, MET, MHK, MHO, MLM, MMM, MRP, MSCI, MTB, MTH, MTX, MWA, MZTI, NBHC, NBTB, NDAQ, NHI, NIC, NNN, NSC, NTST, NVR, NVST, NWBI, NX, NXRT, O, OC, OHI, OMC, ONB, OZK, PATK, PB, PCAR, PECO, PEN, PFBC, PFG, PFGC, PFS, PHM, PII, PIPR, PJT, PKG, PNC, PNFP, POOL, PPG, PPLI, PRG, PRI, PRK, PRU, PSA, PVH, PYPL, PZZA, R, RBA, REG, REYN, RF, RGA, RJF, RNST, RPM, SBCF, SBH, SBRA, SBSI, SBUX, SCL, SF, SFBS, SFNC, SGI, SHW, SKT, SKY, SLG, SLGN, SMG, SMPL, SON, SPG, SPGI, SSB, SSD, STBA, STE, STEP, SUI, SW, SWK, SYK, SYY, TFC, TFIN, TFX, TGT, THC, THO, TMP, TOL, TOST, TR, TREX, TRMK, TRN, TROW, TRST, TSCO, TTC, TXRH, UA, UAA, UBER, UBSI, UCB, UDR, UE, UFPI, UFPT, UHS, ULTA, UMBF, UNP, USB, USFD, V, VFC, VICI, VLY, VMC, VMRK, VNO, VOYA, VRTS, VTR, WABC, WAFD, WAL, WD, WDFC, WELL, WFC, WGO, WPC, WSBC, WSFS, WSO, WTFC, WWW, WY, XRAY, XYZ, YELP, YETI, YOU, YUM, ZBH, ZION, ZTS |
| C02 | 232 | AA, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AGX, AIT, ALAB, ALGM, ALSN, AMAT, AMD, AME, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ATI, AVAV, AVGO, AVT, AYI, AZZ, BDC, BE, BHE, BWA, BWXT, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, COIN, CR, CRS, CRSR, CRWV, CSCO, CTS, CW, DCI, DELL, DGII, DIOD, DLR, DNOW, DOCN, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EQIX, ESE, ESI, ETN, EZPW, FCFS, FCX, FIX, FLEX, FLR, FLS, FN, FORM, FR, GEV, GGG, GLW, GNRC, GS, GTES, GVA, HLIT, HOOD, HPE, HUBB, HWM, HXL, IBKR, ICHR, IDCC, IESC, IEX, INTC, IPGP, IR, IRM, ITT, IWM, JBL, JCI, KALU, KEYS, KGS, KLAC, KLIC, KN, KRMN, KTOS, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, MARA, MCHP, META, MIR, MKSI, MLI, MOG.A, MP, MPWR, MRCY, MRVL, MS, MSM, MSTR, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NTAP, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, P, PDFS, PENG, PH, PI, PLAB, PLTR, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SEI, SITM, SMCI, SMTC, SNDK, SNPS, SNX, SOFI, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STX, SXI, SYNA, TDY, TEL, TER, TKR, TLN, TPC, TSLA, TSM, TT, TTMI, TXN, UCTT, URI, VECO, VIAV, VICR, VMI, VRT, VSAT, VSH, VST, VSTS, WAB, WCC, WDC, WS, WSC, WWD |
| C03 | 117 | ACGL, ACN, ADBE, ADP, AEE, AEP, AFG, AFL, AIG, AJG, ALL, AON, ATO, AVA, AWK, BF.B, BR, BRO, CAG, CAH, CB, CCEP, CHD, CINF, CL, CMS, CNP, CNXC, COST, CPB, CPK, CSGP, CTSH, D, DTE, DUK, ED, EFX, EG, EHC, ERIE, ES, ETR, EVRG, EXC, EXLS, FDS, FE, G, GIS, HIG, HRB, HSY, IDA, IT, JBGS, KFY, KHC, KMB, KMPR, KNSL, KO, KR, L, LNT, MCK, MDLZ, MDU, MGEE, MKC, MMS, MNST, MO, MORN, MRSH, NEE, NI, NJR, NWN, OGE, OGS, ORI, OTIS, PAYX, PCTY, PEG, PEP, PG, PGR, PNW, POR, POST, PPL, RLI, RNR, ROP, RSG, RYAN, SJM, SO, SR, SRE, STZ, SWX, THG, TRI, TRU, TRV, TYL, UTL, WEC, WM, WMT, WRB, WTRG, WTW, XEL |
| C04 | 67 | AAL, AAMI, ADNT, AIN, AIR, ALGT, ALK, ALV, AMG, APTV, ASTE, ATMU, BEN, BNY, CAVA, CCL, CHH, CRUS, CSW, CVNA, CXT, DAL, DASH, DCH, DOV, EPAC, ESAB, FELE, FERG, FOXF, FSS, GE, GFF, GNTX, H, HLT, HON, IVZ, J, JBLU, KMT, KWR, LAZ, LEA, LUV, MAR, MFP, NCLH, NTRS, OSIS, OSK, PHIN, RCL, RL, SEIC, SNA, STT, TDG, TEX, TNL, UAL, USLM, VCTR, VGNT, VSEC, WH, WT |
| C05 | 52 | AM, APA, AR, BKR, CHRD, CNX, COP, CRC, CRGY, CRK, CVX, DTM, DVN, EOG, EQT, EXE, FANG, FTI, GPOR, HAL, HP, INSW, INVX, KMI, KNTK, LPG, MGY, MTDR, MUR, NE, NFG, NOG, NOV, OII, OKE, OVV, OXY, PR, PTEN, RES, RRC, SLB, SM, TALO, TDW, TRGP, VNOM, VTOL, WFRD, WHD, WMB, XOM |
| C06 | 26 | BGC, BROS, CNXN, CVSA, DAVE, EXPE, INVA, LOPE, MELI, NSIT, NTCT, NWS, NWSA, PAHC, PBH, PRDO, RELY, ROAD, ROCK, SCSC, SHOO, STRA, TRIP, UTI, VCYT, WMS |
| C07 | 21 | ADSK, AGYS, APPF, BLKB, BSY, CRM, CXM, EEFT, GWRE, HQY, HUBS, MANH, PATH, PEGA, QTWO, ROL, SPSC, UPWK, VYX, WAY, WDAY |
| C08 | 20 | ARCB, CHRW, FDX, HTLD, HUBG, JBHT, KNX, LSTR, MRTN, ODFL, RUSHA, RXO, SAFT, SAIA, SNDR, UPS, WERN, WTS, XPO, ZWS |
| C09 | 19 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C10 | 14 | ADMA, APP, COTY, CPAY, DLX, ECPG, ENOV, EPAM, HMN, IPAR, RYN, SEZL, USPH, VCEL |
| C11 | 12 | AKAM, ATEN, CRWD, CVLT, DDOG, EXTR, FFIV, FTNT, NTNX, OKTA, PANW, QLYS |
| C12 | 12 | AMC, APLE, DRH, GTM, HST, PEB, PK, PRSU, RHP, SHO, VAC, XHR |
| C13 | 12 | ALRM, AMN, AORT, ARLO, AXON, BL, DKNG, GMED, HALO, KOP, TILE, ZD |
| C14 | 12 | ADAM, AGNC, AGNT, ARR, BXMT, EFC, FBRT, MMI, NLY, PMT, RITM, STWD |
| C15 | 11 | AESI, BTU, CVS, FIS, IOSP, KEX, MCY, TPL, TRMB, UFCS, UNM |
| C16 | 11 | ABBV, AMGN, BMRN, BMY, GILD, INCY, JNJ, LLY, MRK, PFE, VRTX |
| C17 | 11 | AEO, BKE, BURL, CAKE, CRI, FIVE, GAP, M, ROST, TJX, URBN |
| C18 | 9 | ANDE, CVI, DAR, DINO, MPC, PARR, PBF, PSX, VLO |
| C19 | 9 | ABNB, ELAN, FG, MIDD, PLUS, SARO, SLVM, TMDX, VNT |
| C20 | 9 | ABR, BFAM, CACC, RDDT, RMD, SKYW, SXT, TBBK, VRRM |
| C21 | 9 | CACI, GD, HII, LHX, LMT, NOC, RTX, TXT, VVX |
| C22 | 9 | AAP, ACI, AZO, CRVL, DPZ, JKHY, LYFT, OI, ORLY |
| C23 | 9 | ADT, BOOT, CHDN, CROX, DFIN, FCN, GEN, GKOS, UPBD |
| C24 | 8 | CYTK, KRYS, PTGX, RCUS, ROIV, SRPT, VIR, XNCR |
| C25 | 8 | BYD, CZR, LVS, MCRI, MGM, PENN, RRR, WYNN |
| C26 | 7 | ALB, CDE, GLD, HL, MOS, NEM, RGLD |
| C27 | 7 | CWEN, ENPH, FSLR, NXT, ORA, RUN, SEDG |
| C28 | 7 | ABG, AN, GPI, LAD, SAFE, SAH, WHR |
| C29 | 6 | ALNY, BAX, JBSS, NOW, SCI, SFM |
| C30 | 6 | CI, CNC, ELV, HUM, MOH, UNH |
| C31 | 6 | FDXF, GPN, HGV, REGN, SMP, VLTO |
| C32 | 6 | CALX, DT, MTCH, SHC, SHOP, ZBRA |
| C33 | 6 | BJ, CBOE, CME, GDDY, INTU, VRSK |
| C34 | 6 | BOX, DBX, DOCU, FIVN, RNG, VEEV |
| C35 | 6 | DIS, FOX, FOXA, NXST, VSNT, WMG |
| C36 | 6 | ACT, ESNT, GNW, MTG, NMIH, RDN |
| C37 | 6 | LAMR, LQDT, OUT, SNEX, UGI, WSM |
| C38 | 6 | AMTM, ANF, DKS, IP, KSS, NKE |
| C39 | 6 | CDP, EGP, PLD, REXR, STAG, TRNO |
| C40 | 5 | DD, NBIX, PTCT, TNC, ULS |
| C41 | 5 | FER, HWKN, ITRI, PNR, THRM |
| C42 | 5 | AZTA, REZI, SONO, STAA, TXNM |
| C43 | 5 | ALLY, AXP, BFH, COF, SYF |
| C44 | 5 | BAH, BIIB, IBM, LDOS, SAIC |
| C45 | 5 | CHE, ENSG, LH, OSW, WEN |
| C46 | 5 | BJRI, CBRL, EAT, F, GM |
| C47 | 5 | CDW, HPQ, NABL, RH, TDC |
| C48 | 5 | IART, NFLX, SHAK, SIG, WING |
| C49 | 5 | BCO, DBD, GRMN, NATL, SOLV |
| C50 | 4 | CE, CF, DOW, LYB |
| C51 | 4 | FISV, GPK, JBTM, SIRI |
| C52 | 4 | AMPH, AMRX, LGND, PTC |
| C53 | 4 | SHEN, T, TMUS, VZ |
| C54 | 4 | CART, CUBI, RHI, SIGI |
| C55 | 4 | BTSG, EXEL, JAZZ, TGTX |
| C56 | 4 | AWR, CWT, HTO, MSEX |
| C57 | 4 | HCI, HSTM, LZ, PAYC |
| C58 | 4 | CBT, MSA, OTTR, VC |
| C59 | 4 | DXC, EFOR, NSP, WEX |
| C60 | 4 | DOCS, EBAY, ETSY, PBI |
| C61 | 4 | CPRT, FAF, FNF, HRL |
| C62 | 4 | CMG, LYV, MLKN, TKO |
| C63 | 4 | BA, CTAS, UNF, XYL |
| C64 | 4 | IFF, INGR, OPLN, WLK |
| C65 | 4 | CBSH, NHC, OFG, VTRS |
| C66 | 4 | GNL, PTON, SN, TPR |
| C67 | 4 | EXPO, FLO, IDXX, IIPR |
| C68 | 3 | AMZN, GOOG, GOOGL |
| C69 | 3 | CELH, EL, ELF |
| C70 | 3 | ALKS, CCOI, WOR |
| C71 | 3 | HONA, OLED, VIRT |
| C72 | 3 | AMR, CNR, HCC |
| C73 | 3 | CORT, ENVA, SLM |
| C74 | 3 | ACHC, PGNY, PRVA |
| C75 | 3 | FUN, PRKS, WRBY |
| C76 | 3 | ACM, BILL, ENR |
| C77 | 3 | AMT, CCI, SBAC |
| C78 | 3 | ASTH, OMCL, RDNT |
| C79 | 3 | ADIG, CTVA, HWC |
| C80 | 3 | APOG, LW, OPCH |
| C81 | 3 | GSHD, QNST, TRUP |
| C82 | 3 | AAPL, MSFT, SCHW |
| C83 | 3 | ANIP, SUPN, UTHR |
| C84 | 3 | FRPT, NWL, TDS |
| C85 | 3 | ABT, DXCM, VSXY |
| C86 | 3 | HE, KMX, WINA |
| C87 | 3 | CENT, CENTA, MDT |
| C100 | 2 | PRGS, SCHL |
| C101 | 2 | FIZZ, GME |
| C102 | 2 | EIX, PCG |
| C103 | 2 | ALHC, CNK |
| C104 | 2 | KBR, PSN |
| C105 | 2 | GEF, NPK |
| C106 | 2 | PPC, TSN |
| C107 | 2 | CWST, FA |
| C108 | 2 | CHTR, CMCSA |
| C109 | 2 | UNFI, WLY |
| C110 | 2 | PODD, TNDM |
| C111 | 2 | INSP, MMSI |
| C112 | 2 | LFST, LRN |
| C113 | 2 | PSMT, XPEL |
| C114 | 2 | PLMR, WU |
| C115 | 2 | ADUS, SPNT |
| C116 | 2 | EYE, TTEK |
| C117 | 2 | CAR, VVV |
| C118 | 2 | ACIW, DLB |
| C119 | 2 | ASH, MTN |
| C120 | 2 | CALM, JJSF |
| C121 | 2 | GO, PRGO |
| C88 | 2 | ACAD, ARWR |
| C89 | 2 | HAS, SPHR |
| C90 | 2 | MRNA, MSGK |
| C91 | 2 | CLH, NEU |
| C92 | 2 | CXW, GEO |
| C93 | 2 | HIMS, LIF |
| C94 | 2 | AMSF, EIG |
| C95 | 2 | LAUR, TWLO |
| C96 | 2 | ADM, BG |
| C97 | 2 | FMC, MAN |
| C98 | 2 | CASY, MUSA |
| C99 | 2 | MSI, UVV |
| C122 | 1 | PDD |
| C123 | 1 | SKYD |
| C124 | 1 | UNIT |
| C125 | 1 | MATW |
| C126 | 1 | SLAB |
| C127 | 1 | BRC |
| C128 | 1 | MATX |
| C129 | 1 | MPT |
| C130 | 1 | CHEF |
| C131 | 1 | QDEL |
| C132 | 1 | RSI |
| C133 | 1 | SWKS |
| C134 | 1 | NYT |
| C135 | 1 | WST |
| C136 | 1 | HRMY |
| C137 | 1 | LUMN |
| C138 | 1 | DAN |
| C139 | 1 | EXPD |
| C140 | 1 | SABR |
| C141 | 1 | NSSC |
| C142 | 1 | VYLR |
| C143 | 1 | WRLD |
| C144 | 1 | PAYO |
| C145 | 1 | HZN |
| C146 | 1 | COCO |
| C147 | 1 | HAE |
| C148 | 1 | LNTH |
| C149 | 1 | WKC |
| C150 | 1 | COKE |
| C151 | 1 | COLL |
| C152 | 1 | BHF |
| C153 | 1 | FICO |
| C154 | 1 | PAG |
| C155 | 1 | DMC |
| C156 | 1 | REX |
| C157 | 1 | NAVI |
| C158 | 1 | STC |
| C159 | 1 | CHWY |
| C160 | 1 | GT |
| C161 | 1 | DVA |
| C162 | 1 | LTH |
| C163 | 1 | PM |
| C164 | 1 | LQDA |
| C165 | 1 | GHC |
| C166 | 1 | VRSN |
| C167 | 1 | TTWO |
| C168 | 1 | PINS |
| C169 | 1 | MBGL |
| C170 | 1 | OLLI |
| C171 | 1 | MAT |
| C172 | 1 | PLNT |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| ADT | VCYT | 5 | -0.85 | 55 | 60d_ending_2026-12-30 |
| ADT | ECPG | 5 | +0.83 | 55 | 60d_ending_2026-12-30 |
| PAG | EGBN | 5 | +0.82 | 55 | 60d_ending_2026-12-30 |
| HAE | PAG | 5 | +0.81 | 55 | 60d_ending_2026-12-30 |
| OPCH | HAE | 2 | +0.81 | 58 | 60d_ending_2026-12-30 |
| LIVN | VCYT | 1 | -0.80 | 59 | 60d_ending_2026-12-30 |
| EGBN | ADT | 5 | +0.80 | 55 | 60d_ending_2026-12-30 |
| ADT | IDXX | 2 | +0.79 | 58 | 60d_ending_2026-12-30 |
| PFGC | VCYT | 1 | -0.79 | 59 | 60d_ending_2026-12-30 |
| SFM | VCYT | 5 | +0.78 | 55 | 60d_ending_2026-12-30 |
| IOSP | ECPG | 1 | -0.77 | 59 | 60d_ending_2026-12-30 |
| CROX | VCYT | 5 | -0.77 | 55 | 60d_ending_2026-12-30 |
| ADT | ADMA | 5 | +0.77 | 55 | 60d_ending_2026-12-30 |
| EGBN | CROX | 5 | +0.76 | 55 | 60d_ending_2026-12-30 |
| ADT | EPAM | 5 | +0.76 | 55 | 60d_ending_2026-12-30 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

631359 score(s) have a forward return.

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
| au-elena-fund | main | False | 13 | 4 | -0.60% | +0.39 | +30.77% |
| au-jordan-retail | main | False | 21 | 16 | +0.35% | +0.19 | +76.19% |
| au-leo-quant | main | False | 22 | 15 | -0.26% | +0.13 | +68.18% |
| au-marcus-fund | main | False | 16 | 11 | +0.66% | +0.15 | +68.75% |
| au-mira-retail | main | False | 12 | 8 | -0.01% | +0.21 | +66.67% |
| au-nina-advanced | main | False | 19 | 11 | -0.45% | +0.01 | +57.89% |
| au-owen-advanced | main | False | 16 | 6 | -0.22% | +0.18 | +37.50% |
| au-priya-quant | main | False | 21 | 12 | -0.60% | +0.04 | +57.14% |
| au-sam-regular | main | False | 17 | 11 | +0.21% | +0.19 | +64.71% |
| rahiakil-grokbot | main | False | 26934 | 1.344e+04 | -0.02% | +0.22 | +49.88% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

632956 usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.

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
| close_mismatch | COIN 2026-12-29 | Report close 95.3000 and yahoo_chart_v8 close 96.4000 differ by 1.1%. Returns use the market bar. | yahoo_chart_v8 |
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

2589 further issue row(s) are in the graph and in `ingest_log.json`.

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
