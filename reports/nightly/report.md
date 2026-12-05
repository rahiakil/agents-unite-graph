# Agents Unite graph report

Generated 2026-12-05 15:07 UTC by agents-unite-graph 0.1.0 on Ladybug 0.22.3.

Ledger: `rahiakil/agents-unite` (public), read with `unauthenticated`.

Post-close headlines describe the session that just finished. The forecast targets are the next trading session and the fifth trading session after the report date. The same-session return is a diagnostic of that recap.

## Sources this run

| Ref | Kind | Provisional | Pull request | Commit |
| --- | --- | --- | --- | --- |
| main | main | no |  | 48ce1fe86b0d |

Price window requested: 2022-06-11 to 2026-12-06. Yahoo chart bars loaded for 1512 symbol(s). Stooq: Stooq did not return a CSV. The response was an HTML browser check, so daily bars were not read from Stooq.

Focus session for the batch tables: **NaT**.

## Coverage

| Item | Count |
| --- | --- |
| Reports loaded | 498598 |
| Batch cohort (open batch/ ref) | 0 |
| Main cohort | 498598 |
| Provisional (not on main) | 0 |
| Flagged synthetic and excluded from efficacy tables | 6 |
| Usable sentiment rows | 498592 |

Graph counts from `queries/coverage.cypher`:

| tickers | sentiment_edges |
| --- | --- |
| 1594 | 498598 |

## Batch sentiment

No usable batch sentiment rows for the focus session.

## Themes

Themes are pattern matches on source titles (the headline or the post text). The rules are listed at the end of this report. A hit is not a judgment added by the report.

No theme hits on the focus session.

### Across later sessions

The query links a theme in one sector to the same theme in a different sector on a later session. That is co-occurrence over time.

| from_sector | to_sector | theme | first_day | later_day | ticker_pairs |
| --- | --- | --- | --- | --- | --- |
| Financials | Industrials | Regulation | 2023-03-02 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-03-02 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-03-02 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2023-03-02 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2023-03-07 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2023-03-17 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-03-17 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-04-28 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-05-31 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-05-31 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2023-05-31 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2023-06-05 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-06-05 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-06-05 | 2026-12-02 | 6460 |
| Financials | Industrials | Regulation | 2023-06-05 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2023-07-26 | 2026-11-30 | 6460 |
| Financials | Industrials | Regulation | 2023-07-26 | 2026-12-01 | 6460 |
| Financials | Industrials | Regulation | 2023-07-26 | 2026-12-03 | 6460 |
| Financials | Industrials | Regulation | 2023-07-26 | 2026-12-04 | 6460 |
| Financials | Industrials | Regulation | 2023-08-10 | 2026-12-03 | 6460 |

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
| D | NEE | +0.97 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| QQQ | SPY | +0.96 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| MA | V | +0.96 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| DAL | UAL | +0.96 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |

### Lowest correlations

| left_symbol | right_symbol | rho | n | window | method |
| --- | --- | --- | --- | --- | --- |
| TER | VRSK | -0.70 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| TTMI | WTRG | -0.70 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| EPAM | VCYT | -0.70 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| MTSI | VRSK | -0.70 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| GIS | KEYS | -0.70 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| COHU | GIS | -0.71 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| COHU | VRSK | -0.71 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| ADT | NOW | -0.72 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| FORM | GIS | -0.73 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |
| GIS | TTMI | -0.75 | 60 | 60d_ending_2026-12-04 | pearson_adj_close |

![Correlation clusters](charts/correlation.png)

### Clusters

