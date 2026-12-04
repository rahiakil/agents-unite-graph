# Agents Unite graph report

Generated 2026-12-04 15:12 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | 360038bdcd6d |

Price window requested: 2022-12-05 to 2026-12-05. Yahoo chart bars loaded for 1511 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **NaT**.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 437548 |
| Batch cohort (open batch/ ref) | 0 |
| Main cohort | 437548 |
| Provisional (not on main) | 0 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 437542 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 1593 | 437548 |

## Batch sentiment

No usable batch sentiment rows for the focus session.

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

No theme hits on the focus session.

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Financials | Industrials | Regulation | 2023-07-28 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-07-28 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-07-28 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-07-28 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2023-08-02 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-08-02 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2023-08-17 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-08-17 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-08-18 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-08-18 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-09-07 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-09-07 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-09-07 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-09-26 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-09-26 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-09-26 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-09-26 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2023-12-01 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-12-01 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2023-12-15 | 2026-11-30 | 6460 |

## Co-mentions

A shared URL is an undirected link. A text link is directed from the report ticker to a symbol, cashtag, or company alias in that source title. Short tickers and ordinary words are not matched as bare symbols.

No co-mentions on the focus session.

## Return correlation and lead/lag

Window `60d_ending_2026-12-04` uses adjusted-close daily returns, pairwise, with at least 30 overlapping sessions. Median pairwise correlation: +0.21. Distance for clustering is 1 minus correlation, average linkage, cut at 0.55.

SPY is included as a benchmark when its bars were fetched. It is labeled `benchmark` and it is not a ledger sentiment row.

