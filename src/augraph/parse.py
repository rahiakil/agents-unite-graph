"""Turn a ledger report markdown file and its sources JSON into records.

Supports both formats:
- Old: data/DATE/TICKER/report.<user>.md + sources.<user>.json
- New: data/TICKER/YEAR.jsonl (one JSON line per report with sources inline)
"""

from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path

from augraph.models import Issue, ReportDoc, SourceDoc
from augraph.textutil import (
    as_fraction,
    collapse,
    markdown_table,
    parse_exact_number,
    parse_frontmatter,
    parse_iso_date,
    section,
    sha16,
)

_SCORE = re.compile(
    r"sentiment\s*(?:score)?\s*[:=]\s*(-?\d+(?:\.\d+)?)",
    re.IGNORECASE,
)
_LEXICON = re.compile(
    r"lexicon_score\s*[:=]\s*(-?\d+(?:\.\d+)?)",
    re.IGNORECASE,
)

_SYNTHETIC_MARKERS = (
    "demo data",
    "illustrative sample",
    "price data is illustrative",
    "commentary are synthetic",
    "scores and commentary are synthetic",
)


def username_from(path: str, meta: dict[str, str]) -> str:
    name = Path(path).name
    if name.startswith("report.") and name.endswith(".md") and name != "report.md":
        slug = name[len("report.") : -len(".md")]
        return slug or meta.get("github_username") or "unknown"
    return meta.get("github_username") or meta.get("contributor") or "unknown"


def synthetic_reason(text: str, meta: dict[str, str], username: str) -> str | None:
    reasons: list[str] = []
    contributor_hash = (meta.get("contributor_hash") or "").lower()
    if contributor_hash.startswith("demo"):
        reasons.append("contributor_hash starts with demo")
    tokens = re.split(r"[-_.]", username.lower())
    if "demo" in tokens:
        reasons.append("username is marked demo")
    lowered = text.lower()
    for marker in _SYNTHETIC_MARKERS:
        if marker in lowered:
            reasons.append(f"text contains '{marker}'")
    return "; ".join(reasons) if reasons else None


def _score_from(meta: dict[str, str], body: str, key: str, pattern: re.Pattern[str]) -> float | None:
    raw = meta.get(key)
    if raw:
        try:
            return float(raw)
        except ValueError:
            return None
    match = pattern.search(body)
    if not match:
        return None
    try:
        return float(match.group(1))
    except ValueError:
        return None


def _bounded(score: float | None) -> float | None:
    if score is None:
        return None
    if -1.0 <= score <= 1.0:
        return score
    return None


def _field_map(rows: list[tuple[str, str]]) -> dict[str, str]:
    found: dict[str, str] = {}
    for label, value in rows:
        key = re.sub(r"[^a-z0-9%]+", " ", label.lower()).strip()
        if key in {"close", "last close", "price", "last"} and "close" not in found:
            found["close"] = value
        elif key in {"prev close", "previous close", "prior close"}:
            found["prev_close"] = value
        elif key in {"change %", "change 1d", "1d change", "change"}:
            found["change_pct"] = value
        elif key == "volume":
            found["volume"] = value
    return found


def parse_sources(text: str) -> tuple[list[SourceDoc], str | None]:
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as exc:
        return [], f"sources JSON could not be parsed ({exc})"
    if not isinstance(payload, dict):
        return [], "sources JSON is not an object"
    raw_sources = payload.get("sources")
    if not isinstance(raw_sources, list):
        return [], "sources JSON has no sources array"
    docs: list[SourceDoc] = []
    for item in raw_sources:
        if not isinstance(item, dict):
            continue
        url = str(item.get("url") or "").strip()
        if not url:
            continue
        sentiment = item.get("sentiment")
        docs.append(
            SourceDoc(
                url=url,
                title=str(item.get("title") or "").strip(),
                snippet=str(item.get("snippet") or "").strip(),
                source_type=str(item.get("type") or "other").strip() or "other",
                item_sentiment=str(sentiment).strip() if sentiment else None,
            )
        )
    return docs, None