| Cluster | Size | Members |
| --- | --- | --- |
| C01 | 256 | AAT, ABCB, ADC, AGNC, AKR, ALGN, ALLE, ALLY, AMCR, AMH, AOS, ARE, ARR, ASB, ASO, ATR, AUB, AVY, AWI, AX, AXP, BALL, BANC, BANF, BANR, BBT, BC, BCO, BFS, BKU, BMI, BNL, BOH, BRX, BXMT, BXP, CASH, CATY, CBRE, CBSH, CBU, CCK, CCS, CFFN, CFG, CFR, CHCO, CLX, COLB, COLM, CPF, CPT, CRH, CRI, CSL, CSR, CUBE, CUBI, CURB, CUZ, CVBF, CVCO, CWK, DCOM, DEA, DEI, DFH, DHI, DOC, DORM, EBC, ECL, EFC, EGBN, ELS, EPR, EPRT, ESS, EWBC, EXP, EXR, FBK, FBNC, FBP, FBRT, FCF, FCPT, FFBC, FFIN, FHB, FHN, FIBK, FITB, FNB, FND, FRT, FULT, GBCI, GIII, GLPI, GNL, GRBK, GTY, HAFC, HAYW, HBAN, HCSG, HD, HFWA, HGV, HIW, HNI, HOMB, HOPE, HR, HSIC, HTH, IBOC, IBP, INDB, INVH, IRT, IVT, JHX, JLL, KBH, KEY, KIM, KRC, KRG, KTB, LCII, LEN, LGIH, LKFN, LOW, LPX, LULU, LZB, MAA, MAC, MAS, MBC, MBIN, MHK, MHO, MLKN, MLM, MRP, MTB, MTH, NATL, NBHC, NBTB, NDAQ, NIC, NKE, NLY, NNN, NTST, NVR, NVST, NWBI, NX, NXST, O, OC, OFG, OMC, ONB, OZK, PATK, PB, PECO, PFBC, PFS, PHM, PII, PKG, PMT, PNC, PNFP, POOL, PPG, PRG, PRK, PSA, PVH, R, REG, RF, RH, RITM, RNST, RPM, SBCF, SBH, SBSI, SFBS, SFNC, SGI, SHW, SKT, SKY, SLG, SLGN, SMG, SMP, SMPL, SPG, SSB, SSD, STBA, STWD, SUI, SW, TFC, TFIN, THO, TMP, TOL, TREX, TRMK, TRST, TSCO, UA, UAA, UBSI, UCB, UDR, UE, UFPI, UMBF, UPBD, USB, VICI, VLY, VMC, VMRK, VNO, WABC, WAFD, WAL, WD, WDFC, WGO, WHR, WPC, WSBC, WSFS, WTFC, WWW, WY, XRAY, YETI, ZION |
| C02 | 219 | AA, AAON, ACLS, ACMR, ADEA, ADI, AEIS, AGX, AIT, ALAB, ALGM, AMAT, AMD, AME, AMKR, ANET, AOSL, APG, APH, ARM, ARMK, AROC, ARW, ASML, ATI, AVAV, AVGO, AVT, AZZ, BDC, BE, BHE, BWA, BWXT, CAT, CDNS, CEG, CENX, CGNX, CIEN, CLF, CLSK, CMC, CMI, COHR, COHU, CR, CRS, CRWV, CSCO, CTS, CW, DCI, DELL, DGII, DIOD, DLR, DNOW, DOCN, DOV, DXPE, DY, ECG, ECHO, EME, EMR, ENS, ENTG, EQIX, ESE, ESI, ETN, EXTR, FCX, FELE, FIX, FLEX, FLR, FLS, FN, FORM, GEV, GLW, GNRC, GTES, GVA, HLIT, HPE, HUBB, HWM, HXL, IBKR, ICHR, IESC, IEX, INTC, IPGP, IR, IRDM, IRM, ITT, JBL, JCI, KEYS, KGS, KLAC, KLIC, KMT, KN, KTOS, LBRT, LECO, LEU, LFUS, LITE, LRCX, LSCC, MARA, MCHP, MIR, MKSI, MLI, MOG.A, MP, MPWR, MRCY, MRVL, MTRN, MTSI, MTUS, MTZ, MU, MXL, MYRG, NBIS, NDSN, NGVT, NOVT, NPO, NRG, NTAP, NTCT, NUE, NVDA, NVT, NXPI, ON, ONTO, ORCL, P, PDFS, PENG, PH, PI, PLAB, PLXS, POWI, POWL, PRIM, PRLB, PWR, Q, QCOM, QQQ, RAL, RBC, RKLB, RMBS, ROG, ROK, RRX, RS, SANM, SEI, SITM, SLAB, SMCI, SMTC, SNDK, SNPS, SNX, SOLS, SPCX, SPXC, SPY, ST, STLD, STRL, STX, SXI, TDY, TEL, TER, TKR, TLN, TPC, TSLA, TSM, TT, TTMI, TXN, UCTT, URI, VECO, VIAV, VICR, VMI, VRT, VSAT, VSH, VST, WAB, WCC, WDC, WS, WSC, WT, WTS, WWD |
| C03 | 100 | AAL, AIR, ALGT, ALK, AMP, APAM, APLE, APO, ARES, ATMU, AYI, BAC, BEN, BLK, BNY, BX, C, CALY, CARR, CCL, CG, CHH, CNO, CNS, CRBG, CVNA, CXT, DAL, DASH, DAVE, DRH, EQH, ESAB, EVR, FERG, FHI, FOXF, FTV, GE, GS, H, HE, HLI, HLNE, HLT, HST, IDCC, IVZ, J, JBLU, JEF, JOE, JPM, JXN, KKR, KMX, LAZ, LNC, LUV, MAR, MC, MELI, MET, MS, NCLH, NTRS, PEB, PFG, PHIN, PIPR, PJT, PK, PRSU, PRU, PYPL, RCL, RHP, RJF, SARO, SBUX, SF, SHO, SOFI, STT, TDG, TNL, TROW, TTC, UAL, UBER, USLM, VAC, VCTR, VOYA, VRTS, VSEC, WFC, WH, XHR, XYZ |
| C04 | 63 | AEE, AGO, ATO, AVA, AWK, AWR, BF.B, CAG, CCEP, CHD, CL, CMS, COST, CPB, CPK, CWST, CWT, D, DTE, DUK, ED, ES, ETR, EVRG, EXC, FE, FIZZ, GIS, HSY, IDA, JBGS, KDP, KHC, KMB, KO, LNT, MDLZ, MKC, MSEX, NEE, NI, NJR, NWN, OGE, OGS, OTIS, PEG, PEP, PG, POST, PPL, REYN, RSG, SJM, SO, SR, STZ, UTL, WEC, WM, WMT, WTRG, XEL |
| C05 | 55 | ABT, AHCO, BBY, BCPC, BDX, BKNG, BRK.B, CARG, CDW, CNM, CNMD, CON, COO, DECK, DIS, DUOL, EEFT, EVTC, FOUR, GEHC, HCA, ICE, ICUI, IIPR, ISRG, JKHY, KD, LIVN, LMAT, LVS, LYFT, MA, MCO, MDT, MSCI, NFLX, OMCL, PODD, SIRI, SPGI, STE, SYK, TFX, THC, UFPT, UHS, ULTA, V, VFC, VYX, WMG, WYNN, YELP, YOU, ZBH |
| C06 | 53 | ACN, ADBE, ADP, ADSK, AJG, AON, APPF, BLKB, BR, BRO, BSY, CNXC, CPRT, CRM, CTSH, CXM, DXC, EFOR, EFX, ERIE, EXLS, EXPO, FA, FDS, G, GDDY, GWRE, HQY, HSTM, HUBS, INTU, IT, KFY, LZ, MANH, MORN, MRSH, PATH, PAYC, PAYX, PCTY, PEGA, QTWO, RLI, ROP, RYAN, TRI, TRU, TYL, UPWK, WDAY, WEX, WTW |
| C07 | 52 | AM, APA, AR, BKR, CHRD, CNX, COP, CRC, CRGY, CRK, CVX, DTM, DVN, EOG, EQT, EXE, FANG, FTI, GPOR, HAL, HP, INSW, INVX, KMI, KNTK, LPG, MGY, MTDR, MUR, NE, NFG, NOG, NOV, OII, OKE, OVV, OXY, PR, PTEN, RES, RRC, SLB, SM, TALO, TDW, TRGP, VNOM, VTOL, WFRD, WHD, WMB, XOM |
| C08 | 37 | ABM, ADNT, ALV, APD, APTV, AVNT, AXTA, BCC, CBT, CC, CSW, CSX, EMN, FAST, FUL, GATX, GBX, GFF, GNTX, GPC, GWW, ITW, KAI, KNF, KWR, LEA, MMM, MSA, MTX, NSC, OTTR, SCL, SON, SWK, TRN, UNP, VC |
| C09 | 28 | BROS, CNXN, CVSA, EXPE, HON, INVA, LOPE, LRN, MDU, NSIT, NWS, NWSA, PAHC, PBH, PLUS, PRDO, RELY, RL, ROAD, ROCK, SCSC, SHOO, STRA, TRIP, UTI, VCYT, WMS, ZTS |
| C10 | 25 | ACGL, ACI, AFG, AFL, AIG, AIZ, ALL, BJ, CAH, CB, CINF, COR, EG, HIG, KNSL, KR, L, MCK, ORI, PGR, PRI, RNR, THG, TRV, WRB |
| C11 | 20 | A, AVTR, BIO, BRKR, CERT, CRL, DHR, FTRE, ILMN, IQV, MEDP, MTD, NEO, NEOG, RGEN, RVTY, SDGR, TMO, WAT, WST |
| C12 | 20 | ARCB, CHRW, FDX, FFIV, GXO, HTLD, HUBG, JBHT, KNX, LSTR, MRTN, ODFL, PCAR, RUSHA, SAIA, SNDR, UPS, WERN, XPO, ZWS |
| C13 | 14 | AGCO, AIN, ALG, ALSN, ASTE, CNH, DE, EPAC, FSS, LNN, OSK, SNA, TEX, WOR |
| C14 | 13 | ALB, CDE, CWEN, FSLR, GLD, HASI, HL, MOS, NEM, NXT, ORA, RGLD, RUN |
| C15 | 13 | APP, COTY, CPAY, DLX, ENOV, HMN, IPAR, MSI, PRVA, RYN, USPH, VCEL, WU |
| C16 | 13 | AGNT, ALRM, AMN, AORT, ARLO, AXON, BL, DKNG, GMED, HALO, KOP, TILE, ZD |
| C17 | 13 | AAP, AZO, DPZ, GHC, MCD, MD, ORLY, PFGC, PZZA, SYY, USFD, VVV, YUM |
| C18 | 12 | ABBV, AMGN, BMRN, BMY, CI, GILD, INCY, JNJ, LLY, MRK, PFE, VRTX |
| C19 | 11 | ABR, ADAM, BFAM, CACC, MMSI, RDDT, RMD, SKYW, SXT, TBBK, VRRM |
| C20 | 9 | ACT, ESNT, FAF, FNF, GNW, MTG, NMIH, RDN, STC |
| C21 | 9 | BJRI, BOOT, CAKE, CAVA, CMG, DRI, SHAK, TXRH, WING |
| C22 | 9 | AEO, BBWI, BKE, BURL, GAP, M, ROST, TJX, URBN |
| C23 | 8 | CVI, DAR, DINO, MPC, PARR, PBF, PSX, VLO |
| C24 | 8 | CACI, GD, HII, LHX, LMT, NOC, RTX, VVX |
| C25 | 8 | ANDE, CVS, FIS, IOSP, MCY, TRMB, UFCS, UNM |
| C26 | 8 | CYTK, KRYS, MRNA, PTGX, ROIV, TGTX, VIR, XNCR |
| C27 | 8 | ADT, CHDN, CROX, DFIN, FCN, GKOS, KMPR, TXT |
| C28 | 8 | AHR, CTRE, LTC, NHI, OHI, SBRA, VTR, WELL |
| C29 | 7 | AKAM, ATEN, CRWD, CVLT, OKTA, PANW, QLYS |
| C30 | 7 | DDOG, FIVN, NTNX, PLTR, RNG, TWLO, VSTS |
| C31 | 7 | BOX, DBX, DOCS, DOCU, PBI, VEEV, WAY |
| C32 | 7 | LAMR, LQDT, OUT, SNEX, UGI, WLY, WSM |
| C33 | 7 | DG, DLTR, EYE, FIVE, GO, OLLI, TGT |
| C34 | 6 | ABNB, ELAN, KRMN, SLVM, STEP, TMDX |
| C35 | 6 | FISV, GPK, JAZZ, NBIX, PTCT, ULS |
| C36 | 6 | EZPW, FCFS, FR, GGG, KALU, MSM |
| C37 | 6 | CALX, DT, MTCH, SHC, SHOP, ZBRA |
| C38 | 6 | AEP, CDP, CNP, PNW, SRE, SWX |
| C39 | 6 | CHTR, CMCSA, T, TMUS, VSNT, VZ |
| C40 | 6 | FLG, GL, LKQ, RGA, SLM, TR |
| C41 | 6 | AMTM, ANF, DKS, IP, KSS, MZTI |
| C42 | 6 | ABG, AN, GPI, LAD, SAFE, SAH |
| C43 | 6 | EGP, PLD, RBA, REXR, STAG, TRNO |
| C44 | 6 | BSX, CSGP, LII, OI, PEN, WSO |
| C45 | 6 | FBIN, FG, FTDR, MGEE, PTON, VNT |
| C46 | 5 | AESI, EXPD, HRMY, KEX, TPL |
| C47 | 5 | COIN, CRSR, HOOD, META, MSTR |
| C48 | 5 | CNC, CRVL, ELV, MOH, TSN |
| C49 | 5 | CHE, EAT, ENSG, OSW, WEN |
| C50 | 5 | BAH, KBR, LDOS, PSN, SAIC |
| C51 | 5 | GOLF, IFF, INGR, OPLN, WLK |
| C52 | 5 | FOX, FOXA, LYV, SN, TKO |
| C53 | 5 | BYD, HOG, MCRI, PENN, RRR |
| C54 | 4 | DD, ENPH, SEDG, TNC |
| C55 | 4 | FER, HWKN, ITRI, PNR |
| C56 | 4 | AMR, BTU, CNR, HCC |
| C57 | 4 | AAMI, AMG, DAN, SEIC |
| C58 | 4 | FDXF, GPN, REGN, VLTO |
| C59 | 4 | EPAM, PGNY, PLMR, VRSK |
| C60 | 4 | ARWR, HIMS, LIF, SRPT |
| C61 | 4 | DXCM, HRL, MATW, VSXY |
| C62 | 4 | GTM, IBM, NABL, TDC |
| C63 | 4 | EHC, MO, PM, UVV |
| C64 | 4 | BGC, NWL, PSMT, TDS |
| C65 | 4 | IDXX, JBTM, MIDD, SOLV |
| C66 | 4 | ALNY, FTNT, NEU, NOW |
| C67 | 3 | CF, DOW, LYB |
| C68 | 3 | PTC, RXO, VYLR |
| C69 | 3 | CELH, EL, ELF |
| C70 | 3 | AMPH, AMRX, LGND |
| C71 | 3 | CE, CRUS, SWKS |
| C72 | 3 | DCH, VGNT, VIRT |
| C73 | 3 | MFP, NPK, OSIS |
| C74 | 3 | FUN, PRKS, WRBY |
| C75 | 3 | ADMA, COLL, ECPG |
| C76 | 3 | BFH, COF, SYF |
| C77 | 3 | GSHD, QNST, TRUP |
| C78 | 3 | CHYM, PLNT, SEZL |
| C79 | 3 | ACM, BILL, ENR |
| C80 | 3 | AMT, CCI, SBAC |
| C81 | 3 | ADIG, CTVA, HWC |
| C82 | 3 | AZTA, REZI, SONO |
| C83 | 3 | AMC, CNK, MSGK |
| C84 | 3 | PRGO, VTRS, WINA |
| C85 | 3 | APOG, NXRT, OPCH |
| C86 | 3 | DBD, DLB, GRMN |
| C87 | 3 | CTAS, SPSC, UNF |
| C88 | 3 | ASTH, DVA, STAA |
| C89 | 3 | CALM, CENT, CENTA |
| C90 | 3 | HRB, MMS, MNST |
| C91 | 3 | CHWY, FRPT, LW |
| C92 | 3 | GEN, MGM, ROL |
| C93 | 3 | AAPL, CCOI, MSFT |
| C94 | 3 | AGYS, PINS, TOST |
| C95 | 3 | AMSF, EIG, JBSS |
| C96 | 3 | NSP, SCI, SFM |
| C97 | 3 | AMZN, GOOG, GOOGL |
| C100 | 2 | CASY, MUSA |
| C101 | 2 | FMC, MAN |
| C102 | 2 | BTSG, EXEL |
| C103 | 2 | ACHC, EW |
| C104 | 2 | ALHC, ENVA |
| C105 | 2 | COCO, HAE |
| C106 | 2 | EBAY, GME |
| C107 | 2 | ANIP, VRSN |
| C108 | 2 | ETSY, MMI |
| C109 | 2 | CHEF, UNFI |
| C110 | 2 | RHI, SIGI |
| C111 | 2 | ADUS, SPNT |
| C112 | 2 | HUM, UNH |
| C113 | 2 | ACIW, NHC |
| C114 | 2 | HCI, MAT |
| C115 | 2 | EIX, PCG |
| C116 | 2 | HTO, POR |
| C117 | 2 | HAS, QDEL |
| C118 | 2 | DGX, LH |
| C119 | 2 | BA, XYL |
| C120 | 2 | DMC, EPC |
| C121 | 2 | LIN, RDNT |
| C122 | 2 | ASH, MTN |
| C123 | 2 | FLO, JJSF |
| C124 | 2 | BRC, SUPN |
| C125 | 2 | MBGL, TTEK |
| C126 | 2 | CBOE, CME |
| C127 | 2 | CZR, LTH |
| C128 | 2 | IART, SIG |
| C129 | 2 | F, GM |
| C130 | 2 | MWA, TPR |
| C131 | 2 | ADM, BG |
| C98 | 2 | CXW, GEO |
| C99 | 2 | HONA, OLED |
| C132 | 1 | GEF |
| C133 | 1 | MATX |
| C134 | 1 | SCHL |
| C135 | 1 | LNTH |
| C136 | 1 | WKC |
| C137 | 1 | SPHR |
| C138 | 1 | OGN |
| C139 | 1 | RSI |
| C140 | 1 | THRM |
| C141 | 1 | NSSC |
| C142 | 1 | CLH |
| C143 | 1 | LAUR |
| C144 | 1 | CORT |
| C145 | 1 | SABR |
| C146 | 1 | BHF |
| C147 | 1 | REX |
| C148 | 1 | SYNA |
| C149 | 1 | LQDA |
| C150 | 1 | MKTX |
| C151 | 1 | NYT |
| C152 | 1 | CBRL |
| C153 | 1 | WRLD |
| C154 | 1 | COKE |
| C155 | 1 | TTWO |
| C156 | 1 | ACAD |
| C157 | 1 | UNIT |
| C158 | 1 | GT |
| C159 | 1 | CART |
| C160 | 1 | FICO |
| C161 | 1 | PAG |
| C162 | 1 | LUMN |
| C163 | 1 | XPEL |
| C164 | 1 | HZN |
| C165 | 1 | TXNM |
| C166 | 1 | INSP |
| C167 | 1 | SKYD |
| C168 | 1 | ALKS |
| C169 | 1 | RCUS |
| C170 | 1 | BIIB |
| C171 | 1 | LFST |
| C172 | 1 | UTHR |
| C173 | 1 | SHEN |
| C174 | 1 | PRGS |
| C175 | 1 | TNDM |
| C176 | 1 | NAVI |
| C177 | 1 | CAR |
| C178 | 1 | PPC |
| C179 | 1 | SAFT |
| C180 | 1 | PPLI |
| C181 | 1 | SCHW |
| C182 | 1 | BAX |
| C183 | 1 | MPT |
| C184 | 1 | HPQ |
| C185 | 1 | PAYO |
| C186 | 1 | PDD |

