# Agents Unite graph report

Generated 2026-12-12 00:13 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | 25b7b65bbddf |

Price window requested: 2021-06-17 to 2026-12-13. Yahoo chart bars loaded for 1513 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **NaT**.

## Analysis notes

- Stored 120525 of 1136278 eligible correlation pairs. Pairs with absolute rho below 0.50 are omitted, except the 15 highest and 10 lowest. The median uses every eligible pair. Clusters use the full matrix.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 629438 |
| Batch cohort (open batch/ ref) | 0 |
| Main cohort | 629438 |
| Provisional (not on main) | 0 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 629432 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 1595 | 629438 |

## Batch sentiment

No usable batch sentiment rows for the focus session.

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

No theme hits on the focus session.

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Financials | Industrials | Regulation | 2022-01-18 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-01-18 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-03-22 | 2026-12-08 | 6460 |
| Financials | Industrials | Regulation | 2022-03-22 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-03-22 | 2026-12-10 | 6460 |
| Financials | Industrials | Regulation | 2022-04-07 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-04-07 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-04-07 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-04-07 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-04-07 | 2026-12-07 | 6460 |
| Financials | Industrials | Regulation | 2022-06-22 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-06-22 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2022-06-23 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2022-07-15 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2022-07-15 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2022-07-15 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2022-07-15 | 2026-12-07 | 6460 |
| Financials | Industrials | Regulation | 2022-07-15 | 2026-12-08 | 6460 |
| Financials | Industrials | Regulation | 2022-07-15 | 2026-12-09 | 6460 |
| Financials | Industrials | Regulation | 2022-07-15 | 2026-12-10 | 6460 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

No co-mentions on the focus session.

## Return correlation and lead/lag

Window `60d_ending_2026-12-11` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.23. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.
Stored correlation edges: 120525 of 1136278 eligible pairs. Absolute rho below 0.50 is omitted, except the 15 highest and the 10 lowest. The median uses every eligible pair, and clusters use the full matrix.

SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.