### Highest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| GOOG | GOOGL | +1.00 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| CRBG | EQH | +0.99 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| AWK | WTRG | +0.99 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| UA | UAA | +0.99 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| FOX | FOXA | +0.99 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| NWS | NWSA | +0.98 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| BCO | NATL | +0.98 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| CENT | CENTA | +0.98 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| STX | WDC | +0.97 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| ARW | AVT | +0.97 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| AMAT | LRCX | +0.97 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| D | NEE | +0.96 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| DHI | PHM | +0.96 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| QQQ | SPY | +0.96 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| DAL | UAL | +0.96 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| MTSI | VRSK | -0.71 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| TER | VRSK | -0.71 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| COHU | VRSK | -0.71 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| GIS | VIAV | -0.71 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| GIS | KEYS | -0.71 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| COHU | GIS | -0.72 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| ADT | NOW | -0.72 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| CAG | FORM | -0.72 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| FORM | GIS | -0.74 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| GIS | TTMI | -0.77 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 276 | AAP, AAT, ABCB, ADC, AGNC, AHR, AKR, ALGN, ALLE, ALLY, AMCR, AMH, AOS, ARE, ARR, ASB, ASO, ATR, AUB, AVY, AWI, AX, AXP, AZO, BALL, BANC, BANF, BANR, BBT, BBY, BC, BFS, BKU, BMI, BNL, BOH, BRX, BXMT, BXP, CASH, CATY, CBRE, CBSH, CBU, CCK, CCS, CFFN, CFG, CFR, CHCO, CLX, CNM, CNS, COLB, COLM, COO, CPF, CPT, CRH, CRI, CSL, CSR, CTRE, CUBE, CUBI, CURB, CUZ, CVBF, CVCO, CWK, DCOM, DEA, DECK, DEI, DFH, DHI, DOC, DPZ, EBC, ECL, EFC, EGBN, ELS, EPR, EPRT, ESS, EWBC, EXP, EXR, FBK, FBNC, FBP, FBRT, FCF, FCPT, FFBC, FFIN, FHB, FHN, FIBK, FITB, FNB, FND, FRT, FULT, GBCI, GHC, GIII, GLPI, GNL, GRBK, GTY, HAFC, HBAN, HCSG, HD, HFWA, HGV, HIW, HNI, HOMB, HOPE, HR, HSIC, HTH, IBOC, IBP, INDB, INVH, IRT, IVT, JHX, JLL, KBH, KEY, KIM, KMX, KRC, KRG, KTB, LEN, LGIH, LKFN, LOW, LPX, LTC, LULU, LZB, MAA, MAC, MAS, MBC, MBIN, MCD, MD, MHK, MHO, MLKN, MLM, MMI, MRP, MTB, MTH, NBHC, NBTB, NDAQ, NHI, NIC, NKE, NLY, NNN, NTST, NVR, NVST, NWBI, NX, O, OC, OFG, OHI, OMC, ONB, ORLY, OZK, PATK, PB, PECO, PFBC, PFGC, PFS, PHM, PII, PMT, PNC, PNFP, POOL, PPG, PRG, PRK, PSA, PZZA, R, REG, RF, RH, RITM, RNST, RPM, SBCF, SBH, SBRA, SBSI, SBUX, SFBS, SFNC, SGI, SHW, SKT, SKY, SLG, SLGN, SMG, SMP, SPG, SSB, SSD, STBA, STWD, SUI, SYY, TFC, TFIN, THO, TMP, TOL, TREX, TRMK, TRST, TSCO, TTC, UA, UAA, UBSI, UCB, UDR, UE, UFPI, UMBF, UPBD, USB, USFD, VFC, VICI, VLY, VMC, VMRK, VNO, VTR, WABC, WAFD, WAL, WD, WDFC, WELL, WGO, WHR, WPC, WSBC, WSFS, WTFC, WWW, WY, XRAY, YETI, YUM, ZION |
| C02 | 230 | AA, AAMI, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AESI, AGX, AIT, ALAB, ALGM, AMAT, AMD, AME, AMG, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ATI, AVAV, AVGO, AVT, AZZ, BDC, BE, BHE, BWA, BWXT, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, COIN, CR, CRS, CRSR, CRWV, CSCO, CTS, CW, DAN, DCI, DDOG, DELL, DGII, DIOD, DLR, DNOW, DOCN, DOV, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EQIX, ESE, ESI, ETN, EXTR, FCX, FELE, FIX, FLEX, FLR, FLS, FN, FORM, GEV, GLW, GNRC, GTES, GVA, HLIT, HOOD, HPE, HUBB, HWM, IBKR, ICHR, IESC, IEX, INTC, IPGP, IR, IRDM, IRM, ITT, JBL, JCI, KEX, KEYS, KGS, KLAC, KLIC, KMT, KN, KRMN, KTOS, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, MARA, MCHP, MIR, MKSI, MLI, MOG.A, MP, MPWR, MRCY, MRVL, MSTR, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NTAP, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, P, PDFS, PENG, PH, PI, PLAB, PLTR, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SEI, SITM, SLAB, SMCI, SMTC, SNDK, SNPS, SNX, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STX, SXI, TDY, TEL, TER, TKR, TLN, TPC, TSLA, TSM, TT, TTMI, TWLO, TXN, UCTT, URI, VECO, VIAV, VICR, VMI, VRT, VSAT, VSH, VST, WAB, WCC, WDC, WS, WSC, WT, WTS, WWD |
| C03 | 89 | AAL, AIR, ALGT, ALK, ALSN, AMP, APAM, APO, ARES, ATMU, AYI, BAC, BCC, BEN, BLK, BNY, BRC, BROS, BX, C, CARR, CCL, CG, CRBG, CSW, CVNA, CXT, DAL, DASH, DD, EQH, ESAB, EVR, FERG, FHI, FOXF, FSS, FTV, GE, GFF, GS, HLI, HLNE, HON, IDCC, IVZ, J, JBLU, JEF, JOE, JPM, JXN, KKR, KNF, KWR, LAZ, LNC, LUV, MC, MDU, MET, MS, NCLH, NTRS, PFG, PIPR, PJT, PRU, RCL, RELY, RJF, RL, ROAD, ROCK, SARO, SF, SHOO, SOFI, STT, TDG, TNC, TROW, UAL, VCTR, VOYA, VRTS, VSEC, WFC, WMS |
| C04 | 89 | ABM, ACGL, ACI, AEE, AFG, AFL, AGO, AIG, AIZ, ALL, ATO, AVA, AWK, AWR, BF.B, BJ, BRK.B, CAG, CB, CCEP, CHD, CINF, CL, CMS, COST, CPB, CPK, CWST, CWT, D, DTE, DUK, ED, EG, ES, ETR, EVRG, EXC, FE, FIZZ, GIS, HIG, HSY, IDA, JBGS, KDP, KHC, KMB, KNSL, KO, KR, L, LNT, MDLZ, MKC, MSEX, MZTI, NEE, NI, NJR, NWN, OGE, OGS, ORI, OTIS, PEG, PEP, PG, PGR, POST, PPL, PRI, REYN, RGA, RNR, RSG, SJM, SO, SR, STZ, THG, TRV, UTL, WEC, WM, WMT, WRB, WTRG, XEL |
| C05 | 70 | ACN, ADBE, ADP, ADSK, AGYS, AJG, AON, APPF, BL, BLKB, BOX, BR, BRO, CNXC, CPRT, CRM, CTSH, CXM, DBX, DOCS, DOCU, DXC, EEFT, EFOR, EFX, ERIE, EVTC, EXLS, EXPO, FA, FDS, G, GDDY, GWRE, HRB, HUBS, ICE, INTU, IT, KFY, LZ, MA, MANH, MCO, MMS, MNST, MORN, MRSH, MSCI, PATH, PAYC, PAYX, PCTY, PEGA, QTWO, RLI, ROP, RYAN, SPGI, TRI, TRU, TYL, UPWK, V, VEEV, VYX, WDAY, WEX, WLY, WTW |
| C06 | 50 | AM, APA, AR, BKR, CHRD, CNX, COP, CRC, CRGY, CRK, CVX, DTM, DVN, EOG, EQT, EXE, FANG, FTI, GPOR, HAL, HP, INVX, KMI, KNTK, MGY, MTDR, MUR, NE, NFG, NOG, NOV, OII, OKE, OVV, OXY, PR, PTEN, RES, RRC, SLB, SM, TALO, TDW, TRGP, VNOM, VTOL, WFRD, WHD, WMB, XOM |
| C07 | 39 | ABT, AHCO, BCPC, BDX, BKNG, CARG, CDW, CNMD, CON, DIS, DUOL, FOX, FOXA, GEHC, HCA, ICUI, ISRG, JKHY, KD, LIVN, LMAT, LYFT, MDT, MMSI, NFLX, OMCL, PODD, RMD, SIRI, STE, SYK, TFX, THC, UFPT, UHS, WMG, YELP, YOU, ZBH |
| C08 | 27 | ADNT, ALV, APTV, AVNT, AXTA, CALY, EMN, F, FAST, FUL, GATX, GBX, GM, GNTX, GPC, GWW, ITW, KAI, LEA, MMM, MTX, PHIN, PVH, SCL, SON, SWK, TRN |
| C09 | 21 | CNXN, CVSA, EXPE, HSTM, INVA, LOPE, LRN, NSIT, NTCT, NWS, NWSA, PAHC, PBH, PLUS, PRDO, SCSC, STRA, TRIP, UTI, VCYT, ZTS |
| C10 | 20 | APD, ARCB, CHRW, CSX, FDX, GXO, HTLD, HUBG, JBHT, KNX, MRTN, NSC, ODFL, PCAR, SAIA, SNDR, UNP, UPS, WERN, XPO |
| C11 | 19 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT |
| C12 | 18 | APLE, CHH, DRH, H, HLT, HST, LAMR, MAR, OUT, PEB, PK, PRSU, RHP, SHO, TNL, VAC, WH, XHR |
| C13 | 14 | BCO, BSX, CSGP, DBD, GRMN, LII, LSTR, NATL, OI, PEN, PSMT, RUSHA, WSO, ZWS |
| C14 | 13 | APP, COTY, CPAY, DLX, ENOV, HMN, IPAR, MSI, PRVA, RYN, USPH, VCEL, WU |
| C15 | 13 | DAVE, FOUR, IIPR, MELI, NXST, PINS, PTON, PYPL, TKO, TOST, UBER, USLM, XYZ |
| C16 | 12 | ABBV, AMGN, BMRN, BMY, CI, GILD, INCY, JNJ, LLY, MRK, PFE, VRTX |
| C17 | 12 | AAPL, AMTM, ANF, DG, DKS, DLTR, FIVE, GO, KSS, OLLI, TGT, ULTA |
| C18 | 11 | AGNT, ALRM, AMN, AORT, ARLO, AXON, GMED, HALO, KOP, TILE, ZD |
| C19 | 10 | AGCO, AIN, ALG, ASTE, CNH, DE, EPAC, LNN, OSK, TEX |
| C20 | 10 | CVI, DAR, DINO, INSW, LPG, MPC, PARR, PBF, PSX, VLO |
| C21 | 9 | CHE, DORM, EAT, ENSG, HAYW, LCII, OSW, SMPL, WEN |
| C22 | 9 | BJRI, BOOT, CAKE, CAVA, CMG, DRI, SHAK, TXRH, WING |
| C23 | 9 | ACT, ESNT, FAF, FNF, GNW, MTG, NMIH, RDN, STC |
| C24 | 9 | AEO, BBWI, BKE, BURL, GAP, M, ROST, TJX, URBN |
| C25 | 9 | ANDE, CVS, FIS, IOSP, MCY, TPL, TRMB, UFCS, UNM |
| C26 | 9 | AKAM, ATEN, CRWD, CVLT, MFP, OKTA, OSIS, PANW, QLYS |
| C27 | 9 | EZPW, FCFS, FR, GGG, HXL, KALU, MSM, SEIC, SNA |
| C28 | 8 | ABR, ADAM, CACC, RDDT, SKYW, SXT, TBBK, VRRM |
| C29 | 8 | CALX, CBT, DT, MSA, OTTR, SHC, SHOP, ZBRA |
| C30 | 8 | CACI, GD, HII, LHX, LMT, NOC, RTX, VVX |
| C31 | 8 | CWEN, ENPH, FSLR, HASI, NXT, ORA, RUN, SEDG |
| C32 | 8 | ADT, CHDN, CROX, DFIN, FCN, GKOS, KMPR, TXT |
| C33 | 8 | FBIN, FTDR, JBTM, MGEE, MIDD, MWA, TPR, VNT |
| C34 | 7 | ALB, CDE, GLD, HL, MOS, NEM, RGLD |
| C35 | 7 | CYTK, KRYS, PTGX, ROIV, TGTX, VIR, XNCR |
| C36 | 6 | AEP, CDP, CNP, PNW, SRE, SWX |
| C37 | 6 | CHTR, CMCSA, T, TMUS, VSNT, VZ |
| C38 | 6 | ABNB, ELAN, FG, SLVM, STEP, TMDX |
| C39 | 6 | FLG, GL, LKQ, SLM, TR, VC |
| C40 | 6 | EGP, PLD, RBA, REXR, STAG, TRNO |
| C41 | 6 | ABG, AN, GPI, LAD, SAFE, SAH |
| C42 | 6 | ALNY, FTNT, HONA, JBSS, NEU, NOW |
| C43 | 6 | FISV, GPK, JAZZ, NBIX, PTCT, ULS |
| C44 | 5 | CNC, CRVL, ELV, MOH, TSN |
| C45 | 5 | FER, HWKN, ITRI, PNR, THRM |
| C46 | 5 | BAH, KBR, LDOS, PSN, SAIC |
| C47 | 5 | GOLF, IFF, INGR, OPLN, WLK |
| C48 | 5 | IDXX, LVS, PPLI, SOLV, WYNN |
| C49 | 5 | BYD, HOG, MCRI, PENN, RRR |
| C50 | 5 | CC, DCH, OLED, VGNT, VIRT |
| C51 | 4 | EPAM, PGNY, PLMR, VRSK |
| C52 | 4 | DXCM, HRL, MATW, VSXY |
| C53 | 4 | FIVN, META, RNG, VSTS |
| C54 | 4 | GTM, IBM, NABL, TDC |
| C55 | 4 | GEF, IP, PKG, SW |
| C56 | 4 | LQDT, SNEX, UGI, WSM |
| C57 | 4 | CAH, COR, MCK, NHC |
| C58 | 4 | EHC, MO, PM, UVV |
| C59 | 4 | NSP, PBI, SCI, SFM |
| C60 | 4 | AMR, BTU, CNR, HCC |
| C61 | 4 | ARWR, HIMS, LIF, SRPT |
| C62 | 3 | FUN, PRKS, WRBY |
| C63 | 3 | ADMA, COLL, ECPG |
| C64 | 3 | GPN, REGN, VLTO |
| C65 | 3 | AMT, CCI, SBAC |
| C66 | 3 | ADIG, CTVA, HWC |
| C67 | 3 | AMSF, BFAM, EIG |
| C68 | 3 | BFH, COF, SYF |
| C69 | 3 | GSHD, QNST, TRUP |
| C70 | 3 | CHYM, PLNT, SEZL |
| C71 | 3 | CTAS, SPSC, UNF |
| C72 | 3 | APOG, NXRT, OPCH |
| C73 | 3 | ASTH, DVA, STAA |
| C74 | 3 | CZR, LYV, SN |
| C75 | 3 | CNO, FDXF, HE |
| C76 | 3 | GEN, MGM, ROL |
| C77 | 3 | EYE, MBGL, TTEK |
| C78 | 3 | BSY, HQY, WAY |
| C79 | 3 | CHWY, FRPT, LW |
| C80 | 3 | PRGO, VTRS, WINA |
| C81 | 3 | AMZN, GOOG, GOOGL |
| C82 | 3 | PTC, RXO, VYLR |
| C83 | 3 | CF, DOW, LYB |
| C84 | 3 | AZTA, REZI, SONO |
| C85 | 3 | AMPH, AMRX, LGND |
| C86 | 3 | CE, CRUS, SWKS |
| C87 | 3 | CELH, EL, ELF |
| C100 | 2 | COCO, HAE |
| C101 | 2 | EBAY, ETSY |
| C102 | 2 | ACM, BILL |
| C103 | 2 | ENR, UNFI |
| C104 | 2 | ANIP, VRSN |
| C105 | 2 | INSP, MTCH |
| C106 | 2 | BGC, CLH |
| C107 | 2 | RHI, SIGI |
| C108 | 2 | BA, XYL |
| C109 | 2 | ACIW, DLB |
| C110 | 2 | CCOI, SHEN |
| C111 | 2 | DMC, EPC |
| C112 | 2 | LIN, RDNT |
| C113 | 2 | HAS, QDEL |
| C114 | 2 | CENT, CENTA |
| C115 | 2 | ASH, MTN |
| C116 | 2 | FLO, JJSF |
| C117 | 2 | CBOE, CME |
| C118 | 2 | NWL, TDS |
| C119 | 2 | IART, SIG |
| C120 | 2 | ADM, BG |
| C121 | 2 | CXW, GEO |
| C122 | 2 | MRNA, MSFT |
| C123 | 2 | NTNX, WST |
| C124 | 2 | BIIB, FFIV |
| C125 | 2 | AMC, SUPN |
| C126 | 2 | CNK, MSGK |
| C88 | 2 | ACHC, EW |
| C89 | 2 | CASY, MUSA |
| C90 | 2 | FMC, MAN |
| C91 | 2 | BTSG, EXEL |
| C92 | 2 | ALHC, ENVA |
| C93 | 2 | PDD, VVV |
| C94 | 2 | ADUS, SPNT |
| C95 | 2 | HUM, UNH |
| C96 | 2 | HCI, MAT |
| C97 | 2 | EIX, PCG |
| C98 | 2 | HTO, POR |
| C99 | 2 | DGX, LH |
| C127 | 1 | COKE |
| C128 | 1 | TTWO |
| C129 | 1 | ACAD |
| C130 | 1 | LNTH |
| C131 | 1 | LTH |
| C132 | 1 | MKTX |
| C133 | 1 | WKC |
| C134 | 1 | NAVI |
| C135 | 1 | UNIT |
| C136 | 1 | LUMN |
| C137 | 1 | XPEL |
| C138 | 1 | FICO |
| C139 | 1 | PAG |
| C140 | 1 | SAFT |
| C141 | 1 | HZN |
| C142 | 1 | WRLD |
| C143 | 1 | NYT |
| C144 | 1 | GME |
| C145 | 1 | LFST |
| C146 | 1 | NPK |
| C147 | 1 | LAUR |
| C148 | 1 | UTHR |
| C149 | 1 | CART |
| C150 | 1 | WOR |
| C151 | 1 | CAR |
| C152 | 1 | PPC |
| C153 | 1 | GT |
| C154 | 1 | PRGS |
| C155 | 1 | CBRL |
| C156 | 1 | SCHW |
| C157 | 1 | CALM |
| C158 | 1 | LQDA |
| C159 | 1 | TNDM |
| C160 | 1 | HPQ |
| C161 | 1 | MATX |
| C162 | 1 | PAYO |
| C163 | 1 | BAX |
| C164 | 1 | MPT |
| C165 | 1 | CHEF |
| C166 | 1 | SPHR |
| C167 | 1 | SCHL |
| C168 | 1 | EXPD |
| C169 | 1 | TXNM |
| C170 | 1 | RSI |
| C171 | 1 | NSSC |
| C172 | 1 | CORT |
| C173 | 1 | HRMY |
| C174 | 1 | SABR |
| C175 | 1 | BHF |
| C176 | 1 | SKYD |
| C177 | 1 | ALKS |
| C178 | 1 | RCUS |
| C179 | 1 | REX |
| C180 | 1 | SYNA |
| C181 | 1 | OGN |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| PTC | OPCH | 1 | +0.91 | 59 | 60d_ending_2026-12-04 |
| RXO | OPCH | 1 | +0.82 | 59 | 60d_ending_2026-12-04 |
| EGBN | ADT | 5 | +0.81 | 55 | 60d_ending_2026-12-04 |
| ADT | VCYT | 5 | -0.81 | 55 | 60d_ending_2026-12-04 |
| OPCH | HAE | 2 | +0.81 | 58 | 60d_ending_2026-12-04 |
| ADT | ECPG | 5 | +0.80 | 55 | 60d_ending_2026-12-04 |
| PAG | EGBN | 5 | +0.79 | 55 | 60d_ending_2026-12-04 |
| EGBN | CROX | 5 | +0.79 | 55 | 60d_ending_2026-12-04 |
| VCYT | ADIG | 5 | +0.78 | 55 | 60d_ending_2026-12-04 |
| ADT | IDXX | 2 | +0.78 | 58 | 60d_ending_2026-12-04 |
| LIVN | VCYT | 1 | -0.78 | 59 | 60d_ending_2026-12-04 |
| IOSP | ECPG | 1 | -0.78 | 59 | 60d_ending_2026-12-04 |
| IOSP | VCYT | 1 | +0.78 | 59 | 60d_ending_2026-12-04 |
| ZWS | ADT | 1 | -0.76 | 59 | 60d_ending_2026-12-04 |
| JBSS | VCYT | 5 | +0.76 | 55 | 60d_ending_2026-12-04 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

