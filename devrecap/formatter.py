"""Render ScanReport into English/Chinese standups, weekly brag docs, or JSON."""

from __future__ import annotations

from dataclasses import asdict
import json
import re

from .collector import CommitEntry, ScanReport

_CATEGORY_RULES: list[tuple[str, str, re.Pattern[str]]] = [
    ("feat", "Shipped / Features", re.compile(r"^(feat|add|implement)\b", re.IGNORECASE)),
    ("fix", "Fixes & Stability", re.compile(r"^(fix|bugfix|hotfix|revert)\b", re.IGNORECASE)),
    ("refactor", "Architecture & Refactoring", re.compile(r"^(refactor|perf|chore|build|ci)\b", re.IGNORECASE)),
    ("docs", "Docs & Tests", re.compile(r"^(docs|test|tests|style)\b", re.IGNORECASE)),
]

_CATEGORY_ZH = {
    "feat": "核心交付 / 新功能",
    "fix": "缺陷修复与稳定性",
    "refactor": "架构重构与工程基建",
    "docs": "文档与测试补齐",
    "other": "其他改动",
}


def _classify(commit: CommitEntry) -> str:
    for key, _, pattern in _CATEGORY_RULES:
        if pattern.search(commit.subject):
            return key
    return "other"


def format_report(report: ScanReport, style: str = "standup", lang: str = "en") -> str:
    if style == "json":
        return json.dumps(asdict(report), ensure_ascii=False, indent=2)
    if style == "brag":
        return _format_brag(report, lang=lang)
    return _format_standup(report, lang=lang)


def _format_standup(report: ScanReport, lang: str) -> str:
    active = report.active_repos
    lines: list[str] = []
    if lang == "zh":
        lines.append(f"# 每日工作复盘与站会简报（{report.since[:10]} ~ {report.until[:10]}）")
        lines.append("")
        lines.append(
            f"> 扫描仓库 **{len(report.repos)}** 个，活跃 **{len(active)}** 个，"
            f"合计提交 **{report.total_commits}** 次（`+{report.total_insertions} / -{report.total_deletions}` 行）。"
        )
        lines.append("")
        lines.append("## 一、已完成工作")
        if not active:
            lines.append("- 本时段未检测到 Git 提交或工作区变更。")
        for repo in active:
            if not repo.commits:
                continue
            lines.append(f"### `{repo.name}` (`{repo.branch}`)")
            for c in repo.commits:
                stat = f" (+{c.insertions}/-{c.deletions}, {c.files_changed} files)" if c.files_changed else ""
                lines.append(f"- `{c.sha}` {c.subject}{stat}")
        wip_repos = [r for r in active if r.dirty_files]
        lines.append("")
        lines.append("## 二、进行中 / 未提交变更")
        if not wip_repos:
            lines.append("- 所有扫描仓库工作区均干净。")
        else:
            for repo in wip_repos:
                lines.append(f"- `{repo.name}`（{len(repo.dirty_files)} 项未提交）：" + ", ".join(repo.dirty_files[:5]))
        if report.notes:
            lines.append("")
            lines.append("## 三、补充笔记与上下文")
            lines.extend(report.notes)
        lines.append("")
        lines.append("## 四、明日 / 下一步计划（建议）")
        if wip_repos:
            names = "、".join(f"`{r.name}`" for r in wip_repos[:3])
            lines.append(f"- 收口 {names} 的未提交改动并补充回归验证。")
        lines.append("- 复核今日关键变更是否需要同步文档或提 PR/MR。")
        return "\n".join(lines) + "\n"

    # Default: English
    lines.append(f"# Daily Engineering Recap ({report.since[:10]} to {report.until[:10]})")
    lines.append("")
    lines.append(
        f"> Scanned **{len(report.repos)}** repos (**{len(active)}** active) — "
        f"**{report.total_commits}** commits (`+{report.total_insertions} / -{report.total_deletions}` lines)."
    )
    lines.append("")
    lines.append("## Done")
    if not active or report.total_commits == 0:
        lines.append("- No Git commits detected in this window.")
    for repo in active:
        if not repo.commits:
            continue
        lines.append(f"### `{repo.name}` (`{repo.branch}`)")
        for c in repo.commits:
            stat = f" (+{c.insertions}/-{c.deletions}, {c.files_changed}f)" if c.files_changed else ""
            lines.append(f"- `{c.sha}` {c.subject}{stat}")
    wip_repos = [r for r in active if r.dirty_files]
    lines.append("")
    lines.append("## In Progress (Uncommitted)")
    if not wip_repos:
        lines.append("- Working trees are clean across all scanned repos.")
    else:
        for repo in wip_repos:
            lines.append(f"- `{repo.name}` ({len(repo.dirty_files)} pending): " + ", ".join(repo.dirty_files[:5]))
    if report.notes:
        lines.append("")
        lines.append("## Notes")
        lines.extend(report.notes)
    lines.append("")
    lines.append("## Next")
    if wip_repos:
        names = ", ".join(f"`{r.name}`" for r in wip_repos[:3])
        lines.append(f"- Wrap up uncommitted work in {names} and run verification checks.")
    lines.append("- Open or update PRs for completed commits and clear review feedback.")
    return "\n".join(lines) + "\n"


def _format_brag(report: ScanReport, lang: str) -> str:
    buckets: dict[str, list[CommitEntry]] = {"feat": [], "fix": [], "refactor": [], "docs": [], "other": []}
    for repo in report.repos:
        for c in repo.commits:
            buckets[_classify(c)].append(c)

    lines: list[str] = []
    if lang == "zh":
        lines.append(f"# 周度成果与绩效证据归档（{report.since[:10]} ~ {report.until[:10]}）")
        lines.append("")
        lines.append(
            f"- 覆盖仓库：{len(report.active_repos)} 个活跃仓 / 共 {len(report.repos)} 个\n"
            f"- 交付量化：{report.total_commits} 次提交，`+{report.total_insertions} / -{report.total_deletions}` 行"
        )
        for key in ("feat", "fix", "refactor", "docs", "other"):
            items = buckets[key]
            if not items:
                continue
            lines.append("")
            lines.append(f"## {_CATEGORY_ZH[key]}（{len(items)}）")
            for c in items:
                lines.append(f"- **[{c.repo_name}]** {c.subject} (`{c.sha}`, +{c.insertions}/-{c.deletions})")
        return "\n".join(lines) + "\n"

    en_titles = {k: label for k, label, _ in _CATEGORY_RULES}
    en_titles["other"] = "Other Changes"
    lines.append(f"# Weekly Impact & Brag Doc ({report.since[:10]} to {report.until[:10]})")
    lines.append("")
    lines.append(
        f"- Active repos: **{len(report.active_repos)}** / {len(report.repos)}\n"
        f"- Output: **{report.total_commits}** commits (`+{report.total_insertions} / -{report.total_deletions}` lines)"
    )
    for key in ("feat", "fix", "refactor", "docs", "other"):
        items = buckets[key]
        if not items:
            continue
        lines.append("")
        lines.append(f"## {en_titles[key]} ({len(items)})")
        for c in items:
            lines.append(f"- **[{c.repo_name}]** {c.subject} (`{c.sha}`, +{c.insertions}/-{c.deletions})")
    return "\n".join(lines) + "\n"