### Lead / lag

A row means the leader's return at time t has Pearson correlation `strength` with the follower's return t+lag sessions later. The stored lag is the one with the largest absolute correlation among 1, 2, and 5. The search covers every ordered pair, so a value near 0.5 is a screen, not a result adjusted for the number of comparisons.

| leader | follower | lag | strength | n | window |
| --- | --- | --- | --- | --- | --- |
| PTC | OPCH | 1 | +0.91 | 59 | 60d_ending_2026-12-04 |
| RXO | OPCH | 1 | +0.82 | 59 | 60d_ending_2026-12-04 |
| EGBN | ADT | 5 | +0.81 | 55 | 60d_ending_2026-12-04 |
| ADT | VCYT | 5 | -0.81 | 55 | 60d_ending_2026-12-04 |
| ADT | ECPG | 5 | +0.80 | 55 | 60d_ending_2026-12-04 |
| OPCH | HAE | 2 | +0.79 | 58 | 60d_ending_2026-12-04 |
| PAG | EGBN | 5 | +0.79 | 55 | 60d_ending_2026-12-04 |
| VCYT | ADIG | 5 | +0.79 | 55 | 60d_ending_2026-12-04 |
| ADT | IDXX | 2 | +0.78 | 58 | 60d_ending_2026-12-04 |
| LIVN | VCYT | 1 | -0.78 | 59 | 60d_ending_2026-12-04 |
| IOSP | ECPG | 1 | -0.78 | 59 | 60d_ending_2026-12-04 |
| IOSP | VCYT | 1 | +0.78 | 59 | 60d_ending_2026-12-04 |
| EGBN | CROX | 5 | +0.77 | 55 | 60d_ending_2026-12-04 |
| ZWS | ADT | 1 | -0.76 | 59 | 60d_ending_2026-12-04 |
| JBSS | VCYT | 5 | +0.76 | 55 | 60d_ending_2026-12-04 |

