# Agents Unite graph report

Generated 2026-12-24 14:39 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | 1a64bd447973 |

Price window requested: 2021-06-17 to 2026-12-25. Yahoo chart bars loaded for 1513 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **NaT**.

## Analysis notes

- Stored 130372 of 1131760 eligible correlation pairs. Pairs with absolute rho below 0.50 are omitted, except the 15 highest and 10 lowest. The median uses every eligible pair. Clusters use the full matrix.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 633957 |
| Batch cohort (open batch/ ref) | 0 |
| Main cohort | 633957 |
| Provisional (not on main) | 0 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 633951 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 1596 | 633957 |

## Batch sentiment

No usable batch sentiment rows for the focus session.

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

No theme hits on the focus session.

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Financials | Industrials | Regulation | 2022-02-18 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-02-18 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-02-18 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-02-18 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-02-18 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-02-18 | 2026-12-18 | 6460 |
| Financials | Industrials | Regulation | 2022-02-18 | 2026-12-21 | 6460 |
| Financials | Industrials | Regulation | 2022-02-18 | 2026-12-22 | 6460 |
| Financials | Industrials | Regulation | 2022-03-28 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-03-28 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-03-28 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-03-28 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-03-28 | 2026-12-07 | 6460 |
| Financials | Industrials | Regulation | 2022-03-28 | 2026-12-08 | 6460 |
| Financials | Industrials | Regulation | 2022-03-28 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-03-28 | 2026-12-11 | 6460 |
| Financials | Industrials | Regulation | 2022-03-28 | 2026-12-18 | 6460 |
| Financials | Industrials | Regulation | 2022-03-28 | 2026-12-21 | 6460 |
| Financials | Industrials | Regulation | 2022-03-28 | 2026-12-22 | 6460 |
| Financials | Industrials | Regulation | 2022-06-08 | 2026-12-22 | 6460 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

No co-mentions on the focus session.

## Return correlation and lead/lag

