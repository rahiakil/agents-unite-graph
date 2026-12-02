from datetime import date, timedelta

import ladybug as lb
import pandas as pd

from augraph.analyze import (
    attach_forward_returns,
    bar_price,
    build_relationships,
    forward_from,
    load_prices,
    session_return,
)
from augraph.cypher import run_query
from augraph.graph import load_reports
from augraph.models import Bar, Classification, Issue
from augraph.parse import parse_report
from augraph.schema import apply_schema, statements
from augraph.paths import schema_path


def _days(start: date, count: int) -> list[date]:
    found: list[date] = []
    cursor = start
    while len(found) < count:
        if cursor.weekday() < 5:
            found.append(cursor)
        cursor += timedelta(days=1)
    return found


def _report(symbol: str, score: float, title: str, url: str, day: str = "2026-11-20") -> str:
    return f"""---
ticker: {symbol}
date: {day}
github_username: ada
sentiment_score: {score}
lexicon_score: {score}
score_source: agent-review
---

# Sentiment

Sentiment score: {score}

Fixture rationale.

# Key Themes

- Fixture

# Sources

Fixture sources.

# Price Snapshot

| Field | Value |
|-------|-------|
| Close | 110.00 |
| Prev close | 100.00 |
| Change % | +10.00% |
| Volume | 1000 |

# Notable Events

- none
"""


def _sources(symbol: str, title: str, url: str) -> str:
    return (
        '{"ticker":"%s","date":"2026-11-20","sources":[{"type":"news","url":"%s","title":"%s","snippet":"","sentiment":"neutral"}]}'
        % (symbol, url, title)
    )


def test_schema_declares_the_study_edges():
    text = schema_path().read_text(encoding="utf-8")
    for label in [
        "Ticker",
        "Sector",
        "Industry",
        "Day",
        "Source",
        "Contributor",
        "Theme",
        "IN_SECTOR",
        "MENTIONED_IN",
        "CO_MENTIONED",
        "HAS_SENTIMENT",
        "CORRELATED_WITH",
        "LEADS",
        "EXPOSED_TO_THEME",
    ]:
        assert label in text
    assert len(statements(text)) > 10


def test_forward_return_skips_the_same_session():
    days = [date(2026, 11, 18), date(2026, 11, 19), date(2026, 11, 20), date(2026, 11, 23)]
    closes = [100, 100, 110, 121]
    bars = [
        Bar("NVDA", day, close, close, close, close, close, 1, "fixture")
        for day, close in zip(days, closes)
    ]
    assert abs(session_return(bars, date(2026, 11, 20)) - 0.10) < 1e-9
    fwd = forward_from(bars, date(2026, 11, 20), 1)
    assert fwd is not None
    assert abs(fwd[0] - 0.10) < 1e-9
    assert fwd[1] == date(2026, 11, 23)
    assert forward_from(bars, date(2026, 11, 20), 5) is None
    assert bar_price(bars[0]) == 100


