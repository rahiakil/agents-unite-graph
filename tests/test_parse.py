from augraph.models import Issue
from augraph.parse import dedupe_reports, parse_report
from augraph.textutil import parse_exact_number


BATCH = """---
ticker: NVDA
date: 2026-11-20
github_username: ada
contributor_hash: abcdef
sentiment_score: -0.70
lexicon_score: -0.27
score_source: agent-review
harness: agents-unite-daily-batch
---

# Sentiment

Sentiment score: -0.70 (bearish)

A reported SEC look at accounting.

# Key Themes

- Accounting probe

# Sources

News headlines.

# Price Snapshot

| Field | Value |
|-------|-------|
| Close | 125.53 |
| Prev close | 145.98 |
| Change % | -14.01% |
| Volume | 626,373,200 |

# Notable Events

- legal / regulatory
"""

SOURCES = """{
  "ticker": "NVDA",
  "date": "2026-11-20",
  "sources": [
    {"type": "news", "url": "https://example.com/nvda", "title": "SEC probe of Nvidia accounting", "snippet": "Example", "sentiment": "bearish"}
  ]
}"""


def test_batch_report_parses_exact_prices():
    issues: list[Issue] = []
    report = parse_report(
        "data/2026-11-20/NVDA/report.ada.md",
        BATCH,
        source_ref="batch/2026-11-20-abc",
        source_kind="open_pr",
        provisional=True,
        pr_number=36,
        pr_url="https://github.com/rahiakil/agents-unite/pull/36",
        sources_text=SOURCES,
        issues=issues,
    )
    assert report is not None
    assert report.ticker == "NVDA"
    assert report.sentiment_score == -0.70
    assert report.lexicon_score == -0.27
    assert report.reported_close == 125.53
    assert report.reported_volume == 626373200
    assert abs(report.reported_change_pct + 0.1401) < 1e-9
    assert report.provisional is True
    assert report.cohort == "batch"
    assert report.pr_number == 36
    assert report.use_in_analysis is True
    assert report.sources[0].title.startswith("SEC probe")
    assert issues == []


def test_approximate_price_is_not_stored_as_exact():
    assert parse_exact_number("~$117") is None
    assert parse_exact_number("+14% (post Q3 print)") is None
    assert parse_exact_number("N/A") is None
    assert parse_exact_number("125.53") == 125.53


def test_demo_report_is_synthetic():
    text = """---
ticker: NVDA
date: 2026-06-05
contributor_hash: demo00000003
sentiment_score: 0.84
---

# Sentiment

Sentiment score: 0.84

# Key Themes

- Demo

# Sources

See sources.

# Price Snapshot

| Field | Value |
|-------|-------|
| Last close | $100.00 |

# Notable Events

- none

> Demo data. This report is illustrative sample content.
"""
    issues: list[Issue] = []
    report = parse_report(
        "data/2026-06-05/NVDA/report.md",
        text,
        source_ref="main",
        source_kind="main",
        provisional=False,
        pr_number=None,
        pr_url=None,
        sources_text=None,
        issues=issues,
    )
    assert report is not None
    assert report.synthetic is True
    assert report.use_in_analysis is False
    assert report.cohort == "main"
    assert any(issue.kind == "missing_sources" for issue in issues)


def test_dedupe_prefers_main_for_the_same_body():
    issues: list[Issue] = []
    main = parse_report(
        "data/2026-11-20/NVDA/report.ada.md",
        BATCH,
        source_ref="main",
        source_kind="main",
        provisional=False,
        pr_number=None,
        pr_url=None,
        sources_text=SOURCES,
        issues=issues,
    )
    copy = parse_report(
        "data/2026-11-20/NVDA/report.ada.md",
        BATCH,
        source_ref="batch/2026-11-20-abc",
        source_kind="open_pr",
        provisional=True,
        pr_number=36,
        pr_url="https://example.com/36",
        sources_text=SOURCES,
        issues=[],
    )
    kept = dedupe_reports([copy, main], issues)
    assert len(kept) == 1
    assert kept[0].source_kind == "main"
    assert any(issue.kind == "duplicate_report" for issue in issues)
