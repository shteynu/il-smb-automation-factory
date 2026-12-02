"""Сквозные HTTP-тесты для веб-витрины `web-wizard/app.py`."""

from __future__ import annotations

import importlib.util
import json
import re
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

_SPEC = importlib.util.spec_from_file_location(
    "web_wizard_app", REPO_ROOT / "web-wizard" / "app.py"
)
assert _SPEC and _SPEC.loader
web_app = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(web_app)


class TestWebWizard(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.tmp_root = Path(self.tmp_dir.name)
        (self.tmp_root / "local").mkdir(parents=True)
        self.server = web_app.create_server(host="127.0.0.1", port=0, repo_root=self.tmp_root)
        self.port = self.server.server_address[1]
        self.base_url = f"http://127.0.0.1:{self.port}"
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=3)
        self.tmp_dir.cleanup()

    def _get(self, path: str) -> tuple[int, str]:
        with urllib.request.urlopen(f"{self.base_url}{path}", timeout=5) as resp:
            return resp.status, resp.read().decode("utf-8")

    def _post_json(self, path: str, payload: dict) -> tuple[int, dict]:
        req = urllib.request.Request(
            f"{self.base_url}{path}",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=5) as resp:
                return resp.status, json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            try:
                return err.code, json.loads(err.read().decode("utf-8"))
            finally:
                err.close()

    def test_static_and_config_routes(self) -> None:
        status, html = self._get("/")
        self.assertEqual(status, 200)
        self.assertIn("Архитектор автоматизации", html)

        status_cfg, cfg_raw = self._get("/api/config")
        self.assertEqual(status_cfg, 200)
        cfg = json.loads(cfg_raw)
        domain_keys = [d["key"] for d in cfg["domains"]]
        self.assertEqual(
            set(domain_keys),
            {"osek-patur", "clinics-beauty", "local-services", "small-ecommerce"},
        )
        self.assertIn("last_verified", cfg)

    def test_native_hebrew_zero_cyrillic_plus_instant_artifacts_and_local_ui_rules(self) -> None:
        # 1. Сохраняем локальный лимит бюджета 50 ₪ через UI API (/api/local-settings)
        l_code, l_res = self._post_json(
            "/api/local-settings",
            {
                "max_monthly_budget_nis": 50,
                "require_shabbat_quiet_window_for_outreach": True,
                "forbid_vps_docker": True,
            },
        )
        self.assertEqual(l_code, 200)
        self.assertTrue((self.tmp_root / "local" / "mcp-rules.json").is_file())
        self.assertEqual(l_res["local_settings"]["max_monthly_budget_nis"], 50)

        # 2. Запускаем полный поток на иврите
        s_code, start = self._post_json("/api/session/start", {"language": "he"})
        self.assertEqual(s_code, 200)
        sid = start["session_id"]

        d_code, disc = self._post_json(
            "/api/session/discovery",
            {
                "session_id": sid,
                "language": "he",
                "domain_key": "osek-patur",
                "business_type": "עוסק פטור",
                "industry": "שירותים עצמאיים",
                "pain_point": "דוח שנתי ואיסוף קבלות",
                "monthly_volume": "15-50",
                "current_tools": ["Gmail"],
                "budget_nis_monthly": 50,
                "implementation_mode": "סוכן שולחני",
                "human_sms_boundary_confirmed": True,
                "special_factors": ["בן זוג", "פנסיה", "מתנה מחו\"ל"],
                "expenses_under_30": True,
            },
        )
        self.assertEqual(d_code, 200)
        self.assertEqual(disc["recommended_tier"], "tier_2")
        self.assertIsNone(re.search(r"[А-Яа-яЁё]", disc["recommended_reason"]))

        a_code, audit = self._post_json(
            "/api/session/approve-and-audit",
            {"session_id": sid, "language": "he", "domain_key": "osek-patur", "confirmation": "מאשר"},
        )
        self.assertEqual(a_code, 200)
        bm_blob = json.dumps(audit["benchmark"], ensure_ascii=False)
        self.assertIsNone(
            re.search(r"[А-Яа-яЁё]", bm_blob),
            msg="Ивритский бенчмарк не должен содержать русских букв",
        )

        # 3. Негативный тест: стоимость 120 ₪ блокируется локальным лимитом 50 ₪ из UI-панели!
        over_code, over_res = self._post_json(
            "/api/session/finalize",
            {
                "session_id": sid,
                "language": "he",
                "estimated_monthly_cost_nis": 120,
                "expenses_under_30": True,
            },
        )
        self.assertEqual(over_code, 422)
        self.assertEqual(over_res["status"], "BLOCKED")

        # 4. Негативный тест: банковский скрапер блокируется
        bad_code, bad_res = self._post_json(
            "/api/session/finalize",
            {
                "session_id": sid,
                "language": "he",
                "estimated_monthly_cost_nis": 0,
                "expenses_under_30": True,
                "uses_bank_credential_scraper": True,
            },
        )
        self.assertEqual(bad_code, 422)
        self.assertEqual(bad_res["status"], "BLOCKED")

        # 5. Позитивный тест: 0 ₪ проходит PASS, чистый иврит + .ics + .csv + шаблон письма дарителя
        ok_code, ok_res = self._post_json(
            "/api/session/finalize",
            {
                "session_id": sid,
                "language": "he",
                "estimated_monthly_cost_nis": 0,
                "expenses_under_30": True,
            },
        )
        self.assertEqual(ok_code, 200)
        self.assertEqual(ok_res["status"], "PASS")
        self.assertIsNone(
            re.search(r"[А-Яа-яЁё]", ok_res["business_passport_md"]),
            msg="Бизнес-паспорт на иврите не должен содержать кириллицы",
        )
        # Проверка «чистоты языка»: в клиентском Бизнес-паспорте нет техжаргона
        for jargon in ("MCP", "tier_2", "Tier ", "Diff", "Docker", "VPS", "JSON", "read-only", "opt-in", "API", "Build Pack"):
            self.assertNotIn(
                jargon,
                ok_res["business_passport_md"],
                msg=f"Технический термин '{jargon}' не должен попадать в Бизнес-паспорт владельца",
            )
        self.assertIsNotNone(ok_res["passport_data"])
        self.assertEqual(len(ok_res["passport_data"]["comparison_rows"]), 3)

        artifacts = ok_res["instant_artifacts"]
        self.assertIn("BEGIN:VCALENDAR", artifacts["ics"]["content"])
        self.assertIn("BEGIN:VEVENT", artifacts["ics"]["content"])
        self.assertTrue(artifacts["csv"]["content"].startswith("\ufeff"))
        self.assertIsNotNone(artifacts["gift_letter"])
        self.assertIn("Foreign Cash Gift Declaration", artifacts["gift_letter"]["content"])


if __name__ == "__main__":
    unittest.main()
