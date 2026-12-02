import os
import subprocess
from pathlib import Path

from augraph import ledger
from augraph.ledger import LedgerRef, _git, _read_reports, token_candidates
from augraph.models import Issue


def test_github_token_is_used_when_the_pat_is_empty(monkeypatch):
    monkeypatch.setenv("AGENTS_UNITE_TOKEN", "  ")
    monkeypatch.setenv("GITHUB_TOKEN", "gh-token")
    assert [name for name, _value in token_candidates()] == ["GITHUB_TOKEN", "unauthenticated"]


def test_pat_is_tried_before_the_github_token(monkeypatch):
    monkeypatch.setenv("AGENTS_UNITE_TOKEN", "pat")
    monkeypatch.setenv("GITHUB_TOKEN", "gh-token")
    assert [name for name, _value in token_candidates()][:2] == ["AGENTS_UNITE_TOKEN", "GITHUB_TOKEN"]


def test_git_auth_ignores_a_persisted_extraheader(tmp_path, monkeypatch):
    home = tmp_path / "home"
    home.mkdir()
    (home / ".gitconfig").write_text("[http]\n\textraheader = AUTHORIZATION: basic persisted\n", encoding="utf-8")
    monkeypatch.setenv("HOME", str(home))
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init"], cwd=repo, check=True, capture_output=True)
    listed = _git(["config", "--list", "--show-origin"], cwd=repo, token="secret-token")
    text = listed.stdout.lower()
    assert "persisted" not in text
    assert "bearer secret-token" in text
    assert text.count("authorization") == 1
    plain = _git(["config", "--list"], cwd=repo, token=None)
    assert "authorization" not in plain.stdout.lower()
    assert "persisted" not in plain.stdout.lower()


def _run_git(repo: Path, *args: str) -> None:
    env = os.environ.copy()
    env["GIT_AUTHOR_NAME"] = "Test"
    env["GIT_AUTHOR_EMAIL"] = "test@example.com"
    env["GIT_COMMITTER_NAME"] = "Test"
    env["GIT_COMMITTER_EMAIL"] = "test@example.com"
    subprocess.run(["git", *args], cwd=repo, check=True, env=env, capture_output=True)


def _write_report(repo: Path, ticker: str) -> None:
    folder = repo / "data" / "2026-11-20" / ticker
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "report.md").write_text(
        f"""---
ticker: {ticker}
date: 2026-11-20
github_username: ada
sentiment_score: 0.25
---

# Sentiment

Sentiment score: 0.25

Fixture.

# Price Snapshot

| Field | Value |
|-------|-------|
| Close | 10.00 |
""",
        encoding="utf-8",
    )
    (folder / "sources.json").write_text(
        '{"sources":[{"type":"news","url":"https://example.com/%s","title":"Fixture","snippet":"","sentiment":"neutral"}]}'
        % ticker,
        encoding="utf-8",
    )


def test_ledger_reads_the_checkout_without_git_show(tmp_path, monkeypatch):
    repo = tmp_path / "ledger"
    repo.mkdir()
    _run_git(repo, "init", "-b", "main")
    _write_report(repo, "NVDA")
    _run_git(repo, "add", ".")
    _run_git(repo, "commit", "-m", "main")
    _run_git(repo, "checkout", "-b", "batch/x")
    _write_report(repo, "AMD")
    _run_git(repo, "add", ".")
    _run_git(repo, "commit", "-m", "batch")
    _run_git(repo, "update-ref", "refs/remotes/origin/batch/x", "HEAD")
    _run_git(repo, "checkout", "main")

    calls: list[str] = []
    real = ledger._git

    def wrapped(args, cwd, token):
        assert args[0] != "show"
        calls.append(args[0])
        return real(args, cwd, token)

    monkeypatch.setattr(ledger, "_git", wrapped)
    issues: list[Issue] = []
    refs = [
        LedgerRef("main", "main", False, None, None, None),
        LedgerRef("batch/x", "open_branch", True, None, None, None),
    ]
    found = _read_reports(repo, refs, issues)
    by_ticker = {item.ticker: item for item in found}
    assert set(by_ticker) == {"NVDA", "AMD"}
    assert by_ticker["NVDA"].provisional is False
    assert by_ticker["AMD"].provisional is True
    assert by_ticker["AMD"].source_kind == "open_branch"
    assert "show" not in calls


def test_batch_blob_read_streams_many_files(tmp_path, monkeypatch):
    repo = tmp_path / "ledger"
    repo.mkdir()
    _run_git(repo, "init", "-b", "main")
    _write_report(repo, "NVDA")
    _run_git(repo, "add", ".")
    _run_git(repo, "commit", "-m", "main")
    _run_git(repo, "checkout", "-b", "batch/wide")
    for index in range(400):
        _write_report(repo, f"T{index:03d}")
    _run_git(repo, "add", ".")
    _run_git(repo, "commit", "-m", "batch")
    _run_git(repo, "update-ref", "refs/remotes/origin/batch/wide", "HEAD")
    _run_git(repo, "checkout", "main")

    real = ledger._git

    def wrapped(args, cwd, token):
        assert args[0] != "show"
        return real(args, cwd, token)

    monkeypatch.setattr(ledger, "_git", wrapped)
    issues: list[Issue] = []
    refs = [LedgerRef("batch/wide", "open_branch", True, None, None, None)]
    found = _read_reports(repo, refs, issues)
    assert len(found) == 400
    assert all(item.provisional for item in found)
    assert issues == []


def test_parallel_blob_read_matches_serial(tmp_path, monkeypatch):
    repo = tmp_path / "ledger"
    repo.mkdir()
    _run_git(repo, "init", "-b", "main")
    for index in range(60):
        _write_report(repo, f"P{index:03d}")
    _run_git(repo, "add", ".")
    _run_git(repo, "commit", "-m", "main")
    refs = [LedgerRef("main", "main", False, None, None, None)]
    serial = _read_reports(repo, refs, [])
    monkeypatch.setattr(ledger, "_PARALLEL_MIN", 10)
    monkeypatch.setattr(ledger.os, "cpu_count", lambda: 3)
    issues: list[Issue] = []
    parallel = _read_reports(repo, refs, issues)
    assert issues == []
    assert sorted(item.report_id for item in parallel) == sorted(item.report_id for item in serial)
    assert len(parallel) == 60
