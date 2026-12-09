"""Plain records passed between ingest, the graph, and the report."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date


@dataclass
class SourceDoc:
    url: str
    title: str
    snippet: str
    source_type: str
    item_sentiment: str | None


@dataclass
class ReportDoc:
    report_id: str
    path: str
    ticker: str
    session_date: date
    username: str
    sentiment_score: float | None
    lexicon_score: float | None
    score_source: str | None
    rationale: str
    reported_close: float | None
    reported_prev_close: float | None
    reported_change_pct: float | None
    reported_volume: int | None
    harness: str | None
    method: str | None
    collected_at: str | None
    source_ref: str
    source_kind: str
    provisional: bool
    synthetic: bool
    synthetic_reason: str | None
    pr_number: int | None
    pr_url: str | None
    cohort: str
    use_in_analysis: bool
    content_hash: str
    sources: list[SourceDoc] = field(default_factory=list)
    format_source: str = "markdown"  # "markdown" or "jsonl"


@dataclass
class Bar:
    symbol: str
    session_date: date
    open: float | None
    high: float | None
    low: float | None
    close: float | None
    adj_close: float | None
    volume: int | None
    source: str


@dataclass
class Classification:
    symbol: str
    name: str | None
    exchange: str | None
    sector: str | None
    industry: str | None
    sector_source: str | None
    industry_source: str | None
    aliases: list[str] = field(default_factory=list)


@dataclass
class Issue:
    kind: str
    target: str
    message: str
    source: str

    @property
    def issue_id(self) -> str:
        import hashlib

        raw = f"{self.kind}|{self.target}|{self.message}|{self.source}"
        return hashlib.sha256(raw.encode()).hexdigest()[:16]


@dataclass
class LedgerRef:
    name: str
    kind: str
    provisional: bool
    pr_number: int | None
    pr_url: str | None
    commit: str | None = None


@dataclass
class ReportTally:
    """Counts the report writer needs after the report objects are released."""

    reports: int = 0
    batch: int = 0
    main: int = 0
    provisional: int = 0
    synthetic: int = 0
    usable: int = 0


def tally_reports(reports: list[ReportDoc]) -> ReportTally:
    tally = ReportTally(reports=len(reports))
    for item in reports:
        if item.cohort == "batch":
            tally.batch += 1
        elif item.cohort == "main":
            tally.main += 1
        if item.provisional:
            tally.provisional += 1
        if item.synthetic:
            tally.synthetic += 1
        if item.use_in_analysis:
            tally.usable += 1
    return tally


@dataclass
class LedgerBundle:
    repo: str
    auth_mode: str
    private: bool | None
    refs: list[LedgerRef]
    reports: list[ReportDoc]
    universe: list[dict]
    issues: list[Issue]
    tally: ReportTally | None = None
