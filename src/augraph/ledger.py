"""Read the Agents Unite ledger from git, including open batch branches.

main is the merged ledger. Refs whose names start with batch/ are ingested too
and flagged provisional. An open pull request on that ref is recorded when the
GitHub API returns it.

Supports both ledger formats:
- Old: data/DATE/TICKER/report.<user>.md + sources.<user>.json
- New: data/TICKER/YEAR.jsonl (compacted, one JSON line per report)
- Mixed: Both formats present (new submissions in inbox, historical compacted)
"""

from __future__ import annotations

import json
import logging
import os
import shutil
import subprocess
import tempfile
import time
import urllib.error
from concurrent.futures import ProcessPoolExecutor
import urllib.request
from pathlib import Path

from augraph.models import Issue, LedgerBundle, LedgerRef, ReportDoc
from augraph.parse import dedupe_reports, local_sources_path, parse_jsonl_record, parse_report
from augraph.textutil import redact

log = logging.getLogger("augraph.ledger")

API = "https://api.github.com"
USER_AGENT = "agents-unite-graph/0.1"


class LedgerAccessError(Exception):
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


def token_candidates() -> list[tuple[str, str | None]]:
    found: list[tuple[str, str | None]] = []
    seen: set[str] = set()
    for name in ("AGENTS_UNITE_TOKEN", "GITHUB_TOKEN"):
        value = os.environ.get(name, "").strip()
        if value and value not in seen:
            found.append((name, value))
            seen.add(value)
    found.append(("unauthenticated", None))
    return found


def skip_message(repo: str, attempts: list[tuple[str, str]]) -> str:
    lines = [
        "Agents Unite ledger was not read.",
        "",
        f"This run needs read access to {repo}: the main branch and open batch/ branches.",
        "No graph was built and no market report was invented.",
        "",
        "What was tried:",
    ]
    if not attempts:
        lines.append("- No attempt was recorded.")
    for name, detail in attempts:
        lines.append(f"- {name}: {detail}")
    lines.extend(
        [
            "",
            "What to configure on this repository (rahiakil/agents-unite-graph):",
            "Create a fine-grained personal access token and store it as an Actions secret",
            "named AGENTS_UNITE_TOKEN.",
            "",
            "Token settings:",
            "- Resource owner: rahiakil",
            "- Repository access: only rahiakil/agents-unite",
            "- Permissions: Contents (Read-only) and Pull requests (Read-only)",
            "",
            "The workflow uses AGENTS_UNITE_TOKEN when that secret is set, then the",
            "default GITHUB_TOKEN, then an unauthenticated request. A private ledger",
            "rejects the default token, because that token is limited to this repository.",
            "While the ledger is public, the default token or an unauthenticated clone is enough.",
        ]
    )
    return "\n".join(lines) + "\n"


def load_ledger(repo: str, cache: Path, issues: list[Issue]) -> LedgerBundle:
    cache = cache.resolve()
    cache.mkdir(parents=True, exist_ok=True)
    dest = cache / "ledger"
    attempts: list[tuple[str, str]] = []
    secrets = [value for _name, value in token_candidates() if value]
    last_error: str | None = None
    chosen: tuple[str, str | None] | None = None
    for name, token in token_candidates():
        try:
            log.info("cloning %s with %s", repo, name)
            _clone(dest, repo, token)
        except LedgerAccessError as exc:
            detail = redact(exc.message, secrets).strip().splitlines()
            attempts.append((name, detail[0] if detail else "failed"))
            last_error = exc.message
            if dest.exists():
                shutil.rmtree(dest, ignore_errors=True)
            continue
        chosen = (name, token)
        break
    if chosen is None:
        raise LedgerAccessError(skip_message(repo, attempts))

    auth_mode, token = chosen
    private = _visibility(repo, token)
    prs = _open_batch_prs(repo, token, issues)
    refs = _fetch_refs(dest, token, prs, issues)
    reports = _read_reports(dest, refs, issues)
    universe = _read_universe(dest, issues)
    log.info("ledger %s via %s: %s reports across %s refs", repo, auth_mode, len(reports), len(refs))
    # Reports are in memory. Drop the checkout before the graph file is written.
    checkout_mb = _path_mb(dest)
    shutil.rmtree(dest, ignore_errors=True)
    log.info("removed ledger checkout (%.1f MB)", checkout_mb)
    return LedgerBundle(
        repo=repo,
        auth_mode=auth_mode,
        private=private,
        refs=refs,
        reports=reports,
        universe=universe,
        issues=issues,
    )