### Highest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GOOG | GOOGL | +1.00 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| CRBG | EQH | +0.99 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| AWK | WTRG | +0.99 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| UA | UAA | +0.99 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| FOX | FOXA | +0.99 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| NWS | NWSA | +0.98 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| BCO | NATL | +0.98 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| CENT | CENTA | +0.98 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| D | NEE | +0.98 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| STX | WDC | +0.98 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| DAL | UAL | +0.96 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| ARW | AVT | +0.96 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| AMAT | LRCX | +0.96 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| ACLS | VECO | +0.96 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| MA | V | +0.96 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| AWK | TTMI | -0.69 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| ECPG | VCYT | -0.70 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| GIS | VIAV | -0.70 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| COHU | GIS | -0.70 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| TTMI | WTRG | -0.70 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| GIS | KEYS | -0.71 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| ADT | NOW | -0.72 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| FORM | GIS | -0.72 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| EPAM | VCYT | -0.73 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |
| GIS | TTMI | -0.74 | 60 | 60d_ending_2026-12-11 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 336 | AAT, ABCB, ADC, AGNC, AHR, AIZ, AKR, ALGN, ALLE, ALLY, AMCR, AMH, AMP, AOS, APAM, APO, ARE, ARES, ARR, ASB, ASO, ATR, AUB, AVNT, AVY, AWI, AX, AXP, BAC, BALL, BANC, BANF, BANR, BBT, BC, BCC, BCO, BCPC, BEN, BFS, BKU, BLK, BMI, BNY, BOH, BOOT, BRX, BSX, BX, BXMT, BXP, C, CASH, CATY, CBRE, CBU, CCK, CCS, CDP, CFFN, CFG, CFR, CG, CHCO, CNM, CNO, COLB, COLM, CPF, CPT, CRBG, CRH, CRI, CSL, CSR, CTRE, CUBE, CURB, CUZ, CVBF, CVCO, CWK, DCOM, DEA, DECK, DEI, DFH, DHI, DOC, EBC, ECL, EFC, EGBN, EGP, ELS, EPR, EPRT, EQH, ESS, EVR, EWBC, EXP, EXPO, EXR, FAST, FBIN, FBK, FBNC, FBP, FBRT, FCF, FCPT, FFBC, FFIN, FHB, FHI, FHN, FIBK, FITB, FNB, FND, FRT, FULT, GATX, GBCI, GBX, GIII, GL, GLPI, GRBK, GS, GTY, GWW, HAFC, HBAN, HCSG, HD, HFWA, HIW, HLI, HLNE, HNI, HOG, HOMB, HOPE, HR, HSIC, HTH, IBOC, IBP, INDB, INVH, IRT, ITW, IVT, IVZ, JBTM, JHX, JLL, JPM, JXN, KAI, KBH, KDP, KEY, KIM, KKR, KNF, KRC, KRG, KTB, LAZ, LEN, LGIH, LII, LKFN, LNC, LOW, LPX, LTC, LULU, LZB, MAA, MAC, MAS, MBC, MBIN, MC, MET, MHK, MHO, MIDD, MKC, MLKN, MLM, MMM, MRP, MS, MTB, MTH, MWA, NATL, NBHC, NBTB, NHI, NIC, NKE, NLY, NNN, NTRS, NTST, NVR, NVST, NWBI, NX, O, OC, OFG, OHI, ONB, OTIS, OZK, PATK, PB, PECO, PEN, PFBC, PFG, PFS, PHIN, PHM, PII, PIPR, PJT, PKG, PLD, PMT, PNC, PNFP, POOL, POST, PPG, PRG, PRI, PRK, PRU, PSA, PVH, PZZA, R, RBA, REG, REXR, REYN, RF, RGA, RITM, RJF, RNST, RPM, SBCF, SBH, SBRA, SBSI, SBUX, SF, SFBS, SFNC, SGI, SHW, SKT, SKY, SLG, SLGN, SMG, SON, SPG, SSB, SSD, STAG, STBA, STT, STWD, SUI, SW, SWK, TFC, TFIN, THO, TMP, TOL, TREX, TRMK, TRN, TRNO, TROW, TRST, TSCO, UA, UAA, UBSI, UCB, UDR, UE, UFPI, UMBF, UPBD, USB, VCTR, VFC, VICI, VLY, VMC, VMRK, VNO, VOYA, VTR, WABC, WAFD, WAL, WD, WDFC, WELL, WFC, WGO, WHR, WPC, WSBC, WSFS, WSO, WTFC, WWW, WY, XRAY, YETI, ZION |
| C02 | 226 | AA, AAMI, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AGX, AIN, AIT, ALAB, ALGM, AMAT, AMD, AME, AMG, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ASTE, ATI, AVGO, AVT, AZZ, BDC, BE, BHE, BWA, BWXT, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, COIN, CR, CRS, CRWV, CTS, CW, DCI, DDOG, DELL, DGII, DIOD, DLR, DNOW, DOCN, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EPAC, EQIX, ESE, ESI, ETN, FCX, FELE, FIX, FLEX, FLR, FLS, FN, FORM, GEV, GLW, GNRC, GTES, GVA, HLIT, HOOD, HPE, HRMY, HUBB, HWM, IBKR, ICHR, IESC, IEX, INTC, IPGP, IR, IRDM, IRM, ITT, JBL, JCI, KEYS, KGS, KLAC, KLIC, KMT, KN, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, MARA, MCHP, MIR, MKSI, MLI, MOG.A, MP, MPWR, MRCY, MRVL, MSTR, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NSSC, NTAP, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, P, PDFS, PENG, PH, PI, PLTR, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SEI, SITM, SMCI, SMTC, SNDK, SNPS, SNX, SOFI, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STX, SXI, TDY, TEL, TER, TEX, TKR, TLN, TPC, TSLA, TSM, TT, TTMI, TWLO, TXN, UCTT, URI, UTI, VECO, VIAV, VICR, VMI, VRT, VSAT, VSH, VST, VSTS, WAB, WCC, WDC, WS, WSC, WT, WWD |
| C03 | 73 | AAL, ADNT, AIR, ALGT, ALK, ALSN, ALV, APTV, ATMU, AXTA, AYI, CALY, CARR, CBT, CCL, CNS, CRUS, CSW, CWEN, CXT, DAL, DCH, DOV, EMN, ESAB, FERG, FOXF, FSS, FTV, FUL, GE, GFF, GNTX, HASI, HON, IDCC, IWM, JBLU, JEF, JOE, KMX, KWR, LEA, LUV, MDU, MFP, MSA, MTX, NCLH, NPK, OLED, OSIS, OSK, OTTR, RCL, RL, ROAD, ROCK, SARO, SCL, SHOO, SNA, TDG, TKO, TTC, UAL, USLM, VC, VGNT, VRTS, VSEC, WMS, WOR |
| C04 | 69 | ACGL, ACN, ADP, AFG, AFL, AIG, AJG, ALL, AON, AWK, BF.B, BR, BRO, CAG, CB, CCEP, CHD, CINF, CL, CNXC, COST, CPB, CPRT, CSGP, CTSH, CWST, EFX, EG, ERIE, EXLS, FIZZ, G, GIS, HIG, HRB, HSY, KFY, KHC, KMPR, KNSL, KO, L, MDLZ, MMS, MNST, MRSH, ORI, PAYX, PCTY, PEP, PG, PGR, RLI, RNR, ROP, RSG, RYAN, SJM, STZ, THG, TRU, TRV, TYL, VRSK, WM, WMT, WRB, WTRG, WTW |
| C05 | 55 | AM, APA, AR, BKR, CF, CHRD, CNX, COP, CRC, CRGY, CRK, CVX, DOW, DTM, DVN, EOG, EQT, EXE, FANG, FTI, GPOR, HAL, HP, INSW, INVX, KMI, KNTK, LPG, LYB, MGY, MTDR, MUR, NE, NFG, NOG, NOV, OII, OKE, OVV, OXY, PR, PTEN, RES, RRC, SLB, SM, TALO, TDW, TRGP, VNOM, VTOL, WFRD, WHD, WMB, XOM |
| C06 | 43 | AEE, AEP, AGO, ATO, AVA, AWR, CMS, CNP, CPK, CWT, D, DTE, DUK, ED, ES, ETR, EVRG, EXC, FE, FTDR, HTO, IDA, JBGS, LNT, MGEE, MSEX, NEE, NI, NJR, NWN, OGE, OGS, PEG, PNW, POR, PPL, SO, SR, SRE, SWX, UTL, WEC, XEL |
| C07 | 38 | ABT, AHCO, BDX, BRK.B, CDW, CNMD, CON, COO, DUOL, EW, GEHC, GHC, HCA, ISRG, JKHY, KD, KMB, LIVN, LMAT, LYFT, MCD, MD, MDT, MMSI, OMCL, PFGC, PODD, SIRI, STE, SYK, TFX, THC, UFPT, UHS, USFD, YOU, YUM, ZBH |
| C08 | 27 | ADBE, AGYS, BLKB, BOX, CRM, CXM, DBX, DOCS, DOCU, DXC, EFOR, GWRE, HQY, HSTM, HUBS, IT, LZ, MANH, PATH, PAYC, PBI, PEGA, SPSC, TRI, VEEV, WAY, WDAY |
| C09 | 21 | ADSK, APPF, BSY, CME, EEFT, EVTC, FDS, GDDY, ICE, INTU, MA, MCO, MORN, MSCI, NDAQ, OMC, QTWO, SPGI, UPWK, V, VYX |
| C10 | 21 | ARCB, CHRW, DAN, FDX, GXO, HTLD, HUBG, JBHT, KNX, LSTR, MRTN, ODFL, PCAR, RUSHA, SAIA, SNDR, UPS, WERN, WTS, XPO, ZWS |
| C11 | 20 | BROS, CNXN, CVSA, GTM, INVA, LOPE, NSIT, NTCT, NWS, NWSA, PAHC, PBH, PLUS, PRDO, RELY, SCSC, STRA, TRIP, VCYT, ZTS |
| C12 | 19 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C13 | 18 | BKNG, CARG, CVNA, DASH, DAVE, DIS, EXPE, FOUR, IIPR, MELI, MMI, NFLX, PYPL, TOST, UBER, WMG, XYZ, YELP |
| C14 | 14 | APP, COTY, CPAY, DLX, ENOV, EPAM, HMN, IPAR, PGNY, PLMR, RYN, USPH, VCEL, WU |
| C15 | 14 | APLE, CHH, DRH, H, HLT, HST, MAR, PEB, PK, RHP, SHO, TNL, WH, XHR |
| C16 | 13 | AGNT, AMN, AORT, AXON, BL, DKNG, GMED, HALO, INGR, KOP, TILE, WLK, ZD |
| C17 | 12 | BBY, DG, DLTR, DRI, FIVE, GO, MZTI, OLLI, SIG, TGT, TXRH, ULTA |
| C18 | 11 | ABBV, AMGN, BMY, CI, GILD, INCY, JNJ, LLY, MRK, PFE, VRTX |
| C19 | 11 | AKAM, ATEN, CRWD, CSCO, CVLT, EXTR, FFIV, FTNT, OKTA, PANW, QLYS |
| C20 | 10 | DD, FISV, FOX, FOXA, GPK, JAZZ, NBIX, PTCT, TNC, ULS |
| C21 | 10 | ABR, ADAM, BFAM, CACC, RDDT, RMD, SKYW, SXT, TBBK, VRRM |
| C22 | 9 | ALKS, ARWR, BMRN, CYTK, KRYS, PTGX, RCUS, SRPT, TGTX |
| C23 | 9 | CHE, DORM, EAT, ENSG, HAYW, LCII, OSW, SMPL, WEN |
| C24 | 9 | ACT, ESNT, FAF, FNF, GNW, MTG, NMIH, RDN, STC |
| C25 | 9 | AEO, BBWI, BKE, BURL, GAP, M, ROST, TJX, URBN |
| C26 | 8 | ABNB, CHYM, ELAN, FG, SLVM, STEP, TMDX, VNT |
| C27 | 8 | ADT, CHDN, CROX, CZR, DFIN, FCN, GKOS, TXT |
| C28 | 8 | AGCO, ALG, CC, CE, CNH, DE, LNN, SWKS |
| C29 | 8 | EZPW, FCFS, FR, GGG, HXL, KALU, MSM, SEIC |
| C30 | 8 | CACI, GD, HII, LHX, LMT, NOC, RTX, VVX |
| C31 | 8 | ANDE, CVS, FIS, IOSP, MCY, TRMB, UFCS, UNM |
| C32 | 8 | CVI, DAR, DINO, MPC, PARR, PBF, PSX, VLO |
| C33 | 7 | ALNY, BAX, JBSS, NOW, NSP, SCI, SFM |
| C34 | 7 | CALX, DT, MTCH, SHC, SHOP, SYY, ZBRA |
| C35 | 7 | ALB, CDE, GLD, HL, MOS, NEM, RGLD |
| C36 | 7 | ABG, AN, F, GM, GPI, LAD, SAH |
| C37 | 7 | ABM, APD, CSX, GPC, LIN, NSC, UNP |
| C38 | 7 | BNL, BYD, GOLF, MCRI, PENN, RRR, SAFE |
| C39 | 6 | FDXF, GPN, HGV, REGN, SMP, VLTO |
| C40 | 6 | LAMR, LQDT, OUT, SNEX, UGI, WSM |
| C41 | 5 | CNC, ELV, HUM, MOH, UNH |
| C42 | 5 | FIVN, IBM, NABL, RNG, TDC |
| C43 | 5 | AMTM, ANF, DKS, KSS, OI |
| C44 | 5 | ENPH, FSLR, NXT, RUN, SEDG |
| C45 | 5 | FER, HWKN, ITRI, PNR, THRM |
| C46 | 5 | AZTA, HIMS, LIF, REZI, SONO |
| C47 | 5 | AVAV, KRMN, KTOS, PRSU, VAC |
| C48 | 5 | BAH, KBR, LDOS, PSN, SAIC |
| C49 | 4 | CART, CUBI, RHI, SIGI |
| C50 | 4 | IDXX, LVS, SOLV, WYNN |
| C51 | 4 | EHC, MO, PM, UVV |
| C52 | 4 | AAP, AZO, DPZ, ORLY |
| C53 | 4 | CAH, COR, MCK, NHC |
| C54 | 4 | ALRM, ARLO, CRSR, LYV |
| C55 | 4 | FRPT, LW, NWL, TDS |
| C56 | 4 | AMR, BTU, CNR, HCC |
| C57 | 4 | AESI, EXPD, KEX, TPL |
| C58 | 3 | ADMA, COLL, ECPG |
| C59 | 3 | ACM, BILL, ENR |
| C60 | 3 | AMT, CCI, SBAC |
| C61 | 3 | ASTH, DVA, RDNT |
| C62 | 3 | DXCM, HRL, VSXY |
| C63 | 3 | T, TMUS, VZ |
| C64 | 3 | CHTR, CMCSA, WLY |
| C65 | 3 | BFH, COF, SYF |
| C66 | 3 | GSHD, QNST, TRUP |
| C67 | 3 | ROIV, VIR, XNCR |
| C68 | 3 | ADIG, CTVA, HWC |
| C69 | 3 | CENT, CENTA, HAS |
| C70 | 3 | AAPL, MSFT, TNDM |
| C71 | 3 | CELH, EL, ELF |
| C72 | 3 | PRGO, VTRS, WINA |
| C73 | 3 | EYE, MBGL, TTEK |
| C74 | 3 | ACI, BJ, KR |
| C75 | 3 | APOG, NXRT, OPCH |
| C76 | 3 | GEN, MGM, ROL |
| C77 | 3 | DMC, ICUI, LRN |
| C78 | 3 | CMG, GNL, TPR |
| C79 | 3 | CAVA, SHAK, WING |
| C80 | 3 | FLG, LKQ, TR |
| C81 | 3 | DBD, GRMN, PSMT |
| C82 | 3 | BJRI, CAKE, CBRL |
| C83 | 3 | PTC, RXO, VYLR |
| C84 | 3 | AMZN, GOOG, GOOGL |
| C85 | 3 | AMPH, AMRX, LGND |
| C100 | 2 | ANIP, VRSN |
| C101 | 2 | HE, LUMN |
| C102 | 2 | HCI, MAT |
| C103 | 2 | CCOI, SHEN |
| C104 | 2 | CAR, HPQ |
| C105 | 2 | CTAS, UNF |
| C106 | 2 | BA, XYL |
| C107 | 2 | DGX, LH |
| C108 | 2 | ADUS, SPNT |
| C109 | 2 | FLO, JJSF |
| C110 | 2 | CBSH, PRGS |
| C111 | 2 | ACIW, DLB |
| C112 | 2 | FA, WEX |
| C113 | 2 | ASH, MTN |
| C114 | 2 | NXST, VSNT |
| C115 | 2 | CRVL, EPC |
| C116 | 2 | AMC, SUPN |
| C117 | 2 | PTON, SN |
| C118 | 2 | EBAY, ETSY |
| C119 | 2 | CLX, PPLI |
| C120 | 2 | GEF, IP |
| C121 | 2 | ADM, BG |
| C122 | 2 | ALHC, RSI |
| C123 | 2 | STAA, TXNM |
| C124 | 2 | ORA, PLAB |
| C125 | 2 | CORT, SLM |
| C126 | 2 | MRNA, MSGK |
| C127 | 2 | CLH, NEU |
| C128 | 2 | HONA, VIRT |
| C129 | 2 | J, NTNX |
| C130 | 2 | IFF, OPLN |
| C131 | 2 | CXW, GEO |
| C86 | 2 | CASY, MUSA |
| C87 | 2 | AMSF, EIG |
| C88 | 2 | FUN, PRKS |
| C89 | 2 | ACHC, PRVA |
| C90 | 2 | PDD, VVV |
| C91 | 2 | FMC, MAN |
| C92 | 2 | BTSG, EXEL |
| C93 | 2 | EIX, PCG |
| C94 | 2 | BHF, RH |
| C95 | 2 | CHEF, UNFI |
| C96 | 2 | COCO, HAE |
| C97 | 2 | PPC, TSN |
| C98 | 2 | ENVA, WRLD |
| C99 | 2 | INSP, SEZL |
| C132 | 1 | LTH |
| C133 | 1 | MKTX |
| C134 | 1 | WRBY |
| C135 | 1 | MSI |
| C136 | 1 | FICO |
| C137 | 1 | PAG |
| C138 | 1 | NAVI |
| C139 | 1 | UNIT |
| C140 | 1 | GT |
| C141 | 1 | CBOE |
| C142 | 1 | CNK |
| C143 | 1 | HZN |
| C144 | 1 | CHWY |
| C145 | 1 | NYT |
| C146 | 1 | SPHR |
| C147 | 1 | GME |
| C148 | 1 | SCHL |
| C149 | 1 | CALM |
| C150 | 1 | WKC |
| C151 | 1 | SCHW |
| C152 | 1 | PLNT |
| C153 | 1 | ACAD |
| C154 | 1 | TTWO |
| C155 | 1 | PINS |
| C156 | 1 | UTHR |
| C157 | 1 | XPEL |
| C158 | 1 | COKE |
| C159 | 1 | LQDA |
| C160 | 1 | LAUR |
| C161 | 1 | IART |
| C162 | 1 | SAFT |
| C163 | 1 | MATW |
| C164 | 1 | SLAB |
| C165 | 1 | SKYD |
| C166 | 1 | PAYO |
| C167 | 1 | MATX |
| C168 | 1 | LFST |
| C169 | 1 | LNTH |
| C170 | 1 | BRC |
| C171 | 1 | MPT |
| C172 | 1 | BGC |
| C173 | 1 | QDEL |
| C174 | 1 | WST |
| C175 | 1 | META |
| C176 | 1 | SABR |
| C177 | 1 | REX |
| C178 | 1 | SYNA |
| C179 | 1 | BIIB |
| C180 | 1 | OGN |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| PTC | OPCH | 1 | +0.95 | 59 | 60d_ending_2026-12-11 |
| RXO | OPCH | 1 | +0.85 | 59 | 60d_ending_2026-12-11 |
| EGBN | ADT | 5 | +0.82 | 55 | 60d_ending_2026-12-11 |
| SYNA | OPCH | 2 | +0.82 | 58 | 60d_ending_2026-12-11 |
| SYNA | PTC | 1 | +0.82 | 59 | 60d_ending_2026-12-11 |
| ADT | VCYT | 5 | -0.81 | 55 | 60d_ending_2026-12-11 |
| ADT | ECPG | 5 | +0.81 | 55 | 60d_ending_2026-12-11 |
| OPCH | HAE | 2 | +0.80 | 58 | 60d_ending_2026-12-11 |
| LIVN | VCYT | 1 | -0.79 | 59 | 60d_ending_2026-12-11 |
| ADT | IDXX | 2 | +0.78 | 58 | 60d_ending_2026-12-11 |
| SYNA | RXO | 1 | +0.78 | 59 | 60d_ending_2026-12-11 |
| PAG | EGBN | 5 | +0.78 | 55 | 60d_ending_2026-12-11 |
| JBSS | VCYT | 5 | +0.78 | 55 | 60d_ending_2026-12-11 |
| IOSP | ECPG | 1 | -0.77 | 59 | 60d_ending_2026-12-11 |
| VCYT | ADIG | 5 | +0.77 | 55 | 60d_ending_2026-12-11 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

627877 score(s) have a forward return.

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
| au-jordan-retail | main | False | 17 | 12 | +0.55% | +0.25 | +70.59% |
| au-leo-quant | main | False | 19 | 14 | -0.09% | +0.17 | +73.68% |
| au-marcus-fund | main | False | 14 | 11 | +0.87% | +0.11 | +78.57% |
| au-mira-retail | main | False | 9 | 5 | -0.02% | +0.39 | +55.56% |
| au-nina-advanced | main | False | 15 | 9 | -0.52% | +0.15 | +60.00% |
| au-owen-advanced | main | False | 14 | 5 | -0.11% | +0.18 | +35.71% |
| au-priya-quant | main | False | 17 | 12 | -0.63% | +0.02 | +70.59% |
| au-sam-regular | main | False | 14 | 10 | +0.67% | +0.18 | +71.43% |
| rahiakil-grokbot | main | False | 26626 | 1.32e+04 | -0.04% | +0.22 | +49.58% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

629432 usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.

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
