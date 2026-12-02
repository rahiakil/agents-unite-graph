"""Correctness of the indexed mention scan, and a fast scale smoke test."""

import time
from datetime import date, timedelta

import numpy as np

from augraph.analyze import _pairwise_corr, _pearson
from augraph.comention import MentionIndex, company_aliases, text_mentions
from augraph.report import propagation_table


def test_mention_index_matches_the_per_ticker_scan():
    names = {
        "NVDA": "NVIDIA Corporation",
        "TGT": "Target Corporation",
        "BAC": "Bank of America Corporation",
        "BRK.B": "Berkshire Hathaway Inc",
        "BRK": "Brookline Bancorp",
        "ALL": "Allstate Corporation",
        "A": "Agilent Technologies",
        "AA": "Alcoa Corporation",
        "COST": "Costco Wholesale Corporation",
        "LOW": "Lowe's Companies",
    }
    symbols = list(names)
    alias_map = {symbol: company_aliases(name) for symbol, name in names.items()}
    index = MentionIndex(alias_map)
    texts = [
        "ALL the analysts agree",
        "Watch $ALL into the print",
        "(ALL) is on the list",
        "(all) is on the list",
        "$all moved",
        "Target the gains",
        "Nvidia raises data center spending",
        "Bank of America raised guidance",
        "the bank said little",
        "BRK.B reported a gain",
        "$BRK.B and $BRK both traded",
        "(BRK.B) was mentioned",
        "COST of goods sold",
        "$COST rallied",
        "A reported earnings",
        "$A reported earnings",
        "(A) reported earnings",
        "See $NVDA and (AA) after the print",
        "",
    ]
    for text in texts:
        brute = {symbol for symbol in symbols if text_mentions(text, symbol, alias_map[symbol])}
        assert index.find(text) == brute, text


def test_pairwise_correlation_matches_the_row_loop():
    rng = np.random.default_rng(7)
    data = rng.normal(size=(7, 45))
    data[0, 4] = np.nan
    data[3, 10:16] = np.nan
    data[5, :] = 1.0
    rho, counts = _pairwise_corr(data)
    for i in range(data.shape[0]):
        for j in range(i + 1, data.shape[0]):
            value, n_obs = _pearson(data[i], data[j])
            assert int(counts[i, j]) == n_obs
            if value is None:
                assert np.isnan(rho[i, j])
            else:
                assert abs(float(rho[i, j]) - value) < 1e-8


def test_theme_propagation_counts_ticker_products():
    rows = []
    for ticker in ("AAA", "BBB"):
        rows.append({"sector": "Tech", "theme": "Rates", "day": date(2026, 11, 18), "ticker": ticker})
    for ticker in ("CCC", "DDD", "EEE"):
        rows.append({"sector": "Health", "theme": "Rates", "day": date(2026, 11, 20), "ticker": ticker})
    rows.append({"sector": "Tech", "theme": "Rates", "day": date(2026, 11, 20), "ticker": "FFF"})
    import pandas as pd

    table = propagation_table(pd.DataFrame(rows))
    hit = table[
        (table["from_sector"] == "Tech")
        & (table["to_sector"] == "Health")
        & (table["first_day"] == date(2026, 11, 18))
        & (table["later_day"] == date(2026, 11, 20))
    ]
    assert len(hit) == 1
    assert int(hit.iloc[0]["ticker_pairs"]) == 6
    same_day = table[table["first_day"] == table["later_day"]]
    assert same_day.empty