def load_local(path: Path, issues: list[Issue]) -> LedgerBundle:
    """Read a checkout that already contains data/ and optional tickers/.
    
    Supports both old (data/DATE/TICKER/report*.md) and new (data/TICKER/YEAR.jsonl) formats.
    """
    reports: list[ReportDoc] = []
    root = path.resolve()
    data = root / "data"
    if not data.is_dir():
        raise LedgerAccessError(f"No data/ directory under {root}.")
    
    # Read new format: data/TICKER/YEAR.jsonl
    for ticker_dir in sorted(data.iterdir()):
        if not ticker_dir.is_dir() or ticker_dir.name.startswith("_"):
            continue
        # Check if this is a ticker directory (not a date directory)
        if not ticker_dir.name[0].isdigit() or len(ticker_dir.name) != 10:  # Not YYYY-MM-DD
            for jsonl_path in sorted(ticker_dir.glob("*.jsonl")):
                stem = jsonl_path.stem
                if not stem.isdigit() or len(stem) != 4:  # Not YYYY.jsonl
                    continue
                rel = jsonl_path.relative_to(root).as_posix()
                content = jsonl_path.read_text(encoding="utf-8", errors="replace")
                for line_num, line in enumerate(content.splitlines(), 1):
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        rec = json.loads(line)
                    except json.JSONDecodeError as exc:
                        issues.append(Issue("jsonl_parse", rel, f"Line {line_num}: invalid JSON ({exc}).", "local"))
                        continue
                    parsed = parse_jsonl_record(
                        rec,
                        source_ref="local",
                        source_kind="main",
                        provisional=False,
                        pr_number=None,
                        pr_url=None,
                        issues=issues,
                        jsonl_path=rel,
                    )
                    if parsed:
                        reports.append(parsed)
    
    # Read old format: data/DATE/TICKER/report*.md
    for report_path in sorted(data.glob("*/*/report*.md")):
        rel = report_path.relative_to(root).as_posix()
        if report_path.name == "consensus.md":
            continue
        sources_rel = local_sources_path(rel)
        sources_text = None
        if sources_rel:
            source_file = root / sources_rel
            if source_file.is_file():
                sources_text = source_file.read_text(encoding="utf-8", errors="replace")
        text = report_path.read_text(encoding="utf-8", errors="replace")
        parsed = parse_report(
            rel,
            text,
            source_ref="local",
            source_kind="main",
            provisional=False,
            pr_number=None,
            pr_url=None,
            sources_text=sources_text,
            issues=issues,
        )
        if parsed:
            reports.append(parsed)
    
    universe: list[dict] = []
    universe_path = root / "tickers" / "universe.json"
    if universe_path.is_file():
        try:
            payload = json.loads(universe_path.read_text(encoding="utf-8"))
            universe = list(payload.get("tickers") or [])
        except json.JSONDecodeError as exc:
            issues.append(Issue("universe", "tickers/universe.json", f"Invalid JSON ({exc}).", "local"))
    return LedgerBundle(
        repo=str(root),
        auth_mode="local",
        private=None,
        refs=[LedgerRef("local", "main", False, None, None, None)],
        reports=dedupe_reports(reports, issues),
        universe=universe,
        issues=issues,
    )


