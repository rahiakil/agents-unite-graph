"""Test reading ledger in both old and new formats, and mixed scenarios."""

import json
import os
import subprocess
from pathlib import Path

from augraph.ledger import LedgerRef, _read_reports, load_local
from augraph.models import Issue


def _run_git(repo: Path, *args: str) -> None:
    env = os.environ.copy()
    env["GIT_AUTHOR_NAME"] = "Test"
    env["GIT_AUTHOR_EMAIL"] = "test@example.com"
    env["GIT_COMMITTER_NAME"] = "Test"
    env["GIT_COMMITTER_EMAIL"] = "test@example.com"
    subprocess.run(["git", *args], cwd=repo, check=True, env=env, capture_output=True)


def _write_old_format(repo: Path, date: str, ticker: str, user: str, score: float) -> None:
    """Write a report in old format: data/DATE/TICKER/report.<user>.md + sources.<user>.json"""
    folder = repo / "data" / date / ticker
    folder.mkdir(parents=True, exist_ok=True)
    
    (folder / f"report.{user}.md").write_text(
        f"""---
ticker: {ticker}
date: {date}
github_username: {user}
sentiment_score: {score}
---

# Sentiment

Sentiment score: {score}

Old format test report for {ticker} on {date}.

# Price Snapshot

| Field | Value |
|-------|-------|
| Close | 100.00 |
""",
        encoding="utf-8",
    )
    
    (folder / f"sources.{user}.json").write_text(
        json.dumps({
            "ticker": ticker,
            "date": date,
            "sources": [
                {
                    "type": "news",
                    "url": f"https://example.com/{ticker}",
                    "title": "Test Source",
                    "snippet": "Old format source",
                    "sentiment": "neutral"
                }
            ]
        }),
        encoding="utf-8",
    )


def _write_new_format(repo: Path, ticker: str, records: list[dict]) -> None:
    """Write reports in new format: data/TICKER/YEAR.jsonl"""
    folder = repo / "data" / ticker
    folder.mkdir(parents=True, exist_ok=True)
    
    # Group by year
    by_year: dict[str, list[dict]] = {}
    for rec in records:
        year = rec["date"][:4]
        by_year.setdefault(year, []).append(rec)
    
    for year, year_records in by_year.items():
        jsonl_path = folder / f"{year}.jsonl"
        with jsonl_path.open("w", encoding="utf-8") as f:
            for rec in sorted(year_records, key=lambda r: (r["date"], r["user"])):
                f.write(json.dumps(rec, separators=(",", ":"), ensure_ascii=False) + "\n")


def test_read_new_format_only(tmp_path):
    """Test reading only JSONL format."""
    repo = tmp_path / "ledger"
    repo.mkdir()
    _run_git(repo, "init", "-b", "main")
    
    # Write new format data
    _write_new_format(repo, "NVDA", [
        {
            "date": "2026-11-20",
            "ticker": "NVDA",
            "user": "alice",
            "report_md": """---
ticker: NVDA
date: 2026-11-20
github_username: alice
sentiment_score: 0.5
---

# Sentiment

Positive outlook.

# Price Snapshot

| Field | Value |
|-------|-------|
| Close | 150.00 |
""",
            "sources": [{"type": "news", "url": "https://example.com/nvda1", "title": "News", "snippet": "", "sentiment": "positive"}],
            "sentiment_score": 0.5,
            "inbox_path": "data/2026-11-20/NVDA/report.alice.md"
        },
        {
            "date": "2026-11-21",
            "ticker": "NVDA",
            "user": "bob",
            "report_md": """---
ticker: NVDA
date: 2026-11-21
github_username: bob
sentiment_score: -0.3
---

# Sentiment

Negative outlook.

# Price Snapshot

| Field | Value |
|-------|-------|
| Close | 145.00 |
""",
            "sources": [{"type": "news", "url": "https://example.com/nvda2", "title": "News", "snippet": "", "sentiment": "negative"}],
            "sentiment_score": -0.3,
            "inbox_path": "data/2026-11-21/NVDA/report.bob.md"
        }
    ])
    
    _run_git(repo, "add", ".")
    _run_git(repo, "commit", "-m", "Add JSONL data")
    
    issues: list[Issue] = []
    refs = [LedgerRef("main", "main", False, None, None, None)]
    reports = _read_reports(repo, refs, issues)
    
    assert len(reports) == 2
    assert {r.username for r in reports} == {"alice", "bob"}
    assert {r.ticker for r in reports} == {"NVDA"}
    assert all(r.sentiment_score is not None for r in reports)
    assert len([i for i in issues if i.kind not in ("missing_sources",)]) == 0


def test_read_old_format_only(tmp_path):
    """Test reading only markdown format."""
    repo = tmp_path / "ledger"
    repo.mkdir()
    _run_git(repo, "init", "-b", "main")
    
    # Write old format data
    _write_old_format(repo, "2026-11-20", "AMD", "charlie", 0.4)
    _write_old_format(repo, "2026-11-21", "AMD", "dana", -0.2)
    
    _run_git(repo, "add", ".")
    _run_git(repo, "commit", "-m", "Add markdown data")
    
    issues: list[Issue] = []
    refs = [LedgerRef("main", "main", False, None, None, None)]
    reports = _read_reports(repo, refs, issues)
    
    assert len(reports) == 2
    assert {r.username for r in reports} == {"charlie", "dana"}
    assert {r.ticker for r in reports} == {"AMD"}
    assert all(r.sentiment_score is not None for r in reports)