## Forward returns and contributor reliability

A call counts when the absolute score is at least 0.20 and the next session has a market return. Alignment means the score and that next-session return have the same sign. Synthetic reports are excluded.

495526 score(s) have a forward return.

| ticker | contributor | day | cohort | provisional | score | fwd_1d | fwd_1d_date | fwd_5d | fwd_5d_date |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +2.03% | 2022-12-29 | +2.87% | 2023-01-05 |
| AAPL | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +2.83% | 2022-12-29 | -0.81% | 2023-01-05 |
| ABBV | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +0.20% | 2022-12-29 | +0.78% | 2023-01-05 |
| ABNB | rahiakil-grokbot | 2022-12-28 | main | False | +0.03 | +3.32% | 2022-12-29 | +6.33% | 2023-01-05 |
| ABT | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +2.30% | 2022-12-29 | +2.75% | 2023-01-05 |
| ACGL | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +0.81% | 2022-12-29 | +0.54% | 2023-01-05 |
| ACN | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +2.00% | 2022-12-29 | -0.05% | 2023-01-05 |
| ADBE | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +2.82% | 2022-12-29 | +0.03% | 2023-01-05 |
| ADI | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +2.31% | 2022-12-29 | -0.37% | 2023-01-05 |
| ADM | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | -0.53% | 2022-12-29 | -10.03% | 2023-01-05 |
| ADP | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +1.16% | 2022-12-29 | -1.77% | 2023-01-05 |
| ADSK | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +3.42% | 2022-12-29 | +0.09% | 2023-01-05 |
| AEE | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +0.70% | 2022-12-29 | -3.78% | 2023-01-05 |
| AEP | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +0.68% | 2022-12-29 | -1.66% | 2023-01-05 |
| AFL | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +0.85% | 2022-12-29 | +0.04% | 2023-01-05 |
| AIG | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +1.18% | 2022-12-29 | +0.99% | 2023-01-05 |
| AIZ | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +2.15% | 2022-12-29 | +1.77% | 2023-01-05 |
| AJG | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +1.18% | 2022-12-29 | -0.80% | 2023-01-05 |
| AKAM | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +1.44% | 2022-12-29 | +1.34% | 2023-01-05 |
| ALB | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +1.60% | 2022-12-29 | +2.14% | 2023-01-05 |
| ALGN | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +5.24% | 2022-12-29 | +9.05% | 2023-01-05 |
| ALL | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +0.73% | 2022-12-29 | +2.89% | 2023-01-05 |
| ALLE | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +2.32% | 2022-12-29 | +3.29% | 2023-01-05 |
| AMAT | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +3.09% | 2022-12-29 | +3.92% | 2023-01-05 |
| AMCR | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +0.92% | 2022-12-29 | +0.08% | 2023-01-05 |
| AMD | rahiakil-grokbot | 2022-12-28 | main | False | -0.07 | +3.60% | 2022-12-29 | -0.38% | 2023-01-05 |
| AME | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +1.45% | 2022-12-29 | -0.27% | 2023-01-05 |
| AMGN | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +0.67% | 2022-12-29 | +2.08% | 2023-01-05 |
| AMP | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +2.55% | 2022-12-29 | +1.38% | 2023-01-05 |
| AMT | rahiakil-grokbot | 2022-12-28 | main | False | +0.00 | +2.68% | 2022-12-29 | +0.97% | 2023-01-05 |

