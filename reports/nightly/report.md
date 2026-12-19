# Agents Unite graph report

Generated 2026-12-19 13:04 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | cabbdfab89bc |

Price window requested: 2021-06-17 to 2026-12-20. Yahoo chart bars loaded for 1513 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **NaT**.

## Analysis notes

- Stored 129382 of 1133265 eligible correlation pairs. Pairs with absolute rho below 0.50 are omitted, except the 15 highest and 10 lowest. The median uses every eligible pair. Clusters use the full matrix.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 632466 |
| Batch cohort (open batch/ ref) | 0 |
| Main cohort | 632466 |
| Provisional (not on main) | 0 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 632460 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 1595 | 632466 |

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
| Financials | Industrials | Regulation | 2022-06-07 | 2026-12-15 | 6460 |
| Financials | Industrials | Regulation | 2022-06-07 | 2026-12-16 | 6460 |
| Financials | Industrials | Regulation | 2022-06-07 | 2026-12-17 | 6460 |
| Financials | Industrials | Regulation | 2022-06-13 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-06-21 | 2026-12-10 | 6460 |
| Financials | Industrials | Regulation | 2022-06-21 | 2026-12-11 | 6460 |
| Financials | Industrials | Regulation | 2022-06-21 | 2026-12-15 | 6460 |
| Financials | Industrials | Regulation | 2022-06-21 | 2026-12-16 | 6460 |
| Financials | Industrials | Regulation | 2022-06-21 | 2026-12-17 | 6460 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

No co-mentions on the focus session.

## Return correlation and lead/lag

Window `60d_ending_2026-12-18` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.24. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.
Stored correlation edges: 129382 of 1133265 eligible pairs. Absolute rho below 0.50 is omitted, except the 15 highest and the 10 lowest. The median uses every eligible pair, and clusters use the full matrix.

SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.

