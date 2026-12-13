// LadybugDB schema for the Agents Unite market graph.
// Ladybug is the embedded successor of Kuzu. Node tables need a primary key.
// Relationship tables are many-to-many unless MANY_ONE is set.
// Each run rebuilds an empty database and then runs these statements.

CREATE NODE TABLE Ticker(
    symbol STRING PRIMARY KEY,
    name STRING,
    exchange STRING,
    asset_type STRING,
    in_ledger BOOL
);

CREATE NODE TABLE Sector(
    name STRING PRIMARY KEY
);

CREATE NODE TABLE Industry(
    name STRING PRIMARY KEY
);

CREATE NODE TABLE Day(
    session_date DATE PRIMARY KEY
);

CREATE NODE TABLE Contributor(
    username STRING PRIMARY KEY
);

CREATE NODE TABLE Source(
    source_id STRING PRIMARY KEY,
    url STRING,
    title STRING,
    source_type STRING,
    item_sentiment STRING
);

CREATE NODE TABLE Theme(
    name STRING PRIMARY KEY,
    label STRING,
    description STRING
);

CREATE NODE TABLE Report(
    report_id STRING PRIMARY KEY,
    path STRING,
    ticker STRING,
    session_date DATE,
    username STRING,
    sentiment_score DOUBLE,
    lexicon_score DOUBLE,
    score_source STRING,
    rationale STRING,
    reported_close DOUBLE,
    reported_prev_close DOUBLE,
    reported_change_pct DOUBLE,
    reported_volume INT64,
    harness STRING,
    method STRING,
    collected_at STRING,
    source_ref STRING,
    source_kind STRING,
    provisional BOOL,
    synthetic BOOL,
    synthetic_reason STRING,
    pr_number INT64,
    pr_url STRING,
    cohort STRING,
    use_in_analysis BOOL,
    source_class STRING,
    license STRING,
    retrieval_date STRING,
    row_hash STRING,
    provenance_url STRING,
    session_return DOUBLE,
    fwd_1d DOUBLE,
    fwd_5d DOUBLE,
    fwd_1d_date DATE,
    fwd_5d_date DATE
);

CREATE NODE TABLE Cluster(
    cluster_id STRING PRIMARY KEY,
    window STRING,
    method STRING,
    threshold DOUBLE,
    size INT64
);

CREATE NODE TABLE IngestIssue(
    issue_id STRING PRIMARY KEY,
    kind STRING,
    target STRING,
    message STRING,
    source STRING
);

CREATE REL TABLE IN_SECTOR(FROM Ticker TO Sector, source STRING, MANY_ONE);
CREATE REL TABLE IN_INDUSTRY(FROM Ticker TO Industry, source STRING, MANY_ONE);
CREATE REL TABLE PART_OF(FROM Industry TO Sector, MANY_ONE);
CREATE REL TABLE ABOUT(FROM Report TO Ticker, MANY_ONE);
CREATE REL TABLE ON_DAY(FROM Report TO Day, MANY_ONE);
CREATE REL TABLE WROTE(FROM Contributor TO Report);
CREATE REL TABLE HAS_SENTIMENT(
    FROM Contributor TO Ticker,
    report_id STRING,
    day DATE,
    score DOUBLE,
    lexicon_score DOUBLE,
    score_source STRING,
    provisional BOOL,
    synthetic BOOL,
    use_in_analysis BOOL,
    source_kind STRING,
    source_ref STRING,
    cohort STRING,
    source_class STRING,
    license STRING,
    retrieval_date STRING,
    row_hash STRING,
    provenance_url STRING
);
CREATE REL TABLE MENTIONED_IN(
    FROM Ticker TO Source,
    report_id STRING,
    day DATE,
    source_type STRING,
    item_sentiment STRING,
    provisional BOOL,
    synthetic BOOL
);
CREATE REL TABLE CO_MENTIONED(
    FROM Ticker TO Ticker,
    day DATE,
    evidence STRING,
    detail STRING,
    directed BOOL
);
CREATE REL TABLE EXPOSED_TO_THEME(
    FROM Ticker TO Theme,
    day DATE,
    weight INT64,
    examples STRING,
    provisional BOOL,
    synthetic BOOL
);
CREATE REL TABLE TRADED(
    FROM Ticker TO Day,
    open DOUBLE,
    high DOUBLE,
    low DOUBLE,
    close DOUBLE,
    adj_close DOUBLE,
    volume INT64,
    source STRING
);
CREATE REL TABLE CORRELATED_WITH(
    FROM Ticker TO Ticker,
    window STRING,
    rho DOUBLE,
    n INT64,
    method STRING
);
CREATE REL TABLE LEADS(
    FROM Ticker TO Ticker,
    lag INT64,
    strength DOUBLE,
    n INT64,
    window STRING,
    method STRING
);
CREATE REL TABLE IN_CLUSTER(FROM Ticker TO Cluster, window STRING);