def test_chunked_copy_loads_large_tables(tmp_path):
    import ladybug as lb

    from augraph.bulk import copy_frame
    from augraph.schema import apply_schema

    db = lb.Database(str(tmp_path / "chunk_test"))
    conn = lb.Connection(db)
    apply_schema(conn)
    conn.execute("BEGIN TRANSACTION")
    rows = 75_000
    import pandas as pd

    frame = pd.DataFrame({
        "report_id": [f"r{i:06d}" for i in range(rows)],
        "path": [f"data/2026-11-20/T{i%100:03d}/report.md" for i in range(rows)],
        "ticker": [f"T{i%100:03d}" for i in range(rows)],
        "session_date": [date(2026, 11, 20)] * rows,
        "username": ["alice"] * rows,
        "sentiment_score": [0.5] * rows,
        "lexicon_score": [0.3] * rows,
        "score_source": ["test"] * rows,
        "rationale": ["Test rationale"] * rows,
        "reported_close": [100.0] * rows,
        "reported_prev_close": [99.0] * rows,
        "reported_change_pct": [0.01] * rows,
        "reported_volume": [1000] * rows,
        "harness": [None] * rows,
        "method": [None] * rows,
        "collected_at": [None] * rows,
        "source_ref": ["main"] * rows,
        "source_kind": ["main"] * rows,
        "provisional": [False] * rows,
        "synthetic": [False] * rows,
        "synthetic_reason": [None] * rows,
        "pr_number": [None] * rows,
        "pr_url": [None] * rows,
        "cohort": ["main"] * rows,
        "use_in_analysis": [True] * rows,
        "session_return": [None] * rows,
        "fwd_1d": [None] * rows,
        "fwd_5d": [None] * rows,
        "fwd_1d_date": [None] * rows,
        "fwd_5d_date": [None] * rows,
    })
    copy_frame(conn, "Report", frame, chunk=50_000)
    conn.execute("COMMIT")
    result = conn.execute("MATCH (r:Report) RETURN count(r) AS n").get_as_df()
    assert int(result.iloc[0]["n"]) == rows


def test_sanitize_handles_bad_report_data(tmp_path):
    import ladybug as lb
    import numpy as np

    from augraph.bulk import copy_frame
    from augraph.graph import _sanitize_report_frame
    from augraph.schema import apply_schema

    import pandas as pd

    # Create a frame with problematic data
    frame = pd.DataFrame({
        "report_id": ["r001", "r002", "r002", "r003", "r004"],  # r002 is duplicate
        "path": ["a.md", "b.md", "b.md", "c.md", "d.md"],
        "ticker": ["AAA", "BBB", "BBB", "CCC", "DDD"],
        "session_date": [date(2026, 11, 20)] * 5,
        "username": ["alice"] * 5,
        "sentiment_score": [0.5, np.nan, 0.3, np.inf, -np.inf],  # NaN and inf
        "lexicon_score": [0.3] * 5,
        "score_source": ["test"] * 5,
        "rationale": ["OK", None, "", "Also OK", "Fine"] * 1,
        "reported_close": [100.0, 101.0, 102.0, np.nan, 104.0],  # NaN
        "reported_prev_close": [99.0] * 5,
        "reported_change_pct": [0.01] * 5,
        "reported_volume": [1000] * 5,
        "harness": [None] * 5,
        "method": [None] * 5,
        "collected_at": [None] * 5,
        "source_ref": ["main"] * 5,
        "source_kind": ["main"] * 5,
        "provisional": [False] * 5,
        "synthetic": [False] * 5,
        "synthetic_reason": [None] * 5,
        "pr_number": [None] * 5,
        "pr_url": [None] * 5,
        "cohort": ["main"] * 5,
        "use_in_analysis": [True] * 5,
        "session_return": [None] * 5,
        "fwd_1d": [None] * 5,
        "fwd_5d": [None] * 5,
        "fwd_1d_date": [None] * 5,
        "fwd_5d_date": [None] * 5,
    })
    
    # Sanitize the frame
    clean_frame = _sanitize_report_frame(frame)
    
    # Should remove duplicate r002 (keeps first)
    assert len(clean_frame) == 4
    assert list(clean_frame["report_id"]) == ["r001", "r002", "r003", "r004"]
    
    # Reset index after deduplication
    clean_frame = clean_frame.reset_index(drop=True)
    
    # Should replace inf with NaN (LadybugDB handles NaN fine)
    # Original indices: 0=0.5, 1=NaN, 2=0.3(dup), 3=inf, 4=-inf
    # After dedup: 0=0.5, 1=NaN, 2=inf, 3=-inf
    assert clean_frame["sentiment_score"].iloc[0] == 0.5
    assert pd.isna(clean_frame["sentiment_score"].iloc[1])  # was NaN, stays NaN
    assert pd.isna(clean_frame["sentiment_score"].iloc[2])  # was inf, now NaN
    assert pd.isna(clean_frame["sentiment_score"].iloc[3])  # was -inf, now NaN
    assert pd.isna(clean_frame["reported_close"].iloc[2])  # was NaN, stays NaN
    
    # Can load into database
    db = lb.Database(str(tmp_path / "sanitize_test"))
    conn = lb.Connection(db)
    apply_schema(conn)
    conn.execute("BEGIN TRANSACTION")
    copy_frame(conn, "Report", clean_frame)
    conn.execute("COMMIT")
    result = conn.execute("MATCH (r:Report) RETURN count(r) AS n").get_as_df()
    assert int(result.iloc[0]["n"]) == 4


