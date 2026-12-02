# devrecap

**Local-first daily standup, weekly recap, and brag-doc generator for developers using Claude Code, Codex, Cursor, and multi-repo Git workflows.**

Stop spending 20–30 minutes every evening reconstructing what you shipped across 5 repositories. `devrecap` scans your local Git history, diff stats, uncommitted WIP files, and optional scratch notes — with built-in secret redaction and **zero cloud uploads** — and renders crisp English or Chinese standups, weekly impact summaries, or JSON for your AI coding agent.

## Why devrecap?

- **Zero dependencies, 100% local**: Pure Python standard library (`>= 3.9`) + `git`. Your code and commit messages never leave your machine.
- **Multi-repo native**: Point it at `~/projects` and get a unified view across every active repo, branch, and dirty working tree.
- **Built-in secret redactor**: Automatically scrubs common API keys (`sk-...`, `ghp_...`, `AKIA...`), `token=...`, and IPv4 addresses before output.
- **Works as a CLI AND a universal Agent Skill**: Drop `SKILL.md` into Claude Code, OpenAI Codex, Cursor, or Antigravity and just ask *"generate my daily standup"*.

## Quick Start (30 seconds)

```bash
git clone https://github.com/<your-handle>/devrecap.git
cd devrecap

# Check environment
python3 -m devrecap doctor

# Scan current directory (last 24h)
python3 -m devrecap scan --root . --days 1

# Scan multiple workspaces in Chinese + weekly brag doc
python3 -m devrecap scan --root ~/projects --days 7 --style brag --lang zh

# Output structured JSON for custom agent prompts
python3 -m devrecap scan --root ~/projects --days 1 --style json
```

Install the `SKILL.md` into Claude Code / Codex / `~/.agents/skills`:

```bash
chmod +x install.sh && ./install.sh
```

## Example Output

```markdown
# Daily Engineering Recap (2026-12-01 to 2026-12-02)

> Scanned **4** repos (**2** active) — **5** commits (`+412 / -89` lines).

## Done
### `api-service` (`feat/billing-webhook`)
- `a1b2c3d` feat: add Stripe webhook signature verifier (+184/-12, 3f)
- `d4e5f6a` fix: prevent duplicate retry on timeout (+45/-9, 2f)

## In Progress (Uncommitted)
- `web-app` (2 pending): M src/app/pricing/page.tsx, ?? src/lib/checkout.ts

## Next
- Wrap up uncommitted work in `web-app` and run verification checks.
```

## Free Core vs Pro Pack ($14.9 One-Time)

| Feature | Free Core (MIT) | Pro Pack ($14.9 One-Time) |
| :--- | :---: | :---: |
| Multi-repo Git commit + diff-stat scanner | Yes | Yes |
| Built-in secret/IP redactor | Yes | Yes |
| Standup & Weekly Brag Doc (EN / ZH) + JSON | Yes | Yes |
| Universal `SKILL.md` (Claude Code / Codex / Cursor) | Yes | Yes |
| Local Claude Code / Codex / Cursor session digest merger | — | Planned Pro |
| Executive / Manager / Promotion Brag-Doc templates | — | Planned Pro |
| Automated `CLAUDE.md` / `AGENTS.md` pitfall rule extractor | — | Planned Pro |
| Ready-to-run macOS `launchd` & Linux `cron` daily scheduler | Example included | Full Pack |

## License

MIT License — see [LICENSE](./LICENSE).