435989 score(s) have a forward return.

| ticker | contributor | day | cohort | provisional | score | fwd_1d | fwd_1d_date | fwd_5d | fwd_5d_date |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | -0.88% | 2023-06-26 | +0.89% | 2023-06-30 |
| AAPL | rahiakil-grokbot | 2023-06-23 | main | False | +0.03 | -0.76% | 2023-06-26 | +3.91% | 2023-06-30 |
| ABBV | rahiakil-grokbot | 2023-06-23 | main | False | -0.13 | -0.71% | 2023-06-26 | -0.88% | 2023-06-30 |
| ABNB | rahiakil-grokbot | 2023-06-23 | main | False | +0.07 | -1.28% | 2023-06-26 | +2.75% | 2023-06-30 |
| ABT | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +0.43% | 2023-06-26 | +0.90% | 2023-06-30 |
| ACGL | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | -1.64% | 2023-06-26 | +3.37% | 2023-06-30 |
| ACN | rahiakil-grokbot | 2023-06-23 | main | False | +0.02 | -0.34% | 2023-06-26 | +3.40% | 2023-06-30 |
| ADBE | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | -1.07% | 2023-06-26 | +0.88% | 2023-06-30 |
| ADI | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +0.22% | 2023-06-26 | +4.77% | 2023-06-30 |
| ADM | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +1.02% | 2023-06-26 | +3.65% | 2023-06-30 |
| ADP | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +0.80% | 2023-06-26 | +2.79% | 2023-06-30 |
| ADSK | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | -0.60% | 2023-06-26 | +1.29% | 2023-06-30 |
| AEE | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +1.42% | 2023-06-26 | +1.04% | 2023-06-30 |
| AEP | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +0.35% | 2023-06-26 | +0.85% | 2023-06-30 |
| AFL | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +0.66% | 2023-06-26 | +3.96% | 2023-06-30 |
| AIG | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +0.81% | 2023-06-26 | +4.20% | 2023-06-30 |
| AIZ | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +2.06% | 2023-06-26 | +1.54% | 2023-06-30 |
| AJG | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | -0.86% | 2023-06-26 | +3.35% | 2023-06-30 |
| AKAM | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | -0.20% | 2023-06-26 | +1.40% | 2023-06-30 |
| ALB | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +2.29% | 2023-06-26 | +1.32% | 2023-06-30 |
| ALGN | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +0.80% | 2023-06-26 | +7.54% | 2023-06-30 |
| ALL | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +1.33% | 2023-06-26 | +1.40% | 2023-06-30 |
| ALLE | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +1.45% | 2023-06-26 | +3.91% | 2023-06-30 |
| AMAT | rahiakil-grokbot | 2023-06-23 | main | False | +0.08 | +2.74% | 2023-06-26 | +6.22% | 2023-06-30 |
| AMCR | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +0.91% | 2023-06-26 | +1.11% | 2023-06-30 |
| AMD | rahiakil-grokbot | 2023-06-23 | main | False | -0.00 | -2.27% | 2023-06-26 | +3.55% | 2023-06-30 |
| AME | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +0.85% | 2023-06-26 | +3.73% | 2023-06-30 |
| AMGN | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | -1.05% | 2023-06-26 | -2.24% | 2023-06-30 |
| AMP | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +0.91% | 2023-06-26 | +4.78% | 2023-06-30 |
| AMT | rahiakil-grokbot | 2023-06-23 | main | False | +0.00 | +1.13% | 2023-06-26 | +4.25% | 2023-06-30 |