def test_read_mixed_format_no_duplicates(tmp_path):
    """Test reading both formats together, ensuring no duplicates."""
    repo = tmp_path / "ledger"
    repo.mkdir()
    _run_git(repo, "init", "-b", "main")
    
    # Write JSONL for older reports (compacted)
    _write_new_format(repo, "TSLA", [
        {
            "date": "2026-11-15",
            "ticker": "TSLA",
            "user": "eve",
            "report_md": """---
ticker: TSLA
date: 2026-11-15
github_username: eve
sentiment_score: 0.6
---

# Sentiment

Compacted report.

# Price Snapshot

| Field | Value |
|-------|-------|
| Close | 250.00 |
""",
            "sources": [{"type": "news", "url": "https://example.com/tsla1", "title": "News", "snippet": "", "sentiment": "positive"}],
            "sentiment_score": 0.6,
            "inbox_path": "data/2026-11-15/TSLA/report.eve.md"
        }
    ])
    
    # Write markdown for newer reports (inbox)
    _write_old_format(repo, "2026-11-22", "TSLA", "frank", 0.3)
    
    _run_git(repo, "add", ".")
    _run_git(repo, "commit", "-m", "Add mixed data")
    
    issues: list[Issue] = []
    refs = [LedgerRef("main", "main", False, None, None, None)]
    reports = _read_reports(repo, refs, issues)
    
    assert len(reports) == 2
    assert {r.username for r in reports} == {"eve", "frank"}
    assert {r.ticker for r in reports} == {"TSLA"}
    
    # Check dates are different (no duplicate)
    dates = {r.session_date.isoformat() for r in reports}
    assert dates == {"2026-11-15", "2026-11-22"}


def test_read_mixed_format_same_report_prefers_jsonl(tmp_path):
    """Test that when same report exists in both formats, JSONL is preferred."""
    repo = tmp_path / "ledger"
    repo.mkdir()
    _run_git(repo, "init", "-b", "main")
    
    # Same report in both formats
    date, ticker, user = "2026-11-20", "MSFT", "grace"
    
    # Use identical report content for both formats
    report_content = """---
ticker: MSFT
date: 2026-11-20
github_username: grace
sentiment_score: 0.7
---

# Sentiment

Sentiment score: 0.7

Same report content in both formats.

# Price Snapshot

| Field | Value |
|-------|-------|
| Close | 400.00 |
"""
    
    # Write JSONL version
    _write_new_format(repo, ticker, [
        {
            "date": date,
            "ticker": ticker,
            "user": user,
            "report_md": report_content,
            "sources": [{"type": "news", "url": "https://example.com/msft", "title": "News", "snippet": "", "sentiment": "positive"}],
            "sentiment_score": 0.7,
            "inbox_path": f"data/{date}/{ticker}/report.{user}.md"
        }
    ])
    
    # Write markdown version (inbox) with same content
    folder = repo / "data" / date / ticker
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"report.{user}.md").write_text(report_content, encoding="utf-8")
    (folder / f"sources.{user}.json").write_text(
        json.dumps({
            "ticker": ticker,
            "date": date,
            "sources": [{"type": "news", "url": "https://example.com/msft", "title": "News", "snippet": "", "sentiment": "positive"}]
        }),
        encoding="utf-8",
    )
    
    _run_git(repo, "add", ".")
    _run_git(repo, "commit", "-m", "Add duplicate data")
    
    issues: list[Issue] = []
    refs = [LedgerRef("main", "main", False, None, None, None)]
    reports = _read_reports(repo, refs, issues)
    
    # Should only have one report
    assert len(reports) == 1
    report = reports[0]
    assert report.ticker == ticker
    assert report.username == user
    assert report.session_date.isoformat() == date
    assert report.format_source == "jsonl"  # Verify JSONL was preferred
    
    # Check that one duplicate was dropped
    dup_issues = [i for i in issues if i.kind == "duplicate_report"]
    assert len(dup_issues) == 1


def test_load_local_mixed_format(tmp_path):
    """Test load_local with both formats."""
    repo = tmp_path / "ledger"
    data = repo / "data"
    data.mkdir(parents=True)
    
    # Write new format
    _write_new_format(repo, "AAPL", [
        {
            "date": "2026-11-01",
            "ticker": "AAPL",
            "user": "helen",
            "report_md": """---
ticker: AAPL
date: 2026-11-01
github_username: helen
sentiment_score: 0.8
---

# Sentiment

Strong buy.

# Price Snapshot

| Field | Value |
|-------|-------|
| Close | 180.00 |
""",
            "sources": [{"type": "news", "url": "https://example.com/aapl", "title": "News", "snippet": "", "sentiment": "positive"}],
            "sentiment_score": 0.8,
            "inbox_path": "data/2026-11-01/AAPL/report.helen.md"
        }
    ])
    
    # Write old format
    _write_old_format(repo, "2026-11-02", "AAPL", "ian", 0.5)
    
    issues: list[Issue] = []
    bundle = load_local(repo, issues)
    
    assert len(bundle.reports) == 2
    assert {r.username for r in bundle.reports} == {"helen", "ian"}
    assert {r.ticker for r in bundle.reports} == {"AAPL"}
    assert bundle.auth_mode == "local"


def test_jsonl_path_detection(tmp_path):
    """Test that JSONL paths are correctly detected."""
    from augraph.ledger import _is_report_path
    
    # New format: should match
    assert _is_report_path("data/NVDA/2026.jsonl")
    assert _is_report_path("data/TSLA/2024.jsonl")
    
    # Old format: should match
    assert _is_report_path("data/2026-11-20/NVDA/report.alice.md")
    assert _is_report_path("data/2026-11-20/NVDA/report.md")
    
    # Should not match
    assert not _is_report_path("data/NVDA/invalid.jsonl")
    assert not _is_report_path("data/NVDA/26.jsonl")  # Not 4 digits
    assert not _is_report_path("data/2026-11-20/NVDA/consensus.md")
    assert not _is_report_path("tickers/universe.json")
