"""Multi-repo Git commit, diff-stat, and local notes collector."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
import subprocess
from typing import Iterable

from .redactor import redact_text


@dataclass
class CommitEntry:
    repo_name: str
    sha: str
    timestamp: str
    author: str
    subject: str
    files_changed: int = 0
    insertions: int = 0
    deletions: int = 0


@dataclass
class RepoSummary:
    name: str
    path: str
    branch: str
    commits: list[CommitEntry] = field(default_factory=list)
    dirty_files: list[str] = field(default_factory=list)
    error: str | None = None

    @property
    def total_insertions(self) -> int:
        return sum(c.insertions for c in self.commits)

    @property
    def total_deletions(self) -> int:
        return sum(c.deletions for c in self.commits)

    @property
    def total_files_touched(self) -> int:
        return sum(c.files_changed for c in self.commits)


@dataclass
class ScanReport:
    since: str
    until: str
    generated_at: str
    repos: list[RepoSummary] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)

    @property
    def active_repos(self) -> list[RepoSummary]:
        return [r for r in self.repos if r.commits or r.dirty_files]

    @property
    def total_commits(self) -> int:
        return sum(len(r.commits) for r in self.repos)

    @property
    def total_insertions(self) -> int:
        return sum(r.total_insertions for r in self.repos)

    @property
    def total_deletions(self) -> int:
        return sum(r.total_deletions for r in self.repos)


def _run_git(repo: Path, args: list[str]) -> tuple[int, str, str]:
    proc = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        timeout=15,
    )
    return proc.returncode, proc.stdout, proc.stderr


def discover_repos(roots: Iterable[Path], max_depth: int = 2) -> list[Path]:
    """Find Git repositories under the given root directories without crossing symlinks."""
    found: list[Path] = []
    seen: set[Path] = set()

    def _walk(current: Path, depth: int) -> None:
        resolved = current.resolve()
        if resolved in seen or not current.exists() or not current.is_dir():
            return
        if (current / ".git").exists():
            seen.add(resolved)
            found.append(current)
            return
        if depth >= max_depth:
            return
        try:
            for child in sorted(current.iterdir()):
                if child.name.startswith(".") or child.name in {"node_modules", ".venv", "venv", "dist", "build"}:
                    continue
                if child.is_dir() and not child.is_symlink():
                    _walk(child, depth + 1)
        except PermissionError:
            return

    for root in roots:
        _walk(root.expanduser(), 0)
    return found


def _parse_shortstat(line: str) -> tuple[int, int, int]:
    files = ins = dels = 0
    for part in line.strip().split(","):
        tokens = part.strip().split()
        if len(tokens) < 2 or not tokens[0].isdigit():
            continue
        count = int(tokens[0])
        label = tokens[1]
        if label.startswith("file"):
            files = count
        elif label.startswith("insertion"):
            ins = count
        elif label.startswith("deletion"):
            dels = count
    return files, ins, dels


def collect_repo_summary(
    repo: Path,
    since: str,
    until: str,
    author: str | None = None,
    include_dirty: bool = True,
) -> RepoSummary:
    rc_branch, branch_out, err_branch = _run_git(repo, ["rev-parse", "--abbrev-ref", "HEAD"])
    if rc_branch != 0:
        return RepoSummary(name=repo.name, path=str(repo), branch="unknown", error=err_branch.strip() or "not a git repo")

    branch = branch_out.strip() or "HEAD"
    log_args = [
        "log",
        f"--since={since}",
        f"--until={until}",
        "--no-merges",
        "--shortstat",
        "--pretty=format:COMMIT|%h|%ai|%an|%s",
    ]
    if author:
        log_args.append(f"--author={author}")

    rc_log, log_out, err_log = _run_git(repo, log_args)
    commits: list[CommitEntry] = []
    if rc_log == 0:
        current: CommitEntry | None = None
        for raw_line in log_out.splitlines():
            line = raw_line.strip()
            if not line:
                continue
            if line.startswith("COMMIT|"):
                parts = line.split("|", 4)
                if len(parts) == 5:
                    current = CommitEntry(
                        repo_name=repo.name,
                        sha=parts[1],
                        timestamp=parts[2],
                        author=parts[3],
                        subject=redact_text(parts[4]),
                    )
                    commits.append(current)
            elif current is not None and ("file changed" in line or "files changed" in line):
                f_cnt, i_cnt, d_cnt = _parse_shortstat(line)
                current.files_changed = f_cnt
                current.insertions = i_cnt
                current.deletions = d_cnt
    elif "does not have any commits yet" not in err_log:
        return RepoSummary(name=repo.name, path=str(repo), branch=branch, error=err_log.strip())

    dirty_files: list[str] = []
    if include_dirty:
        rc_st, st_out, _ = _run_git(repo, ["status", "--short"])
        if rc_st == 0:
            for line in st_out.splitlines()[:20]:
                if line.strip():
                    dirty_files.append(redact_text(line.strip()))

    return RepoSummary(
        name=repo.name,
        path=str(repo),
        branch=branch,
        commits=commits,
        dirty_files=dirty_files,
    )


def collect_notes(note_files: Iterable[Path]) -> list[str]:
    notes: list[str] = []
    for path in note_files:
        expanded = path.expanduser()
        if not expanded.exists() or not expanded.is_file():
            continue
        text = expanded.read_text(encoding="utf-8", errors="replace").strip()
        if text:
            notes.append(f"### {expanded.name}\n{redact_text(text)}")
    return notes


def build_scan_report(
    roots: Iterable[Path],
    days: int = 1,
    since: str | None = None,
    until: str | None = None,
    author: str | None = None,
    max_depth: int = 2,
    include_dirty: bool = True,
    note_files: Iterable[Path] = (),
) -> ScanReport:
    now = datetime.now().astimezone()
    effective_since = since or (now - timedelta(days=days)).strftime("%Y-%m-%d 00:00:00")
    effective_until = until or now.strftime("%Y-%m-%d %H:%M:%S")
    repos = discover_repos(roots, max_depth=max_depth)
    summaries = [
        collect_repo_summary(
            repo=r,
            since=effective_since,
            until=effective_until,
            author=author,
            include_dirty=include_dirty,
        )
        for r in repos
    ]
    return ScanReport(
        since=effective_since,
        until=effective_until,
        generated_at=now.isoformat(timespec="seconds"),
        repos=summaries,
        notes=collect_notes(note_files),
    )