def test_ingest_and_sample_query():
    days = _days(date(2026, 8, 3), 90)
    session = date(2026, 11, 20)
    assert session in days
    assert days.index(session) + 5 < len(days)

    issues: list[Issue] = []
    nvda = parse_report(
        "data/2026-11-20/NVDA/report.ada.md",
        _report("NVDA", -0.40, "", ""),
        source_ref="batch/2026-11-20-test",
        source_kind="open_pr",
        provisional=True,
        pr_number=36,
        pr_url="https://github.com/rahiakil/agents-unite/pull/36",
        sources_text=_sources("NVDA", "SEC probe pauses AI data center spending", "https://example.com/shared"),
        issues=issues,
    )
    amd = parse_report(
        "data/2026-11-20/AMD/report.ada.md",
        _report("AMD", 0.50, "", ""),
        source_ref="batch/2026-11-20-test",
        source_kind="open_pr",
        provisional=True,
        pr_number=36,
        pr_url="https://github.com/rahiakil/agents-unite/pull/36",
        sources_text=_sources("AMD", "Chip note mentions $NVDA", "https://example.com/shared"),
        issues=issues,
    )
    demo = parse_report(
        "data/2026-06-05/NVDA/report.md",
        """---
ticker: NVDA
date: 2026-06-05
contributor_hash: demo0001
sentiment_score: 0.84
---

# Sentiment

Sentiment score: 0.84

Demo data. This report is illustrative sample content.

# Key Themes

- Demo

# Sources

Demo.

# Price Snapshot

| Field | Value |
|-------|-------|
| Close | 100.00 |

# Notable Events

- none
""",
        source_ref="main",
        source_kind="main",
        provisional=False,
        pr_number=None,
        pr_url=None,
        sources_text=_sources("NVDA", "Demo headline", "https://example.com/demo"),
        issues=issues,
    )
    assert nvda and amd and demo and demo.synthetic

    classifications = {
        "NVDA": Classification("NVDA", "NVIDIA Corporation", "NASDAQ", "Technology", "Semiconductors", "fixture", "fixture", ["nvidia"]),
        "AMD": Classification("AMD", "Advanced Micro Devices", "NASDAQ", "Technology", "Semiconductors", "fixture", "fixture", []),
    }
    bars: list[Bar] = []
    for index, day in enumerate(days):
        close = 100 + index + (8 if index % 4 == 0 else 0)
        if day == session:
            close = 110
        if day == days[days.index(session) + 1]:
            close = 121
        if day == days[days.index(session) + 5]:
            close = 165
        for symbol, scale in (("NVDA", 1.0), ("AMD", 2.0)):
            px = close * scale
            bars.append(Bar(symbol, day, px, px, px, px, px, 1000 + index, "fixture"))

    db = lb.Database(":memory:")
    conn = lb.Connection(db)
    apply_schema(conn)
    load_reports(conn, [nvda, amd, demo], classifications, issues)
    load_prices(conn, bars, {"NVDA", "AMD"})
    attach_forward_returns(conn, bars, issues)
    summary = build_relationships(conn, bars)
    assert summary.window

    stored = conn.execute(
        "MATCH (r:Report {ticker: 'NVDA'}) RETURN r.rationale AS rationale LIMIT 1"
    ).get_as_df()
    value = stored.iloc[0]["rationale"]
    assert value in (None, "") or (isinstance(value, float) and pd.isna(value))

    sample = run_query(conn, "sample_ticker_sentiment.cypher")
    assert list(sample["ticker"]) == ["NVDA"]
    assert float(sample.iloc[0]["score"]) == -0.40
    assert abs(float(sample.iloc[0]["fwd_1d"]) - (121 / 110 - 1)) < 1e-9

    flags = run_query(conn, "main_reports.cypher")
    assert flags.empty

    themes = conn.execute(
        """
        MATCH (t:Ticker {symbol: 'NVDA'})-[e:EXPOSED_TO_THEME]->(th:Theme)
        WHERE e.day = date('2026-11-20')
        RETURN th.name AS theme
        ORDER BY theme
        """
    ).get_as_df()
    assert set(themes["theme"]) >= {"ai_capex", "regulation"}

    shared = conn.execute(
        """
        MATCH (a:Ticker {symbol: 'AMD'})-[m:CO_MENTIONED]->(b:Ticker {symbol: 'NVDA'})
        RETURN m.evidence AS evidence
        """
    ).get_as_df()
    assert set(shared["evidence"]) >= {"shared_url", "text"}

    sector = conn.execute(
        """
        MATCH (t:Ticker {symbol: 'NVDA'})-[:IN_SECTOR]->(s:Sector)
        RETURN s.name AS sector
        """
    ).get_as_df()
    assert list(sector["sector"]) == ["Technology"]

    corr = conn.execute(
        """
        MATCH (a:Ticker)-[c:CORRELATED_WITH]->(b:Ticker)
        WHERE a.symbol = 'AMD' AND b.symbol = 'NVDA'
        RETURN c.rho AS rho
        """
    ).get_as_df()
    assert not corr.empty
    assert float(corr.iloc[0]["rho"]) > 0.9