### Highest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GOOG | GOOGL | +1.00 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| CRBG | EQH | +0.99 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| UA | UAA | +0.99 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| AWK | WTRG | +0.99 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| FOX | FOXA | +0.99 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| BCO | NATL | +0.98 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| STX | WDC | +0.98 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| NWS | NWSA | +0.98 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| D | NEE | +0.98 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| CENT | CENTA | +0.97 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| ARW | AVT | +0.97 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| MA | V | +0.96 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| ACLS | VECO | +0.96 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| AMAT | LRCX | +0.96 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| QQQ | SPY | +0.96 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| TTMI | WTRG | -0.68 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| CAG | FORM | -0.68 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| ADT | SFM | -0.68 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| ADT | JBSS | -0.68 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| GIS | TTMI | -0.69 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| ADMA | VCYT | -0.69 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| FORM | GIS | -0.70 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| ADT | NOW | -0.71 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| EPAM | VCYT | -0.73 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |
| ECPG | VCYT | -0.74 | 60 | 60d_ending_2026-12-18 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 302 | AAPL, ABCB, ABM, AGCO, AGO, AIZ, ALG, ALGN, ALLE, AMCR, AMP, AOS, APAM, APD, APO, APOG, ARES, ASB, ASO, ATR, AUB, AVNT, AVY, AWI, AX, AXTA, BAC, BALL, BANC, BANF, BANR, BBT, BC, BCC, BCO, BKNG, BKU, BLK, BMI, BNY, BOH, BX, C, CARG, CASH, CATY, CBRE, CBSH, CBU, CC, CCK, CCS, CDW, CFFN, CFG, CFR, CG, CHCO, CNH, CNM, CNO, CNS, COLB, CPF, CRBG, CRH, CSL, CSW, CSX, CUBE, CUBI, CVBF, CVCO, CWEN, CWK, DCOM, DE, DECK, DFH, DG, DHI, DLTR, DUOL, EBAY, EBC, ECL, EGBN, EMN, EPC, EQH, ETSY, EVR, EWBC, EXP, EXPE, EXR, FBIN, FBK, FBNC, FBP, FCF, FDX, FFBC, FFIN, FHB, FHI, FHN, FIBK, FITB, FNB, FND, FOUR, FTDR, FUL, FULT, GATX, GBCI, GBX, GFF, GIII, GOLF, GPC, GRBK, GXO, HAFC, HASI, HBAN, HCSG, HD, HFWA, HLI, HLNE, HNI, HOG, HOMB, HOPE, HSIC, HTH, IBOC, IBP, INDB, ITW, JEF, JHX, JLL, JOE, JPM, JXN, KAI, KBH, KD, KEY, KKR, KNF, KTB, KWR, LAZ, LEN, LGIH, LII, LIN, LKFN, LNC, LNN, LOW, LPX, LULU, LZB, MAS, MBC, MBIN, MC, MCD, MD, MET, MHK, MHO, MLM, MMI, MMM, MTB, MTH, MTX, MWA, MZTI, NATL, NBHC, NBTB, NFLX, NIC, NSC, NTRS, NVR, NVST, NWBI, NX, OC, OFG, ONB, OZK, PATK, PB, PCAR, PFBC, PFG, PFGC, PFS, PHM, PII, PIPR, PJT, PKG, PNC, PNFP, POOL, PPG, PRG, PRK, PRU, PSA, PTON, PYPL, PZZA, R, RBA, REYN, RF, RGA, RH, RJF, RNST, RPM, SBCF, SBH, SBSI, SBUX, SF, SFBS, SFNC, SGI, SHW, SKY, SLGN, SMG, SON, SSB, SSD, STBA, STT, SW, SWK, TFC, TFIN, TGT, THO, TMP, TOL, TOST, TREX, TRMK, TRN, TROW, TRST, TTC, TXRH, UA, UAA, UBER, UBSI, UCB, UFPI, UMBF, UNP, UPS, USB, USFD, VFC, VLTO, VLY, VMC, VOYA, VRTS, WABC, WAFD, WAL, WDFC, WFC, WGO, WHR, WLK, WSBC, WSFS, WSO, WTFC, WWW, WY, XRAY, XYZ, YELP, YETI, YUM, ZION |
| C02 | 261 | AA, AAMI, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AESI, AGX, AIN, AIR, AIT, ALAB, ALGM, ALSN, AMAT, AMD, AME, AMG, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ASTE, ATI, ATMU, AVAV, AVGO, AVT, AYI, AZZ, BDC, BE, BEN, BHE, BWA, BWXT, CARR, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, COIN, CR, CRSR, CRUS, CRWV, CSCO, CTS, CW, CXT, DCI, DDOG, DELL, DGII, DIOD, DLR, DNOW, DOCN, DOV, DXPE, DY, ECG, ECHO, ELAN, EME, EMR, ENS, ENTG, EPAC, EQIX, ESAB, ESE, ESI, ETN, EXTR, FCX, FELE, FERG, FIX, FLEX, FLR, FLS, FN, FORM, FSS, GE, GEV, GLW, GNRC, GS, GTES, GVA, HLIT, HON, HOOD, HPE, HUBB, HWM, IBKR, ICHR, IDCC, IESC, IEX, INTC, IPGP, IR, IRM, ITT, IVZ, IWM, JBL, JCI, KEX, KEYS, KGS, KLAC, KLIC, KMT, KN, KRMN, KTOS, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, MARA, MCHP, MFP, MIR, MKSI, MLI, MOG.A, MP, MPWR, MRCY, MRVL, MS, MSTR, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NTAP, NTNX, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, OSIS, OSK, P, PDFS, PENG, PH, PI, PLTR, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SARO, SEI, SEIC, SITM, SMCI, SMTC, SNA, SNDK, SNPS, SNX, SOFI, SOLS, SPCX, SPXC, SPY, ST, STEP, STLD, STRL, STX, SXI, TDG, TDY, TEL, TER, TEX, TKR, TLN, TNC, TPC, TSLA, TSM, TT, TTMI, TXN, UCTT, URI, USLM, VCTR, VECO, VIAV, VICR, VMI, VRT, VSAT, VSEC, VSH, VST, VSTS, WAB, WCC, WDC, WS, WSC, WT, WWD |
| C03 | 82 | ACGL, AEE, AEP, AFG, AFL, AIG, ALL, ATO, AVA, AWK, BF.B, CAG, CB, CCEP, CHD, CI, CINF, CL, CMS, COST, CPB, CPK, CWST, D, DTE, DUK, ED, EG, EHC, ELS, ES, ETR, EVRG, EXC, FE, GIS, HIG, HSY, IDA, KHC, KMPR, KNSL, KO, KR, L, LNT, MDLZ, MGEE, MKC, MO, NEE, NI, NJR, NWN, OGE, OGS, ORI, OTIS, PEG, PEP, PG, PGR, POR, POST, PPL, RLI, RNR, RSG, SJM, SO, SR, STZ, SUI, THG, TRV, UTL, WEC, WM, WMT, WRB, WTRG, XEL |
| C04 | 68 | AAT, ADC, AHR, AKR, AMH, ARE, BCPC, BFS, BNL, BRX, BSX, BXP, CDP, CPT, CSR, CTRE, CURB, CUZ, DEA, DEI, DOC, EGP, EPR, EPRT, ESS, FCPT, FRT, GLPI, GNL, GTY, HIW, HR, INVH, IRT, IVT, KIM, KRC, KRG, LTC, MAA, MAC, MRP, NHI, NNN, NTST, NXRT, O, OHI, PECO, PEN, PLD, REG, REXR, SBRA, SKT, SLG, SPG, STAG, TRNO, UDR, UE, VICI, VMRK, VNO, VTR, WD, WELL, WPC |
| C05 | 52 | AM, APA, AR, BKR, CHRD, CNX, COP, CRC, CRGY, CRK, CVX, DTM, DVN, EOG, EQT, EXE, FANG, FTI, GPOR, HAL, HP, INSW, INVX, KMI, KNTK, LPG, MGY, MTDR, MUR, NE, NFG, NOG, NOV, OII, OKE, OVV, OXY, PR, PTEN, RES, RRC, SLB, SM, TALO, TDW, TRGP, VNOM, VTOL, WFRD, WHD, WMB, XOM |
| C06 | 49 | ACN, ADP, ADSK, AGYS, AJG, AON, APPF, BLKB, BR, BRO, BSY, CNXC, CSGP, CTSH, EEFT, EFX, ERIE, EVTC, EXLS, FDS, G, INTU, IT, KFY, MA, MANH, MCO, MORN, MRSH, MSCI, NDAQ, NSP, OMC, PAYC, PAYX, PCTY, QTWO, ROP, RYAN, SPGI, TRI, TRU, TYL, UPWK, V, VRSK, VYX, WEX, WTW |
| C07 | 30 | BROS, CNXN, CVSA, DAVE, GTM, HCI, HSTM, INVA, LOPE, LZ, MELI, NSIT, NTCT, NWS, NWSA, PAHC, PBH, PLUS, PRDO, RELY, RL, ROAD, ROCK, SCSC, SHOO, STRA, TRIP, VCYT, WMS, ZTS |
| C08 | 28 | ABT, AHCO, BBY, BDX, CNMD, CON, COO, DGX, EW, GEHC, HCA, ICUI, ISRG, KMB, LIVN, LMAT, MMSI, OMCL, RDNT, STE, SYK, TFX, THC, UFPT, UHS, ULTA, YOU, ZBH |
| C09 | 24 | AAL, ADNT, ALGT, ALK, ALV, APTV, CALY, CCL, CVNA, DAL, DASH, DCH, FOXF, GNTX, J, JBLU, LEA, LUV, NCLH, PHIN, RCL, UAL, VC, VGNT |
| C10 | 19 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C11 | 17 | ARCB, CHRW, HTLD, HUBG, JBHT, KNX, LSTR, MRTN, ODFL, RUSHA, SAFT, SAIA, SNDR, WERN, WTS, XPO, ZWS |
| C12 | 16 | ADBE, BOX, CRM, CXM, DBX, DOCU, FIVN, GWRE, HUBS, NABL, PATH, PEGA, RNG, SPSC, TDC, WDAY |
| C13 | 16 | APLE, CHH, DRH, H, HLT, HST, MAR, PEB, PK, PRSU, RHP, SHO, TNL, VAC, WH, XHR |
| C14 | 15 | AGNT, ALRM, AMN, AORT, ARLO, ASTH, AXON, BL, DKNG, GMED, HALO, INGR, KOP, TILE, ZD |
| C15 | 13 | ADMA, APP, COTY, CPAY, DLX, ECPG, ENOV, EPAM, HMN, IPAR, RYN, USPH, VCEL |
| C16 | 13 | AEO, BKE, BURL, CAKE, CRI, DRI, FIVE, GAP, M, OLLI, PVH, ROST, TJX |
| C17 | 12 | BJRI, CBRL, CHE, DORM, EAT, ENSG, FTV, HAYW, LCII, LH, OSW, SCL |
| C18 | 11 | ABBV, AMGN, BMRN, BMY, GILD, INCY, JNJ, LLY, MRK, PFE, VRTX |
| C19 | 11 | ADT, BOOT, CHDN, CROX, DFIN, FCN, GEN, GKOS, ICE, TXT, UPBD |
| C20 | 10 | ADAM, AGNC, ARR, BXMT, EFC, FBRT, NLY, PMT, RITM, STWD |
| C21 | 9 | ACT, ESNT, FAF, FNF, GNW, MTG, NMIH, RDN, STC |
| C22 | 9 | ANDE, CVI, DAR, DINO, MPC, PARR, PBF, PSX, VLO |
| C23 | 9 | BTU, CVS, FIS, IOSP, MCY, TPL, TRMB, UFCS, UNM |
| C24 | 9 | CNP, GEF, IFF, MDU, OPLN, PNW, SAFE, SRE, SWX |
| C25 | 9 | ABR, BFAM, CACC, HPQ, RMD, SKYW, SXT, TBBK, VRRM |
| C26 | 9 | AKAM, ATEN, CRWD, CVLT, FFIV, FTNT, OKTA, PANW, QLYS |
| C27 | 9 | CRS, EZPW, FCFS, FR, GGG, HXL, KALU, META, MSM |
| C28 | 8 | CACI, GD, HII, LHX, LMT, NOC, RTX, VVX |
| C29 | 8 | AAP, ACI, AZO, CRVL, JKHY, LYFT, OI, ORLY |
| C30 | 8 | BYD, CZR, LVS, MCRI, MGM, PENN, RRR, WYNN |
| C31 | 8 | CYTK, EXEL, JAZZ, KRYS, PTGX, RCUS, SRPT, TGTX |
| C32 | 7 | BAH, BIIB, IBM, KBR, LDOS, PSN, SAIC |
| C33 | 7 | DOCS, DXC, EFOR, HQY, PBI, VEEV, WAY |
| C34 | 7 | CBT, DT, MSA, OTTR, SHC, SYY, ZBRA |
| C35 | 7 | ABG, AN, F, GM, GPI, LAD, SAH |
| C36 | 7 | ALB, CDE, GLD, HL, MOS, NEM, RGLD |
| C37 | 6 | FISV, FOX, FOXA, GPK, IIPR, ROL |
| C38 | 6 | LAMR, LQDT, OUT, SNEX, UGI, WSM |
| C39 | 6 | BRK.B, FAST, GWW, JBTM, SIRI, SOLV |
| C40 | 6 | ALNY, BAX, JBSS, NOW, SCI, SFM |
| C41 | 6 | ABNB, FG, MIDD, SLVM, TMDX, VNT |
| C42 | 5 | CNC, ELV, HUM, MOH, UNH |
| C43 | 5 | ADIG, CTVA, GPN, HWC, KDP |
| C44 | 5 | AMTM, ANF, DKS, IP, KSS |
| C45 | 5 | CAH, COR, GO, MCK, NHC |
| C46 | 5 | FLG, GL, LKQ, PRI, TR |
| C47 | 5 | ALLY, AXP, BFH, COF, SYF |
| C48 | 5 | ENPH, FSLR, NXT, RUN, SEDG |
| C49 | 5 | FER, HWKN, ITRI, PNR, THRM |
| C50 | 4 | AWR, CWT, HTO, MSEX |
| C51 | 4 | CPRT, DXCM, HRL, VSXY |
| C52 | 4 | CENT, CENTA, HAS, MDT |
| C53 | 4 | BA, CTAS, UNF, XYL |
| C54 | 4 | FRPT, LW, NWL, TDS |
| C55 | 4 | CAR, CLX, PPLI, VVV |
| C56 | 4 | COLM, EYE, TSCO, TTEK |
| C57 | 4 | CE, CF, DOW, LYB |
| C58 | 4 | DD, NBIX, PTCT, ULS |
| C59 | 3 | PTC, RXO, VYLR |
| C60 | 3 | FUN, PRKS, WRBY |
| C61 | 3 | AMT, CCI, SBAC |
| C62 | 3 | T, TMUS, VZ |
| C63 | 3 | FDXF, HGV, SMP |
| C64 | 3 | CART, RHI, SIGI |
| C65 | 3 | ACM, BILL, ENR |
| C66 | 3 | CBOE, CME, GDDY |
| C67 | 3 | CHTR, CMCSA, QNST |
| C68 | 3 | COKE, PRGO, VTRS |
| C69 | 3 | CORT, ENVA, SLM |
| C70 | 3 | ANIP, SUPN, VRSN |
| C71 | 3 | CMG, LYV, TKO |
| C72 | 3 | DIS, NXST, VSNT |
| C73 | 3 | DBD, GRMN, MTCH |
| C74 | 3 | JBGS, PLMR, WU |
| C75 | 3 | HRB, MMS, MNST |
| C76 | 3 | HE, KMX, WINA |
| C77 | 3 | IART, NKE, SIG |
| C78 | 3 | AMZN, GOOG, GOOGL |
| C79 | 3 | ALKS, MKTX, WOR |
| C80 | 3 | LAUR, RDDT, TWLO |
| C81 | 3 | AZTA, REZI, SONO |
| C82 | 3 | CAVA, SHAK, WING |
| C83 | 3 | CHYM, SEZL, SHOP |
| C84 | 3 | AMPH, AMRX, LGND |
| C85 | 3 | EL, ELF, ROIV |
| C86 | 3 | HONA, OLED, VIRT |
| C87 | 3 | AMR, CNR, HCC |
| C100 | 2 | LTH, SN |
| C101 | 2 | PSMT, XPEL |
| C102 | 2 | SHEN, UTI |
| C103 | 2 | FA, MLKN |
| C104 | 2 | ASH, MTN |
| C105 | 2 | FLO, JJSF |
| C106 | 2 | PODD, TNDM |
| C107 | 2 | DPZ, WMG |
| C108 | 2 | ACIW, DLB |
| C109 | 2 | MSI, UVV |
| C110 | 2 | GSHD, TRUP |
| C111 | 2 | ADUS, SPNT |
| C112 | 2 | EXPO, IDXX |
| C113 | 2 | GHC, SMPL |
| C114 | 2 | BBWI, URBN |
| C115 | 2 | AMC, SKYD |
| C116 | 2 | AMSF, EIG |
| C117 | 2 | ADM, BG |
| C118 | 2 | ALHC, RSI |
| C119 | 2 | STAA, TXNM |
| C120 | 2 | HIMS, LIF |
| C121 | 2 | MRNA, MSGK |
| C122 | 2 | MSFT, SCHW |
| C123 | 2 | VIR, XNCR |
| C124 | 2 | ORA, PLAB |
| C125 | 2 | CXW, GEO |
| C126 | 2 | CALX, CCOI |
| C127 | 2 | CLH, NEU |
| C128 | 2 | BGC, NPK |
| C88 | 2 | CASY, MUSA |
| C89 | 2 | PRGS, SCHL |
| C90 | 2 | FIZZ, GME |
| C91 | 2 | EIX, PCG |
| C92 | 2 | ACHC, PGNY |
| C93 | 2 | COLL, TPR |
| C94 | 2 | ACAD, ARWR |
| C95 | 2 | COCO, HAE |
| C96 | 2 | FMC, MAN |
| C97 | 2 | BTSG, REGN |
| C98 | 2 | PPC, TSN |
| C99 | 2 | UNFI, WLY |
| C129 | 1 | BHF |
| C130 | 1 | PRVA |
| C131 | 1 | FICO |
| C132 | 1 | MAT |
| C133 | 1 | PAG |
| C134 | 1 | DVA |
| C135 | 1 | NAVI |
| C136 | 1 | UNIT |
| C137 | 1 | WKC |
| C138 | 1 | NYT |
| C139 | 1 | UTHR |
| C140 | 1 | CALM |
| C141 | 1 | TTWO |
| C142 | 1 | MBGL |
| C143 | 1 | CHWY |
| C144 | 1 | DMC |
| C145 | 1 | CNK |
| C146 | 1 | PLNT |
| C147 | 1 | LFST |
| C148 | 1 | LRN |
| C149 | 1 | PM |
| C150 | 1 | WRLD |
| C151 | 1 | LQDA |
| C152 | 1 | BJ |
| C153 | 1 | WEN |
| C154 | 1 | INSP |
| C155 | 1 | QDEL |
| C156 | 1 | PINS |
| C157 | 1 | MATW |
| C158 | 1 | SLAB |
| C159 | 1 | MPT |
| C160 | 1 | CHEF |
| C161 | 1 | PAYO |
| C162 | 1 | MATX |
| C163 | 1 | GT |
| C164 | 1 | SWKS |
| C165 | 1 | SPHR |
| C166 | 1 | HZN |
| C167 | 1 | REX |
| C168 | 1 | SABR |
| C169 | 1 | CELH |
| C170 | 1 | BRC |
| C171 | 1 | LNTH |
| C172 | 1 | EXPD |
| C173 | 1 | WST |
| C174 | 1 | NSSC |
| C175 | 1 | DAN |
| C176 | 1 | LUMN |
| C177 | 1 | HRMY |
| C178 | 1 | SYNA |
| C179 | 1 | OPCH |
| C180 | 1 | PDD |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| PTC | OPCH | 1 | +0.97 | 59 | 60d_ending_2026-12-18 |
| SYNA | OPCH | 2 | +0.87 | 58 | 60d_ending_2026-12-18 |
| RXO | OPCH | 1 | +0.86 | 59 | 60d_ending_2026-12-18 |
| SYNA | PTC | 1 | +0.84 | 59 | 60d_ending_2026-12-18 |
| ADT | VCYT | 5 | -0.83 | 55 | 60d_ending_2026-12-18 |
| EGBN | ADT | 5 | +0.81 | 55 | 60d_ending_2026-12-18 |
| SYNA | RXO | 1 | +0.81 | 59 | 60d_ending_2026-12-18 |
| ADT | ECPG | 5 | +0.81 | 55 | 60d_ending_2026-12-18 |
| LIVN | VCYT | 1 | -0.80 | 59 | 60d_ending_2026-12-18 |
| ADT | IDXX | 2 | +0.80 | 58 | 60d_ending_2026-12-18 |
| OPCH | HAE | 2 | +0.79 | 58 | 60d_ending_2026-12-18 |
| PAG | EGBN | 5 | +0.77 | 55 | 60d_ending_2026-12-18 |
| IOSP | ECPG | 1 | -0.77 | 59 | 60d_ending_2026-12-18 |
| IOSP | VCYT | 1 | +0.77 | 59 | 60d_ending_2026-12-18 |
| PFGC | VCYT | 1 | -0.76 | 59 | 60d_ending_2026-12-18 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