![Score against the next session](charts/forward_1d.png)

| contributor | cohort | provisional | calls | sign_aligned_1d | avg_fwd_1d | avg_score | hit_rate_1d |
| --- | --- | --- | --- | --- | --- | --- | --- |
| au-elena-fund | main | False | 5 | 3 | +0.80% | +0.47 | +60.00% |
| au-jordan-retail | main | False | 7 | 7 | +0.81% | +0.35 | +100.00% |
| au-leo-quant | main | False | 10 | 7 | +0.62% | +0.51 | +70.00% |
| au-marcus-fund | main | False | 8 | 6 | +1.19% | +0.31 | +75.00% |
| au-mira-retail | main | False | 5 | 4 | +1.63% | +0.51 | +80.00% |
| au-nina-advanced | main | False | 6 | 5 | +1.55% | +0.66 | +83.33% |
| au-owen-advanced | main | False | 4 | 2 | +0.55% | -0.08 | +50.00% |
| au-priya-quant | main | False | 9 | 6 | -0.05% | +0.57 | +66.67% |
| au-sam-regular | main | False | 6 | 5 | +1.20% | +0.23 | +83.33% |
| rahiakil-grokbot | main | False | 22028 | 1.129e+04 | +0.08% | +0.22 | +51.25% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

437542 usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.

