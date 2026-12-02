# devrecap（中文说明）

**本地优先的多仓库 Git 日报、周报与绩效证据（Brag Doc）自动生成工具，同时兼容 Claude Code / Codex / Cursor / Antigravity 的通用 Agent Skill。**

每天并行切 3–5 个仓库写代码、调 Agent，下班写日报或周五写周报还要翻提交记录？`devrecap` 纯本地扫描你的多个 Git 仓库提交、改动行数、未提交工作区和可选随手笔记，自带敏感密钥/IP 脱敏，零第三方依赖、不上传任何代码，3 秒输出可直接发送的英文或中文站会简报、周度成果归档或结构化 JSON。

## 快速上手

```bash
# 检查本机 Python 与 Git
python3 -m devrecap doctor

# 扫描指定目录下最近 1 天的所有 Git 仓库（中文站会版）
python3 -m devrecap scan --root ~/projects --days 1 --style standup --lang zh

# 扫描最近 7 天生成周度绩效/成果归档（Brag Doc）
python3 -m devrecap scan --root ~/projects --days 7 --style brag --lang zh

# 合并本地随手笔记并输出到文件
python3 -m devrecap scan --root ~/projects --note ~/notes/today.md --out ~/daily-recap.md
```

安装为本机 Agent Skill（自动复制到 `~/.agents/skills/`、`~/.claude/skills/`、`~/.codex/skills/`）：

```bash
chmod +x install.sh && ./install.sh
```

安装后直接在 Claude Code / Codex / Cursor 里说「帮我生成今天的开发日报」或「整理本周工作复盘」即可自动触发。

## 隐私与安全边界

- 100% 本地离线运行，不连任何外部 API，不收集遥测数据。
- 输出前自动过滤常见 API Key（`sk-...`、`ghp_...`、`AKIA...`）、`token=`/`password=` 字段及 IPv4 地址。
- 完全去除了任何企业内部 IM 绑定，所有个人开发者与团队开箱即用。
