---
name: devrecap
description: Generate accurate daily engineering standups, weekly impact brag docs, and next-day plans from local multi-repo Git commits, uncommitted WIP changes, and optional notes. Works locally with zero cloud uploads. Use when the user asks for a daily report, standup update, weekly recap, brag doc, or end-of-day work summary.
---

# devrecap — Local-First Daily Standup & Work Recap Skill

Use this skill whenever the user asks to summarize their recent engineering work across one or more Git repositories (daily standup, weekly report, brag doc, or next-day plan).

## Execution Steps

1. **Locate workspace roots**
   - Default to the current working directory if the user does not specify repo paths.
   - If the user works across multiple repos under a parent folder (e.g. `~/dev`, `~/projects`), pass `--root <dir>` (repeatable).

2. **Collect grounded facts locally (no guessing)**
   - Run the bundled CLI directly with Python 3 (zero external dependencies):
     ```bash
     python3 -m devrecap scan --root "<path>" --days 1 --style standup --lang en
     ```
   - Useful options:
     - `--days 7 --style brag` for weekly impact / promotion evidence docs
     - `--lang zh` for Chinese output
     - `--author "<name-or-email>"` to filter only the user's commits in shared repos
     - `--note "<path-to-notes.md>"` to merge scratch notes
     - `--style json` when you want structured JSON to synthesize into custom Slack/Linear/email formats

3. **Synthesize cleanly without fluff**
   - Keep commit SHAs, repo names, and diff sizes factual.
   - Never fabricate completed tasks that are not in Git history or user notes.
   - Confirm sensitive secrets/tokens/IPs remain redacted (`devrecap` automatically scrubs common patterns before printing).
   - Group output into: **Done**, **In Progress (WIP)**, **Blockers / Decisions Needed**, and **Next**.
