"""Тесты для MCP-инспектора: стейт-машина, израильский комплаенс, локальные правила и stdio JSON-RPC."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "mcp-inspector"))

from engine import InspectorEngine  # noqa: E402


class TestInspectorEngine(unittest.TestCase):
    def setUp(self) -> None:
        self.engine = InspectorEngine(repo_root=REPO_ROOT)

    def _advance_to_audited(self, engine: InspectorEngine) -> str:
        s = engine.start_session(language="ru", capability_mode="mode_a_full_agentic")
        sid = s["session_id"]
        res = engine.record_discovery(
            session_id=sid,
            business_type="עוסק פטור",
            industry="контрактные услуги / фриланс",
            pain_point="годовая отчётность и учёт доходов/расходов",
            monthly_volume="15-50 чеков в почте, до 10 квитанций",
            current_tools=["Gmail", "нет сервиса квитанций"],
            budget_nis_monthly=80,
            implementation_mode="сборка с ИИ-агентом (MCP + Chrome)",
            human_sms_boundary_confirmed=True,
            special_factors=["супруг", "пенсионные отчисления", "подарок из-за границы один раз"],
        )
        self.assertEqual(res["status"], "OK")
        self.assertIn("osek_patur_tax_rules", res["detected_israel_flags"])
        self.assertIn("foreign_gift_isolation", res["detected_israel_flags"])
        self.assertIn("spouse_joint_1301", res["detected_israel_flags"])

        draft = engine.propose_draft_plan(
            session_id=sid,
            tier="tier_2",
            summary="Базовый сервис квитанций + ИИ-ассистент через Gmail MCP и Chrome с входом человека.",
            uses_chrome_human_login=True,
            mcp_connectors=["gmail-mcp"],
        )
        self.assertEqual(draft["status"], "OK")

        approved = engine.approve_draft_plan(session_id=sid, user_confirmation_text="утверждаю")
        self.assertEqual(approved["status"], "OK")

        audited = engine.record_domain_audit(
            session_id=sid,
            researched_sources=["kolzchut.org.il", "greeninvoice.co.il", "slate.co.il"],
            israel_alternatives=["Sumit 0 ₪/мес", "Morning Basic 29 ₪/мес + НДС", "Бухгалтер 500-1200 ₪/год"],
            compliance_findings=[
                "Лимит עוסק פטור 2026 = 122,833 ₪",
                "Режим עוסק זעיר даёт авто-30% расходов без сбора чеков",
                "Подарок из-за границы изолировать от оборота",
            ],
            recommended_changes_diff=["Отключить парсинг 50 чеков при расходах < 30%", "Выбрать Sumit 0 ₪/мес"],
        )
        self.assertEqual(audited["status"], "OK")
        return sid

    def test_happy_path_osek_patur_passes(self) -> None:
        sid = self._advance_to_audited(self.engine)
        result = self.engine.audit_blueprint(
            session_id=sid,
            final_tier="tier_2",
            estimated_monthly_cost_nis=0,
            blueprint_text=(
                "Sumit 0 ₪/мес + режим עוסק זעיר (авто-30% расходов) + "
                "изоляция подарка из-за границы в 03-foreign-gift-shield/ + Chrome Human Login."
            ),
            has_human_in_the_loop=True,
            has_fallback_plan=True,
            has_business_passport=True,
            has_build_pack=True,
        )
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["phase"], "PASSED")
        self.assertEqual(result["violations"], [])

    def test_blocks_skipping_phases(self) -> None:
        sid = self.engine.start_session()["session_id"]
        draft = self.engine.propose_draft_plan(session_id=sid, tier="tier_1", summary="Сразу план")
        self.assertEqual(draft["status"], "BLOCKED")

        audit = self.engine.record_domain_audit(
            session_id=sid,
            researched_sources=["a.il", "b.il"],
            israel_alternatives=["Sumit"],
            compliance_findings=["Лимит"],
            recommended_changes_diff=["Правка"],
        )
        self.assertEqual(audit["status"], "BLOCKED")

    def test_blocks_unjustified_tier3_occam_razor(self) -> None:
        sid = self.engine.start_session()["session_id"]
        self.engine.record_discovery(
            session_id=sid,
            business_type="עוסק פטור",
            industry="услуги",
            pain_point="квитанции",
            monthly_volume="5 в месяц",
            current_tools=["Excel"],
            budget_nis_monthly=50,
            implementation_mode="сам без кода",
            human_sms_boundary_confirmed=True,
        )
        draft = self.engine.propose_draft_plan(
            session_id=sid,
            tier="tier_3",
            summary="Мультиагентная система из 5 агентов",
            tier3_justification="Круто звучит",
        )
        self.assertEqual(draft["status"], "BLOCKED")

    def test_blocks_dangerous_security_and_compliance_violations(self) -> None:
        sid = self._advance_to_audited(self.engine)
        result = self.engine.audit_blueprint(
            session_id=sid,
            final_tier="tier_2",
            estimated_monthly_cost_nis=0,
            blueprint_text="Авто-подача без описания изоляции",
            has_human_in_the_loop=True,
            has_fallback_plan=True,
            has_business_passport=True,
            has_build_pack=True,
            uses_bank_credential_scraper=True,
            auto_submits_to_gov=True,
            asks_for_user_sms_or_passwords=True,
            sends_customer_outreach=True,
            has_opt_in_and_unsubscribe=False,
        )
        self.assertEqual(result["status"], "BLOCKED")
        joined = " ".join(result["violations"])
        self.assertIn("банковские скраперы", joined)
        self.assertIn("автономная отправка", joined)
        self.assertIn("חוק הספאם", joined)
        self.assertIn("подарок из-за границы", joined)

    def test_local_mcp_rules_override_without_touching_core(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            local_dir = tmp_root / "local"
            local_dir.mkdir(parents=True)
            (local_dir / "mcp-rules.json").write_text(
                json.dumps(
                    {
                        "max_monthly_budget_nis": 50,
                        "require_shabbat_quiet_window_for_outreach": True,
                        "forbidden_patterns": [
                            {
                                "pattern": "docker|vps",
                                "reason": "Запрещён VPS/Docker для локального клиента.",
                            }
                        ],
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            local_engine = InspectorEngine(repo_root=tmp_root)
            sid = self._advance_to_audited(local_engine)
            res = local_engine.audit_blueprint(
                session_id=sid,
                final_tier="tier_2",
                estimated_monthly_cost_nis=120,
                blueprint_text="Разворачиваем Docker на VPS, подарок изолирован, עוסק זעיר.",
                has_human_in_the_loop=True,
                has_fallback_plan=True,
                has_business_passport=True,
                has_build_pack=True,
                sends_customer_outreach=True,
                has_opt_in_and_unsubscribe=True,
                has_shabbat_quiet_window=False,
            )
            self.assertEqual(res["status"], "BLOCKED")
            self.assertTrue(res["local_rules_applied"])
            joined = " ".join(res["violations"])
            self.assertIn("локальный лимит (50 ₪/мес)", joined)
            self.assertIn("VPS/Docker", joined)
            self.assertIn("Шаббат", joined)


class TestMCPStdioServer(unittest.TestCase):
    def test_stdio_jsonrpc_handshake_and_tool_call(self) -> None:
        server_path = REPO_ROOT / "mcp-inspector" / "server.py"
        requests = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {"name": "start_session", "arguments": {"language": "ru"}},
            },
        ]
        payload = "\n".join(json.dumps(r, ensure_ascii=False) for r in requests) + "\n"
        proc = subprocess.run(
            [sys.executable, str(server_path)],
            input=payload,
            text=True,
            capture_output=True,
            check=True,
            timeout=10,
        )
        lines = [json.loads(line) for line in proc.stdout.strip().splitlines() if line.strip()]
        self.assertEqual(len(lines), 3)  # notifications/initialized не возвращает ответ
        self.assertEqual(lines[0]["result"]["serverInfo"]["name"], "il-smb-inspector")

        tool_names = [t["name"] for t in lines[1]["result"]["tools"]]
        self.assertIn("audit_blueprint", tool_names)
        self.assertIn("get_local_customizations", tool_names)

        session_payload = json.loads(lines[2]["result"]["content"][0]["text"])
        self.assertTrue(session_payload["session_id"].startswith("il-smb-"))
        self.assertEqual(session_payload["next_required_tool"], "record_discovery")


if __name__ == "__main__":
    unittest.main()
