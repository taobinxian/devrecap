# devrecap 海外 + 国内冷启动发布文案包（Launch Kit）

> 首发目标是请每天切换多个 Git 仓库的开发者试用免费开源 CLI，看看它能否省下整理站会和周报的时间。

---

## 1. Product Hunt 首发文案

- **Name**: `devrecap`
- **Tagline (<= 60 chars)**: `One local standup from all your Git repos`
- **Topics**: `Developer Tools`, `Productivity`, `Open Source`
- **Maker First Comment**:
  > Hey Product Hunt!
  >
  > Before writing a standup, I kept running `git log` and `git status` in each repo to remember what I’d finished and what was still open.
  >
  > I built **devrecap** to pull commits and uncommitted files from multiple repos into one Markdown recap. It also produces weekly summaries or JSON and automatically masks common API keys and tokens in commit subjects and status lines.
  >
  > It’s free and MIT-licensed. The CLI runs entirely on your machine with Python 3.9+ and Git. No extra packages or uploads.
  >
  > What still takes the longest when you write a standup across several repos?
  >
  > https://github.com/taobinxian/devrecap

---

## 2. Show HN / Reddit (`r/ClaudeAI`, `r/cursor`, `r/SideProject`) 帖子草稿

- **Title**: `Show HN: Devrecap turns commits and WIP across Git repos into a standup`
- **Body**:
  > I built devrecap because my standup started with the same loop every morning. Open each repo, check `git log` for what landed, then check `git status` for the work I hadn’t committed yet.
  >
  > `python3 -m devrecap scan --root ./projects` combines commits, diff stats, and uncommitted files into one recap. It also accepts local notes and can print JSON. It automatically masks common API keys, tokens, and IPv4 addresses in commit subjects, status lines, and notes.
  >
  > Here’s an excerpt from the terminal output for two demo repos.
  >
  > ```markdown
  > > Scanned **2** repos (**2** active) — **2** commits (`+4 / -1` lines).
  >
  > ## Done
  > ### `api` (`feat/health`)
  > - `27b1cc4` feat: add health endpoint (+2/-0, 1f)
  > ### `web` (`fix/checkout`)
  > - `16b3ea2` fix: prevent double submit (+2/-1, 1f)
  >
  > ## In Progress (Uncommitted)
  > - `web` (1 pending): ?? checkout.test.js
  > ```
  >
  > It’s free and MIT-licensed. Everything runs locally with Python 3.9+ and Git, with no extra packages or uploads.
  >
  > How do you keep track of unfinished work across repos when you write your standup?
  >
  > https://github.com/taobinxian/devrecap

---

## 3. X (Twitter) 首发短推（Build in Public）

> I built devrecap to stop opening every Git repo before standup.
>
> It collects commits and WIP into one Markdown recap and masks common API keys and tokens. Runs locally with just Python and Git.
>
> Free and MIT-licensed.
> https://github.com/taobinxian/devrecap

---

## 4. Creem / Gumroad SKU 商品页文案【预留草案·待收款页上线后启用】

- **Product Title**: `devrecap Pro — Git Standup & Weekly Brag Doc Pack`
- **Price**: `$14.90` (One-time payment, lifetime updates for v1.x)
- **Refund Policy**: `14-day no-questions-asked refund`
- **Bullet Points**:
  - Works locally with Claude Code, OpenAI Codex, Cursor, and Antigravity
  - Turn commits from several Git repos into a standup or weekly brag doc
  - Automatically mask common API keys, tokens, and IPv4 addresses in commit subjects, status lines, and notes
  - Includes English and Chinese standup templates and scheduling configs for macOS and Linux

---

## 5. 国内 3 人盲测话术（微信私发同行/前同事）

> 哥们，我把自己每天用的「多仓 Git 自动生成日报/周报 Skill」剥离干净做成开源通用版了（支持 Claude Code / Codex / Cursor，纯本地不传云端，自动脱敏密钥）。
> 想找 3 个每天开多个仓库的朋友帮我盲测一下：我不做口头解释，你按 README 跑一遍看能不能 3 分钟内生成今天的日报/周报。跑通觉得真省事，给我发个 19.9 体验红包当支持；不好用或卡壳直接跟我说哪步难用，一分不收。链接发你？