Window `60d_ending_2026-12-24` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.24. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.
Stored correlation edges: 130372 of 1131760 eligible pairs. Absolute rho below 0.50 is omitted, except the 15 highest and the 10 lowest. The median uses every eligible pair, and clusters use the full matrix.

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
| NWS | NWSA | +0.98 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| D | NEE | +0.98 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| CENT | CENTA | +0.97 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| BCO | NATL | +0.97 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| ACLS | VECO | +0.97 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| ARW | AVT | +0.97 | 59 | 60d_ending_2026-12-24 | pearson_adj_close |
| AMAT | LRCX | +0.96 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| MA | V | +0.96 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| QQQ | SPY | +0.96 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| AEIS | GIS | -0.69 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| GIS | SANM | -0.69 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| GIS | KEYS | -0.70 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| ADMA | VCYT | -0.71 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| FORM | GIS | -0.71 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| GIS | NVT | -0.71 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| EPAM | VCYT | -0.72 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| GIS | TTMI | -0.72 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| ADT | NOW | -0.72 | 60 | 60d_ending_2026-12-24 | pearson_adj_close |
| ECPG | VCYT | -0.73 | 59 | 60d_ending_2026-12-24 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 303 | ABCB, ABM, ABT, AIN, AIZ, ALGN, ALLE, ALRM, AMCR, AMP, AOS, APAM, APO, APOG, APPF, ARES, ASB, AUB, AVY, AWI, AX, AXTA, BAC, BALL, BANC, BANF, BANR, BBT, BBWI, BBY, BC, BCC, BCPC, BDX, BKNG, BKU, BLK, BMI, BOH, BRK.B, BX, C, CAKE, CALY, CARG, CASH, CATY, CAVA, CBRE, CBSH, CBU, CCK, CCL, CCS, CFFN, CFG, CFR, CG, CHCO, CHH, CNM, CNMD, CNS, COLB, COO, COR, CPF, CRH, CSL, CSX, CUBI, CVBF, CVCO, CVNA, CWK, DASH, DCOM, DECK, DFH, DG, DGX, DHI, DLTR, DRI, DUOL, EBAY, EBC, ECL, EEFT, EGBN, EPAC, EVR, EVTC, EW, EWBC, EXP, FAST, FBIN, FBK, FBNC, FBP, FCF, FDX, FFBC, FFIN, FHB, FHI, FHN, FIBK, FITB, FNB, FND, FOUR, FTDR, FUL, FULT, GATX, GBCI, GBX, GEHC, GIII, GOLF, GPC, GRBK, GWW, GXO, H, HAFC, HASI, HCSG, HD, HFWA, HLI, HLNE, HLT, HOG, HOMB, HOPE, HQY, HSIC, HTH, IBOC, IBP, ICUI, INDB, ISRG, ITW, JEF, JHX, JOE, JPM, KAI, KBH, KD, KEY, KKR, KNF, KTB, LEN, LGIH, LIVN, LKFN, LMAT, LOW, LPX, LULU, MA, MAR, MAS, MBC, MBIN, MC, MCD, MCO, MHK, MHO, MLM, MMM, MMSI, MSCI, MTB, MTH, MTX, MWA, MZTI, NBHC, NBTB, NCLH, NDAQ, NIC, NSC, NVR, NVST, NWBI, NX, OC, OFG, OMCL, ONB, OZK, PATK, PB, PFBC, PFGC, PFS, PHIN, PHM, PII, PIPR, PJT, PKG, PNC, PNFP, POOL, PPG, PRG, PRK, PVH, PYPL, PZZA, R, RCL, REYN, RF, RJF, RL, RNST, RPM, SBCF, SBH, SBSI, SBUX, SF, SFBS, SFNC, SGI, SHW, SKY, SMG, SON, SPGI, SSB, SSD, STBA, STE, SW, SWK, SYK, TFC, TFIN, TFX, TGT, THO, TMP, TNL, TOL, TREX, TRMK, TRN, TROW, TRST, TTC, TXRH, UA, UAA, UBER, UBSI, UCB, UFPI, UFPT, ULTA, UMBF, UNP, UPS, USB, USFD, V, VFC, VLY, VMC, VRTS, WABC, WAFD, WAL, WDFC, WFC, WGO, WH, WHR, WSBC, WSFS, WTFC, WWW, WY, XRAY, XYZ, YELP, YETI, YOU, YUM, ZBH, ZION, ZTS |
| C02 | 252 | AA, AAMI, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AESI, AGX, AIT, ALAB, ALGM, ALSN, AMAT, AMD, AME, AMG, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ASTE, ATI, AVGO, AVNT, AVT, AZZ, BDC, BE, BEN, BHE, BNY, BWA, BWXT, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, COIN, CR, CRSR, CRUS, CRWV, CSCO, CSW, CTS, CW, DCI, DDOG, DELL, DGII, DIOD, DLR, DNOW, DOCN, DOV, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EQIX, ESE, ESI, ETN, FCX, FELE, FERG, FIX, FLEX, FLR, FLS, FN, FORM, FSS, GEV, GFF, GLW, GNRC, GS, GTES, GVA, HLIT, HON, HOOD, HPE, HUBB, HWM, IBKR, ICHR, IDCC, IESC, IEX, INTC, IPGP, IR, IRM, ITT, IVZ, IWM, JBL, JCI, KEX, KEYS, KGS, KLAC, KLIC, KMT, KN, KTOS, KWR, LAZ, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, MARA, MCHP, META, MFP, MIR, MKSI, MLI, MOG.A, MP, MPWR, MRCY, MRVL, MS, MSTR, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NTAP, NTCT, NTNX, NTRS, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, OSK, P, PDFS, PENG, PH, PI, PLTR, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SEI, SEIC, SITM, SMCI, SMTC, SNA, SNDK, SNPS, SNX, SOFI, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STT, STX, SXI, TDY, TEL, TER, TEX, TKR, TLN, TPC, TSLA, TSM, TT, TTMI, TWLO, TXN, UCTT, URI, VCTR, VECO, VIAV, VICR, VMI, VRT, VSAT, VSH, VST, VSTS, WAB, WCC, WDC, WS, WSC, WT, WWD |
| C03 | 85 | AAT, ADC, AHR, AKR, AMH, ARE, AWK, AWR, BF.B, BFS, BNL, BRX, BSX, BXP, CAG, CLX, CPB, CPT, CSGP, CSR, CTRE, CUBE, CURB, CUZ, CWST, CWT, DEA, DEI, DOC, DPZ, ELS, EPR, EPRT, ESS, EXR, FCPT, FRT, GIS, GLPI, GTY, HIW, HR, HSY, INVH, IRT, IVT, KHC, KIM, KRC, KRG, LTC, MAA, MAC, MD, MKC, MRP, MSEX, NHI, NNN, NTST, NXRT, O, OHI, OTIS, PECO, PEN, PSA, REG, RSG, SBRA, SKT, SLG, SPG, SUI, UDR, UE, VICI, VMRK, VNO, VTR, WD, WELL, WM, WPC, WTRG |
| C04 | 67 | ACGL, ACN, ADP, AFG, AFL, AIG, AJG, ALL, AON, BLKB, BR, BRO, CB, CCEP, CHD, CINF, CL, CME, CNXC, COST, CTSH, EFX, EG, EHC, ERIE, EXLS, EXPO, FDS, G, GDDY, HIG, ICE, IT, KMB, KMPR, KNSL, KO, KR, L, MDLZ, MO, MORN, MRSH, NSP, ORI, PAYX, PEP, PG, PGR, POST, QTWO, RLI, RNR, ROP, RYAN, SJM, STZ, THG, TRI, TRU, TRV, TYL, VRSK, VYX, WMT, WRB, WTW |
| C05 | 52 | AM, APA, AR, BKR, CHRD, CNX, COP, CRC, CRGY, CRK, CVX, DTM, DVN, EOG, EQT, EXE, FANG, FTI, GPOR, HAL, HP, INSW, INVX, KMI, KNTK, LPG, MGY, MTDR, MUR, NE, NFG, NOG, NOV, OII, OKE, OVV, OXY, PR, PTEN, RES, RRC, SLB, SM, TALO, TDW, TRGP, VNOM, VTOL, WFRD, WHD, WMB, XOM |
| C06 | 39 | AEE, AEP, AGO, ATO, AVA, CMS, CNP, CPK, D, DTE, DUK, ED, ES, ETR, EVRG, EXC, FE, IDA, JBGS, LNT, MDU, MGEE, NEE, NI, NJR, NWN, OGE, OGS, PEG, PNW, POR, PPL, SO, SR, SRE, SWX, UTL, WEC, XEL |
| C07 | 26 | BROS, CNXN, CVSA, DAVE, EXPE, GTM, INVA, LAUR, LOPE, MELI, NSIT, NWS, NWSA, PAHC, PBH, PRDO, RELY, ROAD, ROCK, SCSC, SHOO, STRA, TRIP, UTI, VCYT, WMS |
| C08 | 24 | AAL, AIR, ALGT, ALK, ATMU, AYI, CXT, DAL, ELAN, ESAB, FG, FOXF, GE, JBLU, LUV, MIDD, OSIS, SARO, STEP, TDG, UAL, USLM, VNT, VSEC |
| C09 | 23 | AGCO, ALG, APD, CARR, CC, CNH, CNO, CRBG, DE, EMN, EQH, GL, HBAN, JXN, LIN, LNC, LNN, MET, PFG, PRI, PRU, RGA, VOYA |
| C10 | 22 | ADBE, ADSK, AGYS, BSY, CRM, CXM, DOCS, DXC, EFOR, GWRE, HUBS, MANH, PATH, PAYC, PBI, PCTY, PEGA, SPSC, UPWK, VEEV, WAY, WDAY |
| C11 | 19 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C12 | 17 | ARCB, CHRW, EXPD, HTLD, JBHT, KNX, LSTR, MRTN, ODFL, RUSHA, SAFT, SAIA, SNDR, WERN, WTS, XPO, ZWS |
| C13 | 14 | ADMA, APP, COTY, DLX, ECPG, ENOV, EPAM, HMN, IPAR, RYN, SEZL, USPH, VCEL, WRBY |
| C14 | 13 | BJRI, CBRL, CHE, DORM, EAT, ENSG, FTV, HAYW, JLL, LCII, LH, OSW, SCL |
| C15 | 13 | AEO, ASO, BKE, BURL, CRI, EPC, FIVE, GAP, M, ROST, TJX, TSCO, URBN |
| C16 | 12 | ADAM, AGNC, AGNT, ARR, BXMT, EFC, FBRT, MMI, NLY, PMT, RITM, STWD |
| C17 | 11 | ABBV, AMGN, BMRN, BMY, GILD, INCY, JNJ, LLY, MRK, PFE, VRTX |
| C18 | 11 | AHCO, ASTH, CI, CNC, CON, ELV, HCA, MOH, RDNT, THC, UHS |
| C19 | 11 | AMN, AORT, ARLO, AXON, BL, DKNG, GMED, HALO, KOP, TILE, ZD |
| C20 | 11 | ADNT, ALV, APTV, DCH, F, GM, GNTX, LEA, PCAR, VC, VGNT |
| C21 | 10 | DIS, FOX, FOXA, IIPR, LYV, NXST, OMC, SIRI, TKO, WMG |
| C22 | 10 | AKAM, ATEN, CRWD, CVLT, EXTR, FFIV, FTNT, OKTA, PANW, QLYS |
| C23 | 9 | ABR, BFAM, CACC, RDDT, RMD, SKYW, SXT, TBBK, VRRM |
| C24 | 9 | ACT, ESNT, GNW, KFY, MTG, NMIH, RDN, RHI, SIGI |
| C25 | 9 | ATR, COLM, FDXF, GPN, HGV, REGN, SLGN, SMP, VLTO |
| C26 | 9 | ADT, BOOT, CHDN, CROX, DFIN, FCN, GEN, GKOS, UPBD |
| C27 | 9 | APLE, DRH, HST, J, PEB, PK, RHP, SHO, XHR |
| C28 | 9 | ANDE, CVI, DAR, DINO, MPC, PARR, PBF, PSX, VLO |
| C29 | 9 | BTU, CVS, FIS, IOSP, MCY, TPL, TRMB, UFCS, UNM |
| C30 | 9 | CACI, GD, HII, LHX, LMT, NOC, RTX, TXT, VVX |
| C31 | 8 | CYTK, KRYS, PTGX, RCUS, ROIV, SRPT, VIR, XNCR |
| C32 | 8 | BYD, CZR, LVS, MCRI, MGM, PENN, RRR, WYNN |
| C33 | 8 | AAP, ACI, AZO, CRVL, JKHY, LYFT, OI, ORLY |
| C34 | 8 | CBT, HNI, LII, LZB, MLKN, MSA, OTTR, WSO |
| C35 | 8 | CRS, EZPW, FCFS, FR, GGG, HXL, KALU, MSM |
| C36 | 7 | CDP, EGP, PLD, RBA, REXR, STAG, TRNO |
| C37 | 7 | BCO, DBD, GRMN, JBTM, NATL, PPLI, SOLV |
| C38 | 7 | DD, FISV, GPK, NBIX, PTCT, TNC, ULS |
| C39 | 7 | ALB, CDE, GLD, HL, MOS, NEM, RGLD |
| C40 | 6 | CALX, DT, MTCH, SHC, SHOP, ZBRA |
| C41 | 6 | BOX, DBX, DOCU, FIVN, RNG, VRSN |
| C42 | 6 | ABG, AN, GPI, LAD, SAFE, SAH |
| C43 | 6 | LAMR, LQDT, OUT, SNEX, UGI, WSM |
| C44 | 6 | AMTM, ANF, DKS, IP, KSS, NKE |
| C45 | 6 | ALNY, BAX, JBSS, NOW, SCI, SFM |
| C46 | 6 | CWEN, ENPH, FSLR, NXT, RUN, SEDG |
| C47 | 5 | BAH, KBR, LDOS, PSN, SAIC |
| C48 | 5 | CHYM, EL, ELF, ETSY, TOST |
| C49 | 5 | ALLY, AXP, BFH, COF, SYF |
| C50 | 5 | AZTA, REZI, SONO, STAA, TXNM |
| C51 | 5 | FER, HWKN, ITRI, PNR, THRM |
| C52 | 4 | SHEN, T, TMUS, VZ |
| C53 | 4 | CPAY, PLMR, WEX, WU |
| C54 | 4 | BTSG, EXEL, JAZZ, TGTX |
| C55 | 4 | CPRT, FAF, FNF, HRL |
| C56 | 4 | CDW, HPQ, RH, TDC |
| C57 | 4 | BA, CTAS, UNF, XYL |
| C58 | 4 | IFF, INGR, OPLN, WLK |
| C59 | 4 | FLG, LKQ, SMPL, TR |
| C60 | 4 | CAH, GO, MCK, NHC |
| C61 | 4 | FRPT, LW, NWL, TDS |
| C62 | 4 | GNL, PTON, SN, TPR |
| C63 | 4 | AVAV, KRMN, PRSU, VAC |
| C64 | 4 | ABNB, PLUS, SLVM, TMDX |
| C65 | 4 | AMPH, AMRX, BGC, LGND |
| C66 | 4 | CE, CF, DOW, LYB |
| C67 | 3 | PTC, RXO, VYLR |
| C68 | 3 | AMT, CCI, SBAC |
| C69 | 3 | ANIP, SUPN, UTHR |
| C70 | 3 | INSP, KDP, SYY |
| C71 | 3 | CORT, ENVA, SLM |
| C72 | 3 | CHTR, CMCSA, QNST |
| C73 | 3 | CENT, CENTA, MDT |
| C74 | 3 | ACM, BILL, ENR |
| C75 | 3 | ADIG, CTVA, HWC |
| C76 | 3 | FA, GSHD, TRUP |
| C77 | 3 | AAPL, MSFT, SCHW |
| C78 | 3 | CAR, ROL, VVV |
| C79 | 3 | IART, NFLX, SIG |
| C80 | 3 | EYE, MBGL, TTEK |
| C81 | 3 | HRB, MMS, MNST |
| C82 | 3 | HE, KMX, WINA |
| C83 | 3 | AMZN, GOOG, GOOGL |
| C84 | 3 | ALKS, CCOI, WOR |
| C85 | 3 | HCI, HSTM, LZ |
| C86 | 3 | AMR, CNR, HCC |
| C87 | 3 | HONA, OLED, VIRT |
| C100 | 2 | MSI, UVV |
| C101 | 2 | EIX, PCG |
| C102 | 2 | IBM, NABL |
| C103 | 2 | PRGO, VTRS |
| C104 | 2 | AMSF, EIG |
| C105 | 2 | UNFI, WLY |
| C106 | 2 | CALM, JJSF |
| C107 | 2 | DXCM, VSXY |
| C108 | 2 | ADUS, SPNT |
| C109 | 2 | ALHC, CNK |
| C110 | 2 | HUM, UNH |
| C111 | 2 | ACIW, DLB |
| C112 | 2 | DMC, LRN |
| C113 | 2 | PODD, TNDM |
| C114 | 2 | PSMT, XPEL |
| C115 | 2 | ASH, MTN |
| C116 | 2 | CMG, OLLI |
| C117 | 2 | BJ, INTU |
| C118 | 2 | SHAK, WING |
| C119 | 2 | HIMS, LIF |
| C120 | 2 | GEF, NPK |
| C121 | 2 | CXW, GEO |
| C122 | 2 | CLH, NEU |
| C123 | 2 | ORA, PLAB |
| C124 | 2 | MRNA, MSGK |
| C125 | 2 | ADM, BG |
| C88 | 2 | CASY, MUSA |
| C89 | 2 | ACAD, ARWR |
| C90 | 2 | MATW, VSNT |
| C91 | 2 | AMC, SKYD |
| C92 | 2 | PRGS, SCHL |
| C93 | 2 | FICO, MAT |
| C94 | 2 | FMC, MAN |
| C95 | 2 | FIZZ, GME |
| C96 | 2 | PPC, TSN |
| C97 | 2 | ACHC, PGNY |
| C98 | 2 | FUN, PRKS |
| C99 | 2 | COKE, COLL |
| C126 | 1 | UNIT |
| C127 | 1 | PDD |
| C128 | 1 | SLAB |
| C129 | 1 | CART |
| C130 | 1 | SYNA |
| C131 | 1 | PAG |
| C132 | 1 | SPHR |
| C133 | 1 | HAE |
| C134 | 1 | PM |
| C135 | 1 | COCO |
| C136 | 1 | PLNT |
| C137 | 1 | CBOE |
| C138 | 1 | REX |
| C139 | 1 | PRVA |
| C140 | 1 | BHF |
| C141 | 1 | BIIB |
| C142 | 1 | BRC |
| C143 | 1 | CHEF |
| C144 | 1 | LQDA |
| C145 | 1 | LTH |
| C146 | 1 | WRLD |
| C147 | 1 | HAS |
| C148 | 1 | FLO |
| C149 | 1 | TTWO |
| C150 | 1 | HZN |
| C151 | 1 | NAVI |
| C152 | 1 | STC |
| C153 | 1 | GHC |
| C154 | 1 | DVA |
| C155 | 1 | PINS |
| C156 | 1 | QDEL |
| C157 | 1 | WEN |
| C158 | 1 | GT |
| C159 | 1 | IDXX |
| C160 | 1 | MPT |
| C161 | 1 | HTO |
| C162 | 1 | LFST |
| C163 | 1 | LNTH |
| C164 | 1 | WKC |
| C165 | 1 | RSI |
| C166 | 1 | SWKS |
| C167 | 1 | CHWY |
| C168 | 1 | CELH |
| C169 | 1 | NYT |
| C170 | 1 | HUBG |
| C171 | 1 | SABR |
| C172 | 1 | WST |
| C173 | 1 | NSSC |
| C174 | 1 | LUMN |
| C175 | 1 | HRMY |
| C176 | 1 | DAN |
| C177 | 1 | PAYO |
| C178 | 1 | MATX |
| C179 | 1 | OPCH |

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
| ADT | ECPG | 5 | +0.83 | 54 | 60d_ending_2026-12-24 |
| LIVN | VCYT | 1 | -0.80 | 59 | 60d_ending_2026-12-24 |
| PAG | EGBN | 5 | +0.80 | 55 | 60d_ending_2026-12-24 |
| EGBN | ADT | 5 | +0.79 | 55 | 60d_ending_2026-12-24 |
| ADT | IDXX | 2 | +0.79 | 58 | 60d_ending_2026-12-24 |
| OPCH | HAE | 2 | +0.79 | 58 | 60d_ending_2026-12-24 |
| SFM | VCYT | 5 | +0.78 | 55 | 60d_ending_2026-12-24 |
| HAE | PAG | 5 | +0.77 | 55 | 60d_ending_2026-12-24 |
| CROX | VCYT | 5 | -0.77 | 55 | 60d_ending_2026-12-24 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

