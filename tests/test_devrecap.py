"""Unit and integration tests for devrecap."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from devrecap.cli import main
from devrecap.collector import build_scan_report
from devrecap.formatter import format_report
from devrecap.redactor import redact_text


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True)


class DevRecapTests(unittest.TestCase):
    def test_redactor_scrubs_secrets_and_ips(self) -> None:
        raw = "fix auth token=supersecret123456 with key sk-1234567890abcdefghij on 192.168.1.42"
        cleaned = redact_text(raw)
        self.assertNotIn("supersecret123456", cleaned)
        self.assertNotIn("sk-1234567890abcdefghij", cleaned)
        self.assertNotIn("192.168.1.42", cleaned)
        self.assertIn("[REDACTED_API_KEY]", cleaned)
        self.assertIn("[REDACTED_IP]", cleaned)

    def test_multi_repo_scan_and_formatters(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            workspace = Path(tmp)
            repo_a = workspace / "api-service"
            repo_b = workspace / "web-app"
            repo_a.mkdir()
            repo_b.mkdir()

            for repo in (repo_a, repo_b):
                _git(repo, "init")
                _git(repo, "config", "user.name", "Test Dev")
                _git(repo, "config", "user.email", "dev@example.com")

            (repo_a / "app.py").write_text("print('hello')\n", encoding="utf-8")
            _git(repo_a, "add", "app.py")
            _git(repo_a, "commit", "-m", "feat: add health endpoint")

            (repo_b / "index.ts").write_text("export const ok = true;\n", encoding="utf-8")
            _git(repo_b, "add", "index.ts")
            _git(repo_b, "commit", "-m", "fix: prevent double submit on checkout")
            (repo_b / "draft.md").write_text("wip\n", encoding="utf-8")

            note_file = workspace / "notes.md"
            note_file.write_text("- Reviewed API latency metrics\n", encoding="utf-8")

            report = build_scan_report(roots=[workspace], days=2, note_files=[note_file])
            self.assertEqual(len(report.repos), 2)
            self.assertEqual(report.total_commits, 2)
            self.assertEqual(len(report.notes), 1)

            en_standup = format_report(report, style="standup", lang="en")
            self.assertIn("# Daily Engineering Recap", en_standup)
            self.assertIn("feat: add health endpoint", en_standup)
            self.assertIn("draft.md", en_standup)

            zh_brag = format_report(report, style="brag", lang="zh")
            self.assertIn("核心交付 / 新功能", zh_brag)
            self.assertIn("缺陷修复与稳定性", zh_brag)

            as_json = json.loads(format_report(report, style="json"))
            self.assertEqual(len(as_json["repos"]), 2)

            out_file = workspace / "out" / "recap.md"
            rc = main(["scan", "--root", str(workspace), "--days", "2", "--out", str(out_file)])
            self.assertEqual(rc, 0)
            self.assertTrue(out_file.exists())
            self.assertIn("api-service", out_file.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
