"""Тесты сборщика standalone-промпта (ядро + локальные оверрайды из local/)."""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import importlib.util  # noqa: E402

_SPEC = importlib.util.spec_from_file_location(
    "build_standalone", REPO_ROOT / "scripts" / "build-standalone.py"
)
assert _SPEC and _SPEC.loader
build_standalone = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(build_standalone)


class TestBuildStandalone(unittest.TestCase):
    def test_build_core_without_local(self) -> None:
        text, included = build_standalone.build_prompt(
            repo_root=REPO_ROOT, include_local=False
        )
        self.assertIn("SKILL.md", included)
        self.assertIn("domains/osek-patur-annual-reporting.md", included)
        self.assertNotIn("---\nname: il-smb-automation-factory", text)
        self.assertIn("עוסק זעיר", text)
        self.assertFalse(any(item.startswith("local/") for item in included))

    def test_build_merges_local_overrides_automatically(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            shutil.copy2(REPO_ROOT / "SKILL.md", tmp_root / "SKILL.md")
            shutil.copytree(REPO_ROOT / "protocol", tmp_root / "protocol")
            shutil.copytree(REPO_ROOT / "israel", tmp_root / "israel")
            shutil.copytree(REPO_ROOT / "domains", tmp_root / "domains")

            local_dir = tmp_root / "local"
            (local_dir / "domains").mkdir(parents=True)
            (local_dir / "overrides.md").write_text(
                "## Моё кастомное усиление\nВсегда проверяй интеграцию с Bit.",
                encoding="utf-8",
            )
            (local_dir / "guardrails.md").write_text(
                "## Моя граница\nЛимит 50 ₪/мес.",
                encoding="utf-8",
            )
            (local_dir / "domains" / "dental-clinic.md").write_text(
                "# Плейбук: Стоматология в Израиле",
                encoding="utf-8",
            )
            (local_dir / "mcp-rules.json").write_text(
                json.dumps({"max_monthly_budget_nis": 50}, ensure_ascii=False),
                encoding="utf-8",
            )

            text, included = build_standalone.build_prompt(
                repo_root=tmp_root, include_local=True
            )
            self.assertIn("local/overrides.md", included)
            self.assertIn("local/guardrails.md", included)
            self.assertIn("local/domains/dental-clinic.md", included)
            self.assertIn("local/mcp-rules.json", included)
            self.assertIn("ЛОКАЛЬНЫЕ ПРАВКИ И УСИЛЕНИЯ ПОЛЬЗОВАТЕЛЯ", text)
            self.assertIn("Всегда проверяй интеграцию с Bit.", text)
            self.assertIn("Стоматология в Израиле", text)


if __name__ == "__main__":
    unittest.main()