632270 score(s) have a forward return.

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
| au-elena-fund | main | False | 13 | 4 | -0.55% | +0.42 | +30.77% |
| au-jordan-retail | main | False | 21 | 15 | +0.38% | +0.20 | +71.43% |
| au-leo-quant | main | False | 23 | 17 | -0.24% | +0.18 | +73.91% |
| au-marcus-fund | main | False | 15 | 12 | +0.82% | +0.14 | +80.00% |
| au-mira-retail | main | False | 12 | 8 | +0.18% | +0.28 | +66.67% |
| au-nina-advanced | main | False | 18 | 12 | -0.72% | +0.05 | +66.67% |
| au-owen-advanced | main | False | 16 | 6 | -0.18% | +0.08 | +37.50% |
| au-priya-quant | main | False | 21 | 13 | -0.60% | +0.09 | +61.90% |
| au-sam-regular | main | False | 18 | 12 | +0.30% | +0.17 | +66.67% |
| rahiakil-grokbot | main | False | 27397 | 1.378e+04 | -0.01% | +0.22 | +50.29% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

633951 usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.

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
| sector_unresolved | 985 |
| username_mismatch | 1 |

| kind | target | message | source |
| --- | --- | --- | --- |
| close_mismatch | AMAT 2026-11-25 | Report close 322.0400 and yahoo_chart_v8 close 311.1800 differ by 3.5%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | AMC 2026-12-23 | Report close 3.6900 and yahoo_chart_v8 close 3.7700 differ by 2.1%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | AMD 2026-11-25 | Report close 424.5400 and yahoo_chart_v8 close 406.0300 differ by 4.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | AMD 2026-12-23 | Report close 476.9200 and yahoo_chart_v8 close 487.6200 differ by 2.2%. Returns use the market bar. | yahoo_chart_v8 |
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
| close_mismatch | NVDA 2026-12-23 | Report close 137.8700 and yahoo_chart_v8 close 140.8100 differ by 2.1%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | NVDA 2026-12-23 | Report close 138.1700 and yahoo_chart_v8 close 140.8100 differ by 1.9%. Returns use the market bar. | yahoo_chart_v8 |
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

2592 further issue row(s) are in the graph and in `ingest_log.json`.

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