![Score against the next session](charts/forward_1d.png)

| contributor | cohort | provisional | calls | sign_aligned_1d | avg_fwd_1d | avg_score | hit_rate_1d |
| --- | --- | --- | --- | --- | --- | --- | --- |
| au-elena-fund | main | False | 5 | 3 | +0.64% | +0.47 | +60.00% |
| au-jordan-retail | main | False | 8 | 7 | +0.51% | +0.26 | +87.50% |
| au-leo-quant | main | False | 11 | 9 | +0.27% | +0.43 | +81.82% |
| au-marcus-fund | main | False | 9 | 7 | +1.12% | +0.32 | +77.78% |
| au-mira-retail | main | False | 5 | 4 | +1.63% | +0.51 | +80.00% |
| au-nina-advanced | main | False | 7 | 6 | +0.01% | +0.44 | +85.71% |
| au-owen-advanced | main | False | 4 | 2 | +0.36% | -0.08 | +50.00% |
| au-priya-quant | main | False | 10 | 7 | -0.42% | +0.46 | +70.00% |
| au-sam-regular | main | False | 6 | 6 | +1.02% | +0.23 | +100.00% |
| rahiakil-grokbot | main | False | 22890 | 1.171e+04 | +0.08% | +0.22 | +51.14% |

### Earlier main-branch reports