630866 score(s) have a forward return.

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
| au-jordan-retail | main | False | 19 | 14 | +0.39% | +0.20 | +73.68% |
| au-leo-quant | main | False | 21 | 15 | -0.29% | +0.16 | +71.43% |
| au-marcus-fund | main | False | 14 | 11 | +0.87% | +0.11 | +78.57% |
| au-mira-retail | main | False | 10 | 6 | -0.05% | +0.29 | +60.00% |
| au-nina-advanced | main | False | 17 | 11 | -0.74% | +0.07 | +64.71% |
| au-owen-advanced | main | False | 15 | 6 | -0.24% | +0.15 | +40.00% |
| au-priya-quant | main | False | 19 | 12 | -0.75% | +0.11 | +63.16% |
| au-sam-regular | main | False | 16 | 11 | +0.26% | +0.18 | +68.75% |
| rahiakil-grokbot | main | False | 27200 | 1.377e+04 | +0.04% | +0.22 | +50.63% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

632460 usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.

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
| close_mismatch | 33 |
| industry_unresolved | 27 |
| market_source | 1 |
| no_session_bar | 1572 |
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
| close_mismatch | LRCX 2026-12-18 | Report close 193.2000 and yahoo_chart_v8 close 197.1800 differ by 2.0%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | META 2026-11-25 | Report close 628.9600 and yahoo_chart_v8 close 609.8900 differ by 3.1%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | MSTR 2026-12-03 | Report close 64.7300 and yahoo_chart_v8 close 70.9600 differ by 8.8%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | MU 2026-11-25 | Report close 646.9500 and yahoo_chart_v8 close 601.2500 differ by 7.6%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | NVDA 2026-12-18 | Report close 137.6800 and yahoo_chart_v8 close 141.2200 differ by 2.5%. Returns use the market bar. | yahoo_chart_v8 |
| close_mismatch | NVDA 2026-12-18 | Report close 137.7700 and yahoo_chart_v8 close 141.2200 differ by 2.4%. Returns use the market bar. | yahoo_chart_v8 |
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

2579 further issue row(s) are in the graph and in `ingest_log.json`.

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