def parse_report(
    path: str,
    text: str,
    *,
    source_ref: str,
    source_kind: str,
    provisional: bool,
    pr_number: int | None,
    pr_url: str | None,
    sources_text: str | None,
    issues: list[Issue],
) -> ReportDoc | None:
    parts = Path(path).parts
    if len(parts) < 4 or parts[0] != "data":
        issues.append(Issue("bad_path", path, "Report path is not data/DATE/TICKER/report.", source_ref))
        return None
    session = parse_iso_date(parts[1])
    ticker = parts[2].upper()
    if session is None or not ticker or ticker.startswith("_"):
        issues.append(Issue("bad_path", path, "Report path is missing a date or ticker.", source_ref))
        return None

    meta, body = parse_frontmatter(text)
    username = username_from(path, meta)
    fm_user = meta.get("github_username")
    if fm_user and Path(path).name != "report.md" and fm_user != username:
        issues.append(
            Issue(
                "username_mismatch",
                path,
                f"Filename contributor is {username} and frontmatter github_username is {fm_user}. The filename is kept.",
                source_ref,
            )
        )
    fm_ticker = (meta.get("ticker") or "").upper()
    if fm_ticker and fm_ticker != ticker:
        issues.append(
            Issue(
                "ticker_mismatch",
                path,
                f"Path ticker is {ticker} and frontmatter ticker is {fm_ticker}. The path is kept.",
                source_ref,
            )
        )
    fm_date = parse_iso_date(meta.get("date"))
    if fm_date and fm_date != session:
        issues.append(
            Issue(
                "date_mismatch",
                path,
                f"Path date is {session.isoformat()} and frontmatter date is {fm_date.isoformat()}. The path is kept.",
                source_ref,
            )
        )

    raw_score = _score_from(meta, body, "sentiment_score", _SCORE)
    score = _bounded(raw_score)
    if raw_score is not None and score is None:
        issues.append(Issue("score_out_of_range", path, f"sentiment_score {raw_score} is outside -1 to 1.", source_ref))
    if score is None:
        issues.append(Issue("missing_score", path, "No sentiment_score was found.", source_ref))

    raw_lex = _score_from(meta, body, "lexicon_score", _LEXICON)
    lexicon = _bounded(raw_lex)
    if raw_lex is not None and lexicon is None:
        issues.append(Issue("score_out_of_range", path, f"lexicon_score {raw_lex} is outside -1 to 1.", source_ref))

    rationale = collapse(section(body, "Sentiment") or section(body, "sentiment"))
    rationale = re.sub(r"Sentiment score:\s*-?\d+(?:\.\d+)?\s*(\([^)]*\))?", "", rationale, flags=re.IGNORECASE).strip()

    fields = _field_map(markdown_table(section(body, "Price Snapshot")))
    close = parse_exact_number(fields["close"]) if "close" in fields else None
    prev = parse_exact_number(fields["prev_close"]) if "prev_close" in fields else None
    change_raw = fields.get("change_pct")
    change = as_fraction(change_raw, parse_exact_number(change_raw)) if change_raw else None
    volume_value = parse_exact_number(fields["volume"]) if "volume" in fields else None
    volume = int(volume_value) if volume_value is not None and abs(volume_value - round(volume_value)) < 1e-6 else None

    reason = synthetic_reason(text, meta, username)
    synthetic = reason is not None
    cohort = "batch" if source_ref.startswith("batch/") else "main"
    content_hash = sha16(text)
    report_id = sha16(f"{source_ref}|{path}|{content_hash}")

    source_docs: list[SourceDoc] = []
    if sources_text is None:
        issues.append(Issue("missing_sources", path, "No companion sources JSON was found.", source_ref))
    else:
        source_docs, error = parse_sources(sources_text)
        if error:
            issues.append(Issue("bad_sources", path, error, source_ref))
        elif not source_docs:
            issues.append(Issue("missing_sources", path, "The sources file has an empty sources array.", source_ref))

    return ReportDoc(
        report_id=report_id,
        path=path,
        ticker=ticker,
        session_date=session,
        username=username,
        sentiment_score=score,
        lexicon_score=lexicon,
        score_source=meta.get("score_source") or None,
        rationale=rationale,
        reported_close=close,
        reported_prev_close=prev,
        reported_change_pct=change,
        reported_volume=volume,
        harness=meta.get("harness") or None,
        method=meta.get("method") or None,
        collected_at=meta.get("collected_at") or None,
        source_ref=source_ref,
        source_kind=source_kind,
        provisional=provisional,
        synthetic=synthetic,
        synthetic_reason=reason,
        pr_number=pr_number,
        pr_url=pr_url,
        cohort=cohort,
        use_in_analysis=(not synthetic) and score is not None,
        content_hash=content_hash,
        sources=source_docs,
    )


