"""Тесты 1-клик установщика для всех десктопных агентов и метаданных `last_verified`."""

from __future__ import annotations

import importlib.util
import json
import re
import tempfile
import unittest
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

_SPEC = importlib.util.spec_from_file_location(
    "install_desktop_agent", REPO_ROOT / "scripts" / "install-desktop-agent.py"
)
assert _SPEC and _SPEC.loader
installer = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(installer)


class TestDesktopInstaller(unittest.TestCase):
    def test_install_all_desktop_agents_into_isolated_home(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            fake_home = Path(tmp) / "home"
            fake_home.mkdir()

            # Предварительно создаём существующий MCP-конфиг Claude, чтобы проверить безопасный merge
            claude_cfg = installer._claude_config_path(fake_home)
            claude_cfg.parent.mkdir(parents=True, exist_ok=True)
            claude_cfg.write_text(
                json.dumps({"mcpServers": {"existing-server": {"command": "echo"}}}),
                encoding="utf-8",
            )

            results = installer.run_install(
                targets=["all"], home=fake_home, repo_root=REPO_ROOT, dry_run=False
            )
            targets_done = {r["target"] for r in results}
            self.assertEqual(targets_done, {"antigravity", "claude", "codex", "cursor", "gemini"})

            # 1. Antigravity plugin bundle
            ag_dir = fake_home / ".gemini" / "config" / "plugins" / "il-smb-automation-factory"
            self.assertTrue((ag_dir / "plugin.json").is_file())
            self.assertTrue((ag_dir / "assets" / "logo.svg").is_file())
            self.assertTrue((ag_dir / "skills" / "il-smb-automation-factory" / "SKILL.md").is_file())
            self.assertTrue((ag_dir / "rules" / "AGENTS.md").is_file())
            ag_mcp = json.loads((ag_dir / "mcp_config.json").read_text(encoding="utf-8"))
            self.assertIn("il-smb-inspector", ag_mcp["mcpServers"])

            # 2. Claude Desktop merge + backup + .mcpb bundle
            merged_claude = json.loads(claude_cfg.read_text(encoding="utf-8"))
            self.assertIn("existing-server", merged_claude["mcpServers"])
            self.assertIn("il-smb-inspector", merged_claude["mcpServers"])
            self.assertTrue(claude_cfg.with_suffix(".json.bak").is_file())

            mcpb_out = Path(tmp) / "test.mcpb"
            installer.build_claude_mcpb(REPO_ROOT, output_path=mcpb_out, dry_run=False)
            with zipfile.ZipFile(mcpb_out, "r") as zf:
                names = set(zf.namelist())
                self.assertEqual(names, {"manifest.json", "server.py", "engine.py", "icon.svg"})

            # 3. Codex skill + idempotent config.toml
            self.assertTrue((fake_home / ".codex" / "skills" / "il-smb-automation-factory" / "SKILL.md").is_file())
            codex_toml = (fake_home / ".codex" / "config.toml").read_text(encoding="utf-8")
            self.assertIn("[mcp_servers.il-smb-inspector]", codex_toml)
            # Повторная установка не должна дублировать секцию
            installer.install_codex(fake_home, REPO_ROOT, dry_run=False)
            codex_toml_2 = (fake_home / ".codex" / "config.toml").read_text(encoding="utf-8")
            self.assertEqual(codex_toml_2.count("[mcp_servers.il-smb-inspector]"), 1)

            # 4. Cursor & Gemini
            cursor_cfg = json.loads((fake_home / ".cursor" / "mcp.json").read_text(encoding="utf-8"))
            self.assertIn("il-smb-inspector", cursor_cfg["mcpServers"])
            self.assertTrue((fake_home / ".gemini" / "skills" / "il-smb-automation-factory" / "SKILL.md").is_file())

    def test_israel_and_domain_files_have_last_verified_metadata(self) -> None:
        files = list((REPO_ROOT / "israel").glob("*.md")) + [
            p for p in (REPO_ROOT / "domains").glob("*.md") if p.name != "_template.md"
        ]
        self.assertGreaterEqual(len(files), 6)
        for path in files:
            text = path.read_text(encoding="utf-8")
            self.assertRegex(
                text,
                r"(?s)\A---\s*\n.*?last_verified:\s*\d{4}-\d{2}-\d{2}.*?\n---",
                msg=f"Файл {path.name} должен содержать frontmatter с last_verified",
            )


if __name__ == "__main__":
    unittest.main()
