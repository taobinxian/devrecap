# devrecap 海外 + 国内冷启动发布文案包（Launch Kit）

> 目标：14 天内验证首笔真实美元付费（海外 Creem/Gumroad $14.9 买断）与首笔人民币付费（国内 ¥29.9 Skill / ¥99 代配）。

---

## 1. Product Hunt 首发文案

- **Name**: `devrecap`
- **Tagline (<= 60 chars)**: `Local-first daily standups & brag docs from multi-repo Git`
- **Topics**: `Developer Tools`, `Productivity`, `Open Source`, `Artificial Intelligence`
- **Maker First Comment**:
  > Hey Product Hunt!
  >
  > I juggle 4–6 local Git repos every day using Claude Code, Codex, and Cursor. Every evening I was burning 20 minutes digging through `git log` and half-finished branches just to write a standup or weekly update.
  >
  > So I built **devrecap** — a zero-dependency, 100% local Python CLI + universal `SKILL.md` that works across Claude Code, Codex, Cursor, and Antigravity:
  > - Scans multiple repos at once (commits, diff stats, uncommitted WIP files, optional notes)
  > - Redacts common API keys/tokens/IPs before emitting anything
  > - Outputs clean Daily Standups, Weekly Brag Docs, or JSON in English or Chinese
  > - Zero cloud uploads, zero telemetry
  >
  > The core CLI + Skill is open-source (MIT). I'm also building a $14.9 one-time Pro Pack with local AI session digest merging and automated `CLAUDE.md` pitfall extraction.
  >
  > Would love your feedback: what's the most annoying part of your weekly engineering recap?

---

## 2. Show HN / Reddit (`r/ClaudeAI`, `r/cursor`, `r/SideProject`) 帖子草稿

- **Title**: `Show HN: Devrecap – Zero-dependency local CLI + SKILL.md for multi-repo daily standups and brag docs`
- **Body**:
  > I built a small local-first CLI and universal `SKILL.md` (works in Claude Code, Codex, and Cursor) to stop manually reconstructing daily standups across multiple repos.
  >
  > What it does:
  > - Walks one or more workspace folders, grabs commits + shortstat + dirty WIP files
  > - Merges optional local scratch notes
  > - Runs regex secret/IP redaction locally before printing Markdown or JSON
  > - Zero pip dependencies (pure Python 3.9+ stdlib + git), zero cloud upload
  >
  > Repo: `<GITHUB_URL>`
  >
  > Curious how other multi-repo devs handle end-of-day recaps and promotion brag docs without sending private commit histories to third-party SaaS tools.

---

## 3. X (Twitter) 首发短推（Build in Public）

> I got tired of spending 20 min every evening reconstructing what I shipped across 5 Git repos.
>
> Built `devrecap` in a weekend:
> - Zero-dependency Python CLI + universal `SKILL.md` (Claude Code / Codex / Cursor)
> - Multi-repo commits + WIP + secret redaction
> - 100% local, zero cloud upload
> - Outputs Standup, Weekly Brag Doc, or JSON
>
> Free & MIT on GitHub: `<GITHUB_URL>`
> (Pro pack w/ AI session digest + launchd templates: $14.9 one-time)

---

## 4. Creem / Gumroad SKU 商品页文案（$14.9 One-Time）

- **Product Title**: `devrecap Pro — Local AI Coding Daily Recap & Brag Doc Pack`
- **Price**: `$14.90` (One-time payment, lifetime updates for v1.x)
- **Refund Policy**: `14-day no-questions-asked refund`
- **Bullet Points**:
  - Works locally with Claude Code, OpenAI Codex, Cursor, and Antigravity
  - Turn messy multi-repo Git histories into crisp Daily Standups & Weekly Promotion Brag Docs
  - Built-in secret/token/IP scrubber — nothing leaves your laptop
  - Includes EN/ZH standup templates, brag-doc categorization, and macOS/Linux auto-schedule config

---

## 5. 国内 3 人盲测话术（微信私发同行/前同事）

> 哥们，我把自己每天用的「多仓 Git 自动生成日报/周报 Skill」剥离干净做成开源通用版了（支持 Claude Code / Codex / Cursor，纯本地不传云端，自动脱敏密钥）。
> 想找 3 个每天开多个仓库的朋友帮我盲测一下：我不做口头解释，你按 README 跑一遍看能不能 3 分钟内生成今天的日报/周报。跑通觉得真省事，给我发个 19.9 体验红包当支持；不好用或卡壳直接跟我说哪步难用，一分不收。链接发你？
