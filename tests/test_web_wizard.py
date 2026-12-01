"""Сквозные HTTP-тесты для веб-витрины `web-wizard/app.py`."""

from __future__ import annotations

import importlib.util
import json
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
        self.server = web_app.create_server(host="127.0.0.1", port=0, repo_root=REPO_ROOT)
        self.port = self.server.server_address[1]
        self.base_url = f"http://127.0.0.1:{self.port}"
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=3)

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
            return err.code, json.loads(err.read().decode("utf-8"))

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

    def test_full_osek_patur_flow_hebrew_and_guardrail_block(self) -> None:
        s_code, start = self._post_json("/api/session/start", {"language": "he"})
        self.assertEqual(s_code, 200)
        sid = start["session_id"]

        d_code, disc = self._post_json(
            "/api/session/discovery",
            {
                "session_id": sid,
                "domain_key": "osek-patur",
                "business_type": "עוסק פטור",
                "industry": "osek-patur",
                "pain_point": "דוח שנתי ואיסוף קבלות",
                "monthly_volume": "15-50 операций в месяц",
                "current_tools": ["Gmail", "нет сервиса квитанций"],
                "budget_nis_monthly": 80,
                "implementation_mode": "MCP + Chrome",
                "human_sms_boundary_confirmed": True,
                "special_factors": ["супруг", "пенсия", "подарок из-за границы"],
                "expenses_under_30": True,
            },
        )
        self.assertEqual(d_code, 200)
        self.assertEqual(disc["recommended_tier"], "tier_2")

        a_code, audit = self._post_json(
            "/api/session/approve-and-audit",
            {"session_id": sid, "domain_key": "osek-patur", "confirmation": "מאשר"},
        )
        self.assertEqual(a_code, 200)
        self.assertEqual(audit["audit"]["status"], "OK")

        # Негативный тест: попытка включить банковский скрапер блокируется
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

        # Позитивный тест: безопасная финализация на иврите проходит PASS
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
        self.assertIn("דרכון עסקי לפתרון", ok_res["business_passport_md"])
        self.assertIn("Universal Build Pack", ok_res["build_pack_md"])
        self.assertIn("Sumit", ok_res["business_passport_md"])


if __name__ == "__main__":
    unittest.main()