def dedupe_reports(reports: list[ReportDoc], issues: list[Issue]) -> list[ReportDoc]:
    """Deduplicate reports, preferring main over batch refs and compacted over inbox.

    When the same (date, ticker, user) appears in both JSONL (compacted) and markdown (inbox),
    keep the JSONL version to avoid duplicates during the migration.
    
    A different body on an open ref is kept and stays flagged provisional.
    """
    # First group by logical identity: (date, ticker, user)
    by_identity: dict[tuple[str, str, str], list[ReportDoc]] = {}
    for report in reports:
        key = (report.session_date.isoformat(), report.ticker, report.username)
        by_identity.setdefault(key, []).append(report)
    
    kept: list[ReportDoc] = []
    dropped: list[tuple[str, str]] = []
    
    for identity_key, group in by_identity.items():
        # Further group by content hash
        by_hash: dict[str, list[ReportDoc]] = {}
        for report in group:
            by_hash.setdefault(report.content_hash, []).append(report)
        
        # For each unique content hash, keep one copy
        for hash_group in by_hash.values():
            # Priority: main > batch, and JSONL (compacted) > markdown (inbox)
            def priority(item: ReportDoc) -> tuple[int, int, str]:
                is_main = 0 if item.source_kind == "main" else 1
                is_jsonl = 0 if item.format_source == "jsonl" else 1
                return (is_main, is_jsonl, item.source_ref)
            
            ordered = sorted(hash_group, key=priority)
            kept.append(ordered[0])
            for extra in ordered[1:]:
                dropped.append((extra.source_ref, extra.path))
    
    if dropped:
        by_ref: dict[str, int] = {}
        for source_ref, _path in dropped:
            by_ref[source_ref] = by_ref.get(source_ref, 0) + 1
        for source_ref, count in sorted(by_ref.items()):
            issues.append(
                Issue(
                    "duplicate_report",
                    source_ref,
                    f"{count} file(s) on {source_ref} match a copy already kept and were not loaded again.",
                    source_ref,
                )
            )
        drop_keys = set(dropped)
        issues[:] = [issue for issue in issues if (issue.source, issue.target) not in drop_keys]
    return kept


def compact_issues(issues: list[Issue]) -> list[Issue]:
    """Collapse repeated filename-versus-frontmatter notes into one row."""
    counts: dict[str, int] = {}
    rest: list[Issue] = []
    for issue in issues:
        if issue.kind == "username_mismatch":
            counts[issue.message] = counts.get(issue.message, 0) + 1
        else:
            rest.append(issue)
    for message, count in sorted(counts.items()):
        rest.append(
            Issue(
                "username_mismatch",
                f"{count} reports",
                f"{message} This pattern appears on {count} report(s).",
                "ledger",
            )
        )
    seen: set[str] = set()
    unique: list[Issue] = []
    for issue in rest:
        if issue.issue_id in seen:
            continue
        seen.add(issue.issue_id)
        unique.append(issue)
    return unique


def local_sources_path(report_path: str) -> str | None:
    path = Path(report_path)
    name = path.name
    if name == "report.md":
        return str(path.with_name("sources.json"))
    if name.startswith("report.") and name.endswith(".md"):
        slug = name[len("report.") : -len(".md")]
        return str(path.with_name(f"sources.{slug}.json"))
    return None