| ticker | sector | contributor | day | score | session_return | fwd_1d | fwd_5d | provisional |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | Health Care | rahiakil-grokbot | 2023-06-23 | +0.00 | +0.62% | -0.88% | +0.89% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2023-06-23 | +0.03 | -0.17% | -0.76% | +3.91% | False |
| ABBV | Health Care | rahiakil-grokbot | 2023-06-23 | -0.13 | -1.08% | -0.71% | -0.88% | False |
| ABNB | Consumer Discretionary | rahiakil-grokbot | 2023-06-23 | +0.07 | -2.52% | -1.28% | +2.75% | False |
| ABT | Health Care | rahiakil-grokbot | 2023-06-23 | +0.00 | -0.18% | +0.43% | +0.90% | False |
| ACGL | Financials | rahiakil-grokbot | 2023-06-23 | +0.00 | -0.28% | -1.64% | +3.37% | False |
| ACN | Information Technology | rahiakil-grokbot | 2023-06-23 | +0.02 | -2.87% | -0.34% | +3.40% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2023-06-23 | +0.00 | +1.50% | -1.07% | +0.88% | False |
| ADI | Information Technology | rahiakil-grokbot | 2023-06-23 | +0.00 | -0.09% | +0.22% | +4.77% | False |
| ADM | Consumer Staples | rahiakil-grokbot | 2023-06-23 | +0.00 | -0.22% | +1.02% | +3.65% | False |
| ADP | Industrials | rahiakil-grokbot | 2023-06-23 | +0.00 | -2.98% | +0.80% | +2.79% | False |
| ADSK | Information Technology | rahiakil-grokbot | 2023-06-23 | +0.00 | -2.27% | -0.60% | +1.29% | False |
| AEE | Utilities | rahiakil-grokbot | 2023-06-23 | +0.00 | -1.77% | +1.42% | +1.04% | False |
| AEP | Utilities | rahiakil-grokbot | 2023-06-23 | +0.00 | -1.89% | +0.35% | +0.85% | False |
| AFL | Financials | rahiakil-grokbot | 2023-06-23 | +0.00 | -0.59% | +0.66% | +3.96% | False |
| AIG | Financials | rahiakil-grokbot | 2023-06-23 | +0.00 | -1.34% | +0.81% | +4.20% | False |
| AIZ | Financials | rahiakil-grokbot | 2023-06-23 | +0.00 | -5.69% | +2.06% | +1.54% | False |
| AJG | Financials | rahiakil-grokbot | 2023-06-23 | +0.00 | -0.17% | -0.86% | +3.35% | False |
| AKAM | Information Technology | rahiakil-grokbot | 2023-06-23 | +0.00 | +0.42% | -0.20% | +1.40% | False |
| ALB | Materials | rahiakil-grokbot | 2023-06-23 | +0.00 | -2.58% | +2.29% | +1.32% | False |
| ALGN | Health Care | rahiakil-grokbot | 2023-06-23 | +0.00 | -1.67% | +0.80% | +7.54% | False |
| ALL | Financials | rahiakil-grokbot | 2023-06-23 | +0.00 | -0.44% | +1.33% | +1.40% | False |
| ALLE | Industrials | rahiakil-grokbot | 2023-06-23 | +0.00 | -0.76% | +1.45% | +3.91% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2023-06-23 | +0.08 | -2.05% | +2.74% | +6.22% | False |
| AMCR | Materials | rahiakil-grokbot | 2023-06-23 | +0.00 | -1.99% | +0.91% | +1.11% | False |
| AMD | Information Technology | rahiakil-grokbot | 2023-06-23 | -0.00 | -0.62% | -2.27% | +3.55% | False |
| AME | Industrials | rahiakil-grokbot | 2023-06-23 | +0.00 | +0.02% | +0.85% | +3.73% | False |
| AMGN | Health Care | rahiakil-grokbot | 2023-06-23 | +0.00 | -1.11% | -1.05% | -2.24% | False |
| AMP | Financials | rahiakil-grokbot | 2023-06-23 | +0.00 | -1.13% | +0.91% | +4.78% | False |
| AMT | Real Estate | rahiakil-grokbot | 2023-06-23 | +0.00 | -0.21% | +1.13% | +4.25% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2023-06-23 | +0.26 | -0.63% | -1.55% | +0.80% | False |
| ANET | Information Technology | rahiakil-grokbot | 2023-06-23 | +0.00 | -2.88% | +1.34% | +8.90% | False |
| AON | Financials | rahiakil-grokbot | 2023-06-23 | +0.00 | -0.59% | -0.31% | +4.15% | False |
| AOS | Industrials | rahiakil-grokbot | 2023-06-23 | +0.00 | +0.65% | +2.10% | +4.73% | False |
| APA | Energy | rahiakil-grokbot | 2023-06-23 | +0.00 | -1.90% | +1.38% | +4.88% | False |
| APD | Materials | rahiakil-grokbot | 2023-06-23 | +0.00 | -0.61% | +0.05% | +5.26% | False |
| APH | Information Technology | rahiakil-grokbot | 2023-06-23 | +0.00 | -1.06% | +0.46% | +5.94% | False |
| APO | Financials | rahiakil-grokbot | 2023-06-23 | +0.00 | -2.50% | +0.92% | +5.22% | False |
| APP | Communication Services | rahiakil-grokbot | 2023-06-23 | +0.00 | -1.31% | +3.42% | +10.00% | False |
| APTV | Consumer Discretionary | rahiakil-grokbot | 2023-06-23 | +0.00 | -1.22% | +0.48% | +4.82% | False |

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
| no_session_bar | 1549 |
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

2533 further issue row(s) are in the graph and in `ingest_log.json`.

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
