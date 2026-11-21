from pathlib import Path

from augraph.ledger import skip_message

ROOT = Path(__file__).resolve().parents[1]
SCAN_DIRS = ["src", "tests", "queries", "schema", ".github"]
SCAN_FILES = ["README.md", "pyproject.toml"]


def test_skip_message_names_the_secret():
    text = skip_message(
        "rahiakil/agents-unite",
        [("AGENTS_UNITE_TOKEN", "not set"), ("GITHUB_TOKEN", "HTTP 404")],
    )
    assert "AGENTS_UNITE_TOKEN" in text
    assert "Contents (Read-only)" in text
    assert "Pull requests (Read-only)" in text
    assert "No graph was built" in text
    assert "\u2014" not in text


def test_authored_text_has_no_em_dash():
    offenders: list[str] = []
    for relative in SCAN_FILES:
        path = ROOT / relative
        if path.is_file() and "\u2014" in path.read_text(encoding="utf-8"):
            offenders.append(str(path))
    for folder in SCAN_DIRS:
        base = ROOT / folder
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if path.suffix.lower() not in {".py", ".md", ".yml", ".yaml", ".cypher", ".toml", ".txt"}:
                continue
            if "\u2014" in path.read_text(encoding="utf-8"):
                offenders.append(str(path))
    assert offenders == []