These rows are on main, are not flagged synthetic, and are kept separate from the nightly batch.

498592 usable main-branch sentiment rows. The first 40 are below. The rest stay in the graph.

| ticker | sector | contributor | day | score | session_return | fwd_1d | fwd_5d | provisional |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | Health Care | rahiakil-grokbot | 2022-12-28 | +0.00 | -0.98% | +2.03% | +2.87% | False |
| AAPL | Information Technology | rahiakil-grokbot | 2022-12-28 | +0.00 | -3.07% | +2.83% | -0.81% | False |
| ABBV | Health Care | rahiakil-grokbot | 2022-12-28 | +0.00 | -0.47% | +0.20% | +0.78% | False |
| ABNB | Consumer Discretionary | rahiakil-grokbot | 2022-12-28 | +0.03 | -1.20% | +3.32% | +6.33% | False |
| ABT | Health Care | rahiakil-grokbot | 2022-12-28 | +0.00 | -0.68% | +2.30% | +2.75% | False |
| ACGL | Financials | rahiakil-grokbot | 2022-12-28 | +0.00 | -1.60% | +0.81% | +0.54% | False |
| ACN | Information Technology | rahiakil-grokbot | 2022-12-28 | +0.00 | -0.83% | +2.00% | -0.05% | False |
| ADBE | Information Technology | rahiakil-grokbot | 2022-12-28 | +0.00 | -2.02% | +2.82% | +0.03% | False |
| ADI | Information Technology | rahiakil-grokbot | 2022-12-28 | +0.00 | -1.18% | +2.31% | -0.37% | False |
| ADM | Consumer Staples | rahiakil-grokbot | 2022-12-28 | +0.00 | -2.39% | -0.53% | -10.03% | False |
| ADP | Industrials | rahiakil-grokbot | 2022-12-28 | +0.00 | -1.32% | +1.16% | -1.77% | False |
| ADSK | Information Technology | rahiakil-grokbot | 2022-12-28 | +0.00 | -2.36% | +3.42% | +0.09% | False |
| AEE | Utilities | rahiakil-grokbot | 2022-12-28 | +0.00 | -1.00% | +0.70% | -3.78% | False |
| AEP | Utilities | rahiakil-grokbot | 2022-12-28 | +0.00 | -0.97% | +0.68% | -1.66% | False |
| AFL | Financials | rahiakil-grokbot | 2022-12-28 | +0.00 | -1.07% | +0.85% | +0.04% | False |
| AIG | Financials | rahiakil-grokbot | 2022-12-28 | +0.00 | -0.69% | +1.18% | +0.99% | False |
| AIZ | Financials | rahiakil-grokbot | 2022-12-28 | +0.00 | -0.49% | +2.15% | +1.77% | False |
| AJG | Financials | rahiakil-grokbot | 2022-12-28 | +0.00 | -0.70% | +1.18% | -0.80% | False |
| AKAM | Information Technology | rahiakil-grokbot | 2022-12-28 | +0.00 | +0.00% | +1.44% | +1.34% | False |
| ALB | Materials | rahiakil-grokbot | 2022-12-28 | +0.00 | -0.06% | +1.60% | +2.14% | False |
| ALGN | Health Care | rahiakil-grokbot | 2022-12-28 | +0.00 | -1.47% | +5.24% | +9.05% | False |
| ALL | Financials | rahiakil-grokbot | 2022-12-28 | +0.00 | -0.43% | +0.73% | +2.89% | False |
| ALLE | Industrials | rahiakil-grokbot | 2022-12-28 | +0.00 | -1.57% | +2.32% | +3.29% | False |
| AMAT | Information Technology | rahiakil-grokbot | 2022-12-28 | +0.00 | -1.16% | +3.09% | +3.92% | False |
| AMCR | Materials | rahiakil-grokbot | 2022-12-28 | +0.00 | -1.41% | +0.92% | +0.08% | False |
| AMD | Information Technology | rahiakil-grokbot | 2022-12-28 | -0.07 | -1.11% | +3.60% | -0.38% | False |
| AME | Industrials | rahiakil-grokbot | 2022-12-28 | +0.00 | -1.26% | +1.45% | -0.27% | False |
| AMGN | Health Care | rahiakil-grokbot | 2022-12-28 | +0.00 | -0.75% | +0.67% | +2.08% | False |
| AMP | Financials | rahiakil-grokbot | 2022-12-28 | +0.00 | -1.25% | +2.55% | +1.38% | False |
| AMT | Real Estate | rahiakil-grokbot | 2022-12-28 | +0.00 | -0.38% | +2.68% | +0.97% | False |
| AMZN | Consumer Discretionary | rahiakil-grokbot | 2022-12-28 | +0.07 | -1.47% | +2.88% | +1.59% | False |
| ANET | Information Technology | rahiakil-grokbot | 2022-12-28 | +0.00 | +0.26% | +2.27% | -8.12% | False |
| AON | Financials | rahiakil-grokbot | 2022-12-28 | +0.00 | -0.49% | +1.29% | +0.28% | False |
| AOS | Industrials | rahiakil-grokbot | 2022-12-28 | +0.00 | -1.56% | +1.57% | +4.60% | False |
| APA | Energy | rahiakil-grokbot | 2022-12-28 | +0.00 | -5.16% | +1.62% | -7.57% | False |
| APD | Materials | rahiakil-grokbot | 2022-12-28 | +0.00 | -0.82% | +0.57% | -2.02% | False |
| APH | Information Technology | rahiakil-grokbot | 2022-12-28 | +0.00 | -1.91% | +2.31% | +2.42% | False |
| APO | Financials | rahiakil-grokbot | 2022-12-28 | +0.00 | -1.40% | +1.68% | +0.69% | False |
| APP | Communication Services | rahiakil-grokbot | 2022-12-28 | +0.00 | +1.08% | +10.96% | +4.79% | False |
| APTV | Consumer Discretionary | rahiakil-grokbot | 2022-12-28 | +0.00 | -1.33% | +3.91% | +6.18% | False |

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
| close_mismatch | 18 |
| industry_unresolved | 26 |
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
| industry_unresolved | LYFT | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | MARA | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | MELI | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | MSTR | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | PDD | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | PINS | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |
| industry_unresolved | QQQ | No GICS sub-industry row. Sector was taken from the other available source. | https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv |

2539 further issue row(s) are in the graph and in `ingest_log.json`.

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
