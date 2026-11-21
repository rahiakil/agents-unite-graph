"""Small parsing helpers. No network and no database."""

from __future__ import annotations

import hashlib
import re
from datetime import date, datetime


def sha16(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    meta: dict[str, str] = {}
    for line in parts[1].splitlines():
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip().strip("'\"").strip()
    return meta, parts[2]


def section(body: str, heading: str) -> str:
    pattern = re.compile(rf"^#{{1,3}}\s+{re.escape(heading)}\s*$", re.IGNORECASE | re.MULTILINE)
    match = pattern.search(body)
    if not match:
        return ""
    start = match.end()
    nxt = re.search(r"^#{1,3}\s+", body[start:], re.MULTILINE)
    end = start + nxt.start() if nxt else len(body)
    return body[start:end]


def markdown_table(section_text: str) -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    for line in section_text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 2:
            continue
        if set(cells[0]) <= set("-: "):
            continue
        if cells[0].lower() in {"field", "metric", "---"}:
            continue
        rows.append((cells[0], cells[1]))
    return rows


_CLEAN_NUMBER = re.compile(r"^\s*[-+]?\$?\d{1,3}(?:,\d{3})*(?:\.\d+)?%?\s*$|^\s*[-+]?\$?\d+(?:\.\d+)?%?\s*$")


def parse_exact_number(raw: str) -> float | None:
    """Parse a single numeric cell. Approximate or commented cells stay empty."""
    if raw is None:
        return None
    text = raw.strip()
    if text.lower() in {"n/a", "na", "none", "null", "-", ""}:
        return None
    if not _CLEAN_NUMBER.match(text):
        return None
    negative = text.startswith("-")
    cleaned = text.replace("$", "").replace(",", "").replace("%", "").replace("+", "").strip()
    try:
        value = float(cleaned)
    except ValueError:
        return None
    if negative and value > 0:
        value = -value
    return value


def as_fraction(raw: str, value: float | None) -> float | None:
    """Percent-looking report cells become a return fraction."""
    if value is None:
        return None
    if "%" in raw or abs(value) > 1:
        return value / 100.0
    return value


def parse_iso_date(value: str | None) -> date | None:
    if not value:
        return None
    token = value.strip()[:10]
    try:
        return datetime.strptime(token, "%Y-%m-%d").date()
    except ValueError:
        return None


def collapse(text: str, limit: int = 600) -> str:
    flat = re.sub(r"\s+", " ", text).strip()
    if len(flat) <= limit:
        return flat
    return flat[: limit - 3].rstrip() + "..."


def redact(text: str, secrets: list[str]) -> str:
    cleaned = text
    for secret in secrets:
        if secret:
            cleaned = cleaned.replace(secret, "[redacted]")
    return cleaned