def _path_mb(path: Path) -> float:
    total = 0
    if not path.exists():
        return 0.0
    for root, _dirs, files in os.walk(path):
        for name in files:
            try:
                total += (Path(root) / name).stat().st_size
            except OSError:
                continue
    return total / (1024 * 1024)


def _clone(dest: Path, repo: str, token: str | None) -> None:
    dest = dest.resolve()
    if dest.exists():
        shutil.rmtree(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    url = f"https://github.com/{repo}.git"
    # Shallow clone with blobs, no checkout. Reports are read from git objects
    # with cat-file instead of writing ~1M files to disk. Do not add
    # --filter=blob:none: then every cat-file read is its own lazy network
    # fetch (about 0.4s each), which took the old layout past the 60 minute
    # job limit and costs ~25 minutes even for ~3.5k compacted JSONL files.
    # One packed download of the tip is far faster.
    proc = _git(
        ["clone", "--depth", "1", "--no-checkout", "--origin", "origin", url, str(dest)],
        cwd=dest.parent,
        token=token,
    )
    if proc.returncode != 0:
        message = _git_failure(proc)
        raise LedgerAccessError(message or f"git clone failed with status {proc.returncode}")


def _fetch_refs(dest: Path, token: str | None, prs: dict[str, tuple[int, str]], issues: list[Issue]) -> list[LedgerRef]:
    refs: list[LedgerRef] = [LedgerRef("main", "main", False, None, None, _rev(dest, "main"))]
    remote = _git(["ls-remote", "--heads", "origin", "refs/heads/batch/*"], cwd=dest, token=token)
    if remote.returncode != 0:
        issues.append(Issue("ledger_refs", "batch/", _git_failure(remote) or "Could not list batch branches.", "git"))
        return refs
    branches: list[str] = []
    for line in remote.stdout.splitlines():
        if "\t" not in line:
            continue
        _sha, refname = line.split("\t", 1)
        prefix = "refs/heads/"
        if refname.startswith(prefix):
            branches.append(refname[len(prefix) :])
    for branch in sorted(set(branches)):
        spec = f"+refs/heads/{branch}:refs/remotes/origin/{branch}"
        fetched = _git(["fetch", "--depth", "1", "origin", spec], cwd=dest, token=token)
        if fetched.returncode != 0:
            issues.append(
                Issue("ledger_refs", branch, _git_failure(fetched) or "git fetch failed.", "git")
            )
            continue
        local = f"refs/remotes/origin/{branch}"
        pr = prs.get(branch)
        if pr:
            kind = "open_pr"
            number, url = pr
        else:
            kind = "open_branch"
            number, url = None, None
        refs.append(LedgerRef(branch, kind, True, number, url, _rev(dest, local)))
    return refs


def _is_report_path(path: str) -> bool:
    """Check if path is an old-format report or new-format JSONL file."""
    if path.startswith("data/"):
        # Old format: data/DATE/TICKER/report*.md
        if "/report" in path and path.endswith(".md") and not path.endswith("/consensus.md"):
            return True
        # New format: data/TICKER/YEAR.jsonl
        parts = path.split("/")
        if len(parts) == 3 and parts[2].endswith(".jsonl"):
            stem = parts[2][:-6]  # Remove .jsonl
            return stem.isdigit() and len(stem) == 4  # YYYY.jsonl
    return False


def _read_reports(dest: Path, refs: list[LedgerRef], issues: list[Issue]) -> list[ReportDoc]:
    found: list[ReportDoc] = []
    for ref in refs:
        git_ref = "main" if ref.name == "main" else f"refs/remotes/origin/{ref.name}"
        paths = _paths_for_ref(dest, git_ref, issues, ref.name)
        if paths is None:
            continue
        
        # Separate JSONL and markdown paths
        jsonl_paths = [p for p in paths if p.endswith(".jsonl")]
        md_paths = [p for p in paths if p.endswith(".md")]
        
        log.info("reading %s JSONL files and %s markdown files from %s", len(jsonl_paths), len(md_paths), ref.name)
        started = time.perf_counter()
        
        # Read JSONL files
        if jsonl_paths:
            jsonl_batch = _read_jsonl_blobs(dest, git_ref, jsonl_paths, ref, issues)
            found.extend(jsonl_batch)
        
        # Read markdown files
        if md_paths:
            md_batch = _read_blobs(dest, git_ref, md_paths, ref, issues)
            found.extend(md_batch)
        
        log.info("parsed %s reports from %s in %.1fs", len(found) - len([r for r in found if r.source_ref != ref.name]) + sum(1 for r in found if r.source_ref == ref.name), ref.name, time.perf_counter() - started)
    
    return dedupe_reports(found, issues)


def _paths_for_ref(dest: Path, git_ref: str, issues: list[Issue], ref_name: str) -> list[str] | None:
    listing = _list_tree(dest, git_ref)
    if listing is None:
        issues.append(Issue("ledger_tree", ref_name, f"Could not list {git_ref}.", "git"))
        return None
    if git_ref != "main" and _rev(dest, "main"):
        diff = _git(["diff", "--name-only", "main", git_ref], cwd=dest, token=None)
        if diff.returncode == 0:
            changed = {line.strip() for line in diff.stdout.splitlines() if line.strip()}
            return [path for path in listing if path in changed]
        log.warning("diff against main failed for %s; reading the full tree", git_ref)
    return listing


def _list_tree(dest: Path, git_ref: str) -> list[str] | None:
    listing = _git(["ls-tree", "-r", "--name-only", git_ref], cwd=dest, token=None)
    if listing.returncode != 0:
        return None
    return [line.strip() for line in listing.stdout.splitlines() if _is_report_path(line.strip())]


# Parsing 340k reports in one process took about 4.5 minutes on the runner.
_PARALLEL_MIN = 20_000


def _workers(n_paths: int) -> int:
    if n_paths < _PARALLEL_MIN:
        return 1
    return max(1, min(os.cpu_count() or 1, 8))


def _read_blobs(dest: Path, git_ref: str, paths: list[str], ref: LedgerRef, issues: list[Issue]) -> list[ReportDoc]:
    if not paths:
        return []
    workers = _workers(len(paths))
    if workers == 1:
        found, slice_issues = _read_blob_slice(str(dest), git_ref, paths, ref)
        issues.extend(slice_issues)
        return found
    size = (len(paths) + workers * 4 - 1) // (workers * 4)
    slices = [paths[start : start + size] for start in range(0, len(paths), size)]
    log.info("parsing %s report files from %s with %s processes", len(paths), ref.name, workers)
    found: list[ReportDoc] = []
    done = 0
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for part, part_issues in pool.map(_read_blob_slice, [str(dest)] * len(slices), [git_ref] * len(slices), slices, [ref] * len(slices)):
            found.extend(part)
            issues.extend(part_issues)
            done += 1
            log.info("parsed slice %s/%s from %s (%s reports so far)", done, len(slices), ref.name, len(found))
    return found


def _read_blob_slice(dest: str, git_ref: str, paths: list[str], ref: LedgerRef) -> tuple[list[ReportDoc], list[Issue]]:
    issues: list[Issue] = []
    plan = [(path, local_sources_path(path)) for path in paths]
    proc = subprocess.Popen(
        ["git", "cat-file", "--batch"],
        cwd=dest,
        env=_git_env(None),
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
    )
    assert proc.stdin is not None and proc.stdout is not None
    found: list[ReportDoc] = []
    for path, sources_path in plan:
        # Ask for one object at a time. Writing the whole list first fills the
        # pipe and the process waits on itself.
        proc.stdin.write(f"{git_ref}:{path}\n".encode())
        proc.stdin.flush()
        raw = _read_batch_object(proc.stdout)
        sources_raw = None
        if sources_path:
            proc.stdin.write(f"{git_ref}:{sources_path}\n".encode())
            proc.stdin.flush()
            sources_raw = _read_batch_object(proc.stdout)
        if raw is None:
            issues.append(Issue("ledger_blob", path, f"Could not read {path} from {ref.name}.", ref.name))
            continue
        sources_text = sources_raw.decode("utf-8", errors="replace") if sources_raw is not None else None
        parsed = _parsed(path, raw.decode("utf-8", errors="replace"), sources_text, ref, issues)
        if parsed:
            found.append(parsed)
    proc.stdin.close()
    proc.wait()
    return found, issues


def _read_batch_object(stdout) -> bytes | None:
    header = stdout.readline()
    if not header:
        return None
    parts = header.split()
    if len(parts) < 3 or parts[1] == b"missing":
        return None
    try:
        size = int(parts[2])
    except ValueError:
        return None
    payload = stdout.read(size)
    stdout.read(1)
    return payload


def _read_jsonl_blobs(dest: Path, git_ref: str, paths: list[str], ref: LedgerRef, issues: list[Issue]) -> list[ReportDoc]:
    """Read compacted JSONL files from git and parse each line into a ReportDoc."""
    if not paths:
        return []
    
    found: list[ReportDoc] = []
    proc = subprocess.Popen(
        ["git", "cat-file", "--batch"],
        cwd=dest,
        env=_git_env(None),
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
    )
    assert proc.stdin is not None and proc.stdout is not None
    
    for jsonl_path in paths:
        proc.stdin.write(f"{git_ref}:{jsonl_path}\n".encode())
        proc.stdin.flush()
        raw = _read_batch_object(proc.stdout)
        
        if raw is None:
            issues.append(Issue("ledger_blob", jsonl_path, f"Could not read {jsonl_path} from {ref.name}.", ref.name))
            continue
        
        content = raw.decode("utf-8", errors="replace")
        for line_num, line in enumerate(content.splitlines(), 1):
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError as exc:
                issues.append(Issue("jsonl_parse", jsonl_path, f"Line {line_num}: invalid JSON ({exc}).", ref.name))
                continue
            
            parsed = parse_jsonl_record(
                rec,
                source_ref=ref.name,
                source_kind=ref.kind,
                provisional=ref.provisional,
                pr_number=ref.pr_number,
                pr_url=ref.pr_url,
                issues=issues,
                jsonl_path=jsonl_path,
            )
            if parsed:
                found.append(parsed)
    
    proc.stdin.close()
    proc.wait()
    return found


def _parsed(path: str, text: str, sources_text: str | None, ref: LedgerRef, issues: list[Issue]) -> ReportDoc | None:
    return parse_report(
        path,
        text,
        source_ref=ref.name,
        source_kind=ref.kind,
        provisional=ref.provisional,
        pr_number=ref.pr_number,
        pr_url=ref.pr_url,
        sources_text=sources_text,
        issues=issues,
    )


def _read_universe(dest: Path, issues: list[Issue]) -> list[dict]:
    universe_path = dest / "tickers" / "universe.json"
    if universe_path.is_file():
        text = universe_path.read_text(encoding="utf-8", errors="replace")
    else:
        text = _show(dest, "main", "tickers/universe.json")
    if text is None:
        issues.append(Issue("universe", "tickers/universe.json", "The universe file was not on main.", "main"))
        return []
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as exc:
        issues.append(Issue("universe", "tickers/universe.json", f"Invalid JSON ({exc}).", "main"))
        return []
    rows = payload.get("tickers")
    if not isinstance(rows, list):
        issues.append(Issue("universe", "tickers/universe.json", "No tickers array.", "main"))
        return []
    return [row for row in rows if isinstance(row, dict)]


def _show(dest: Path, ref: str, path: str) -> str | None:
    proc = _git(["show", f"{ref}:{path}"], cwd=dest, token=None)
    if proc.returncode != 0:
        return None
    return proc.stdout


def _rev(dest: Path, ref: str) -> str | None:
    proc = _git(["rev-parse", ref], cwd=dest, token=None)
    if proc.returncode != 0:
        return None
    return proc.stdout.strip() or None


def _open_batch_prs(repo: str, token: str | None, issues: list[Issue]) -> dict[str, tuple[int, str]]:
    found: dict[str, tuple[int, str]] = {}
    for page in range(1, 6):
        url = f"{API}/repos/{repo}/pulls?state=open&per_page=100&page={page}"
        status, body = _api(url, token)
        if status != 200:
            issues.append(
                Issue(
                    "pull_requests",
                    repo,
                    f"Open pull requests were not listed (HTTP {status}). Batch branches are still ingested and flagged open_branch when no PR number is known.",
                    "github",
                )
            )
            return found
        try:
            payload = json.loads(body.decode("utf-8"))
        except json.JSONDecodeError as exc:
            issues.append(Issue("pull_requests", repo, f"Pull request JSON could not be parsed ({exc}).", "github"))
            return found
        if not isinstance(payload, list):
            issues.append(Issue("pull_requests", repo, "Pull request response was not a list.", "github"))
            return found
        for pr in payload:
            head = (pr.get("head") or {}).get("ref") or ""
            if not head.startswith("batch/"):
                continue
            number = pr.get("number")
            html = pr.get("html_url")
            if isinstance(number, int):
                found[head] = (number, html or "")
        if len(payload) < 100:
            break
    return found


def _visibility(repo: str, token: str | None) -> bool | None:
    status, body = _api(f"{API}/repos/{repo}", token)
    if status != 200:
        return None
    try:
        payload = json.loads(body.decode("utf-8"))
    except json.JSONDecodeError:
        return None
    private = payload.get("private")
    return private if isinstance(private, bool) else None


def _api(url: str, token: str | None) -> tuple[int, bytes]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": USER_AGENT,
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read() if exc.fp else b""
    except Exception:
        return 0, b""


_AUTH_CONFIGS: dict[str, str] = {}


def _git_env(token: str | None) -> dict[str, str]:
    """Git environment that does not inherit a second Authorization header.

    actions/checkout stores an extraheader in the global git config. Adding
    another header for GITHUB_TOKEN makes GitHub reject the request, and the
    clone then falls through to the unauthenticated label even though the
    token is set.
    """
    env = os.environ.copy()
    for key in list(env):
        if key.startswith("GIT_CONFIG") or key == "GIT_ASKPASS":
            env.pop(key, None)
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_CONFIG_SYSTEM"] = os.devnull
    env["GIT_CONFIG_GLOBAL"] = _auth_config_path(token)
    return env


def _auth_config_path(token: str | None) -> str:
    key = token or ""
    cached = _AUTH_CONFIGS.get(key)
    if cached and Path(cached).is_file():
        return cached
    handle = tempfile.NamedTemporaryFile("w", encoding="utf-8", prefix="augraph-git-", delete=False)
    lines = ["[credential]", "\thelper ="]
    if token:
        lines.extend(["[http]", f"\textraheader = AUTHORIZATION: bearer {token}"])
    handle.write("\n".join(lines) + "\n")
    handle.close()
    os.chmod(handle.name, 0o600)
    _AUTH_CONFIGS[key] = handle.name
    return handle.name


def _git(args: list[str], cwd: Path, token: str | None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=str(cwd),
        env=_git_env(token),
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=False,
    )


def _git_failure(proc: subprocess.CompletedProcess[str]) -> str:
    text = (proc.stderr or proc.stdout or "").strip()
    line = text.splitlines()[0] if text else ""
    if "not found" in line.lower() or "authentication" in line.lower() or "403" in line or "401" in line:
        return line
    return line[:300]