def test_graph_load_stays_fast_for_a_wide_ledger(tmp_path):
    import ladybug as lb

    from augraph.analyze import attach_forward_returns, build_relationships, load_prices
    from augraph.graph import load_reports
    from augraph.models import Bar, Classification, Issue, ReportDoc, SourceDoc
    from augraph.schema import apply_schema

    tickers = [f"T{i:03d}" for i in range(300)]
    tickers[0] = "NVDA"
    tickers[1] = "AMD"
    start = date(2026, 8, 3)
    sessions = []
    cursor = start
    while len(sessions) < 70:
        if cursor.weekday() < 5:
            sessions.append(cursor)
        cursor += timedelta(days=1)
    day = sessions[40]
    reports = []
    for index, ticker in enumerate(tickers):
        title = "Session note"
        url = f"https://example.com/{ticker}"
        if ticker == "AMD":
            title = "Chip note mentions $NVDA"
            url = "https://example.com/shared"
        elif ticker == "NVDA":
            title = "SEC probe pauses AI data center spending"
            url = "https://example.com/shared"
        sources = [
            SourceDoc(url, title, "", "news", "neutral"),
            *[
                SourceDoc(f"https://example.com/{ticker}/{nth}", "Filing index", "", "other", None)
                for nth in range(5)
            ],
        ]
        reports.append(
            ReportDoc(
                report_id=f"r{index:04d}",
                path=f"data/2026-11-20/{ticker}/report.md",
                ticker=ticker,
                session_date=day,
                username="ada",
                sentiment_score=-0.2 if ticker != "NVDA" else -0.4,
                lexicon_score=-0.1,
                score_source="agent-review",
                rationale="Fixture",
                reported_close=100.0,
                reported_prev_close=99.0,
                reported_change_pct=0.01,
                reported_volume=1000,
                harness=None,
                method=None,
                collected_at=None,
                source_ref="main",
                source_kind="main",
                provisional=False,
                synthetic=False,
                synthetic_reason=None,
                pr_number=None,
                pr_url=None,
                cohort="main",
                use_in_analysis=True,
                content_hash=f"h{index:04d}",
                sources=sources,
            )
        )
    classifications = {
        "NVDA": Classification("NVDA", "NVIDIA Corporation", "NASDAQ", "Technology", "Semiconductors", "fixture", "fixture", ["nvidia"]),
        "AMD": Classification("AMD", "Advanced Micro Devices", "NASDAQ", "Technology", "Semiconductors", "fixture", "fixture", []),
    }
    bars = []
    for offset, session in enumerate(sessions):
        for ticker in tickers:
            close = 100 + offset + (3 if ticker == "NVDA" else 0)
            bars.append(Bar(ticker, session, close, close, close, close, close, 1000, "fixture"))

    issues: list[Issue] = []
    db = lb.Database(str(tmp_path / "graph"))
    conn = lb.Connection(db)
    apply_schema(conn)
    started = time.perf_counter()
    load_reports(conn, reports, classifications, issues)
    load_prices(conn, bars, set(tickers))
    attach_forward_returns(conn, bars, issues)
    summary = build_relationships(conn, bars)
    elapsed = time.perf_counter() - started
    assert elapsed < 30, elapsed
    assert summary.window
    assert summary.median_rho is not None
    count = conn.execute("MATCH (r:Report) RETURN count(r) AS n").get_as_df()
    assert int(count.iloc[0]["n"]) == len(reports)
    shared = conn.execute(
        """
        MATCH (a:Ticker {symbol: 'AMD'})-[m:CO_MENTIONED]->(b:Ticker {symbol: 'NVDA'})
        RETURN m.evidence AS evidence
        """
    ).get_as_df()
    assert set(shared["evidence"]) >= {"shared_url", "text"}
    themes = conn.execute(
        """
        MATCH (t:Ticker {symbol: 'NVDA'})-[e:EXPOSED_TO_THEME]->(th:Theme)
        RETURN th.name AS theme
        """
    ).get_as_df()
    assert set(themes["theme"]) >= {"ai_capex", "regulation"}