def parse_jsonl_record(
    rec: dict,
    *,
    source_ref: str,
    source_kind: str,
    provisional: bool,
    pr_number: int | None,
    pr_url: str | None,
    issues: list[Issue],
    jsonl_path: str,
) -> ReportDoc | None:
    """Parse a compacted JSONL record into a ReportDoc.

    The record should have: date, ticker, user, report_md, sources (array).
    Optional: sentiment_score, frontmatter, commit, inbox_path.
    """
    try:
        session = parse_iso_date(rec.get("date"))
        ticker = str(rec.get("ticker", "")).upper()
        username = str(rec.get("user", "")).strip()
        report_md = str(rec.get("report_md", ""))
        sources_list = rec.get("sources", [])

        if not session or not ticker or not username or not report_md:
            issues.append(
                Issue(
                    "bad_jsonl_record",
                    jsonl_path,
                    f"Record missing required fields (date={rec.get('date')}, ticker={ticker}, user={username}).",
                    source_ref,
                )
            )
            return None

        meta, body = parse_frontmatter(report_md)
        
        raw_score = rec.get("sentiment_score")
        if raw_score is None:
            raw_score = _score_from(meta, body, "sentiment_score", _SCORE)
        score = _bounded(float(raw_score) if raw_score is not None else None)
        
        if raw_score is not None and score is None:
            issues.append(Issue("score_out_of_range", jsonl_path, f"sentiment_score {raw_score} is outside -1 to 1.", source_ref))
        if score is None:
            issues.append(Issue("missing_score", jsonl_path, f"No sentiment_score for {ticker} {session} {username}.", source_ref))

        raw_lex = _score_from(meta, body, "lexicon_score", _LEXICON)
        lexicon = _bounded(raw_lex)
        if raw_lex is not None and lexicon is None:
            issues.append(Issue("score_out_of_range", jsonl_path, f"lexicon_score {raw_lex} is outside -1 to 1.", source_ref))

        rationale = collapse(section(body, "Sentiment") or section(body, "sentiment"))
        rationale = re.sub(r"Sentiment score:\s*-?\d+(?:\.\d+)?\s*(\([^)]*\))?", "", rationale, flags=re.IGNORECASE).strip()

        fields = _field_map(markdown_table(section(body, "Price Snapshot")))
        close = parse_exact_number(fields["close"]) if "close" in fields else None
        prev = parse_exact_number(fields["prev_close"]) if "prev_close" in fields else None
        change_raw = fields.get("change_pct")
        change = as_fraction(change_raw, parse_exact_number(change_raw)) if change_raw else None
        volume_value = parse_exact_number(fields["volume"]) if "volume" in fields else None
        volume = int(volume_value) if volume_value is not None and abs(volume_value - round(volume_value)) < 1e-6 else None

        reason = synthetic_reason(report_md, meta, username)
        synthetic = reason is not None
        cohort = "batch" if source_ref.startswith("batch/") else "main"
        content_hash = sha16(report_md)
        
        inbox_path = rec.get("inbox_path", f"data/{session.isoformat()}/{ticker}/report.{username}.md")
        report_id = sha16(f"{source_ref}|{inbox_path}|{content_hash}")

        source_docs: list[SourceDoc] = []
        if not isinstance(sources_list, list):
            issues.append(Issue("bad_sources", jsonl_path, f"sources field is not a list for {ticker} {session} {username}.", source_ref))
        else:
            for item in sources_list:
                if not isinstance(item, dict):
                    continue
                url = str(item.get("url", "")).strip()
                if not url:
                    continue
                sentiment = item.get("sentiment")
                source_docs.append(
                    SourceDoc(
                        url=url,
                        title=str(item.get("title", "")).strip(),
                        snippet=str(item.get("snippet", "")).strip(),
                        source_type=str(item.get("type", "other")).strip() or "other",
                        item_sentiment=str(sentiment).strip() if sentiment else None,
                    )
                )
            if not source_docs:
                issues.append(Issue("missing_sources", jsonl_path, f"Empty sources array for {ticker} {session} {username}.", source_ref))

        return ReportDoc(
            report_id=report_id,
            path=inbox_path,
            ticker=ticker,
            session_date=session,
            username=username,
            sentiment_score=score,
            lexicon_score=lexicon,
            score_source=meta.get("score_source") or rec.get("frontmatter", {}).get("score_source") or None,
            rationale=rationale,
            reported_close=close,
            reported_prev_close=prev,
            reported_change_pct=change,
            reported_volume=volume,
            harness=meta.get("harness") or rec.get("frontmatter", {}).get("harness") or None,
            method=meta.get("method") or rec.get("frontmatter", {}).get("method") or None,
            collected_at=meta.get("collected_at") or rec.get("frontmatter", {}).get("collected_at") or None,
            source_ref=source_ref,
            source_kind=source_kind,
            provisional=provisional,
            synthetic=synthetic,
            synthetic_reason=reason,
            pr_number=pr_number,
            pr_url=pr_url,
            cohort=cohort,
            use_in_analysis=(not synthetic) and score is not None,
            content_hash=content_hash,
            sources=source_docs,
            format_source="jsonl",
        )
    except Exception as exc:
        issues.append(Issue("jsonl_parse_error", jsonl_path, f"Failed to parse JSONL record: {exc}", source_ref))
        return None
