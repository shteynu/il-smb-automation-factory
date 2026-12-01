"""Детерминированная машина состояний и инспектор границ для `il-smb-automation-factory`.

Работает на чистом Python 3 (stdlib) без внешних зависимостей.
Автоматически подгружает пользовательские правила из `local/mcp-rules.json`
(вне Git) и применяет их поверх правил ядра.
"""

from __future__ import annotations

import json
import re
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent

VALID_PHASES = (
    "INIT",
    "DISCOVERY",
    "DRAFT_PROPOSED",
    "DRAFT_APPROVED",
    "AUDITED",
    "PASSED",
)

VALID_TIERS = ("tier_-1", "tier_0", "tier_1", "tier_2", "tier_3")


@dataclass
class SessionState:
    session_id: str
    language: str
    capability_mode: str
    phase: str = "INIT"
    discovery: dict[str, Any] = field(default_factory=dict)
    detected_flags: list[str] = field(default_factory=list)
    draft_plan: dict[str, Any] = field(default_factory=dict)
    domain_audit: dict[str, Any] = field(default_factory=dict)
    last_audit_result: dict[str, Any] = field(default_factory=dict)


class InspectorEngine:
    """Хранит состояние сессий и применяет жёсткие гейты ядра + `local/mcp-rules.json`."""

    def __init__(self, repo_root: Path = REPO_ROOT) -> None:
        self.repo_root = Path(repo_root)
        self.sessions: dict[str, SessionState] = {}

    def _load_local_rules(self) -> dict[str, Any]:
        rules_path = self.repo_root / "local" / "mcp-rules.json"
        if not rules_path.is_file():
            return {}
        try:
            data = json.loads(rules_path.read_text(encoding="utf-8"))
            return data if isinstance(data, dict) else {}
        except json.JSONDecodeError as exc:
            return {"_load_error": f"Ошибка чтения local/mcp-rules.json: {exc}"}

    def get_local_customizations(self) -> dict[str, Any]:
        """Возвращает список активных локальных файлов пользователя из `local/`."""
        local_dir = self.repo_root / "local"
        active_files: list[str] = []
        if local_dir.is_dir():
            for name in ("overrides.md", "guardrails.md", "mcp-rules.json"):
                if (local_dir / name).is_file():
                    active_files.append(f"local/{name}")
            domains_dir = local_dir / "domains"
            if domains_dir.is_dir():
                for p in sorted(domains_dir.glob("*.md")):
                    if not p.name.endswith(".example.md") and p.name != "_template.md":
                        active_files.append(f"local/domains/{p.name}")

        rules = self._load_local_rules()
        return {
            "local_dir": str(local_dir),
            "active_files": active_files,
            "mcp_rules_active": bool(rules),
            "mcp_rules": rules,
            "policy": (
                "Любые локальные правки и усиления пользователя должны записываться "
                "только в папку local/ (вне Git). Редактировать ядро под пользователя запрещено."
            ),
        }

    def _get_session(self, session_id: str) -> SessionState:
        if session_id not in self.sessions:
            raise ValueError(
                f"Сессия '{session_id}' не найдена. Сначала вызовите start_session."
            )
        return self.sessions[session_id]

    @staticmethod
    def _detect_israel_flags(discovery: dict[str, Any]) -> list[str]:
        blob = " ".join(
            [
                str(discovery.get("business_type", "")),
                str(discovery.get("industry", "")),
                str(discovery.get("pain_point", "")),
                " ".join(discovery.get("current_tools", [])),
                " ".join(discovery.get("special_factors", [])),
            ]
        ).lower()

        flags: list[str] = []
        if any(k in blob for k in ("осек патур", "עוסק פטור", "osek patur", "осек заир", "עוסק זעיר")):
            flags.append("osek_patur_tax_rules")
        if any(k in blob for k in ("подарок", "מתנה", "foreign gift", "из-за границы", "из за границы")):
            flags.append("foreign_gift_isolation")
        if any(k in blob for k in ("супруг", "жена", "муж", "בן זוג", "בת זוג", "spouse")):
            flags.append("spouse_joint_1301")
        if any(k in blob for k in ("пенси", "פנסי", "pension")):
            flags.append("pension_dec31_deadline")
        if any(k in blob for k in ("whatsapp", "ватсап", "рассыл", "sms", "спам")):
            flags.append("israel_anti_spam_whatsapp")
        if any(k in blob for k in ("нет сервиса квитанций", "никакой", "бумажн", "no invoicing")):
            flags.append("needs_certified_receipts")
        return flags

    def start_session(
        self,
        language: str = "ru",
        capability_mode: str = "mode_a_full_agentic",
    ) -> dict[str, Any]:
        session_id = f"il-smb-{uuid.uuid4().hex[:8]}"
        state = SessionState(
            session_id=session_id,
            language=language,
            capability_mode=capability_mode,
        )
        self.sessions[session_id] = state
        local_info = self.get_local_customizations()
        return {
            "session_id": session_id,
            "phase": state.phase,
            "next_required_tool": "record_discovery",
            "local_customizations": local_info,
            "reminder": (
                "Начните Фазу 1 (Бизнес-интервью): задавайте не более 2-3 коротких вопросов "
                "за ход, без техжаргона. Переход к черновику плана запрещён до record_discovery."
            ),
        }

    def record_discovery(
        self,
        session_id: str,
        business_type: str,
        industry: str,
        pain_point: str,
        monthly_volume: str,
        current_tools: list[str],
        budget_nis_monthly: float,
        implementation_mode: str,
        human_sms_boundary_confirmed: bool,
        special_factors: list[str] | None = None,
    ) -> dict[str, Any]:
        state = self._get_session(session_id)
        missing: list[str] = []
        for field_name, val in (
            ("business_type", business_type),
            ("industry", industry),
            ("pain_point", pain_point),
            ("monthly_volume", monthly_volume),
            ("implementation_mode", implementation_mode),
        ):
            if not str(val).strip():
                missing.append(field_name)

        if budget_nis_monthly < 0:
            missing.append("budget_nis_monthly (>= 0)")

        if missing:
            return {
                "status": "BLOCKED",
                "phase": state.phase,
                "reason": f"Не заполнены обязательные поля интервью: {', '.join(missing)}.",
            }

        if not human_sms_boundary_confirmed:
            return {
                "status": "BLOCKED",
                "phase": state.phase,
                "reason": (
                    "Владелец бизнеса должен явно подтвердить границу безопасности: "
                    "вход по SMS/паролям (банки, Gov.il) и критичные финальные действия "
                    "всегда выполняет человек."
                ),
            }

        discovery = {
            "business_type": business_type.strip(),
            "industry": industry.strip(),
            "pain_point": pain_point.strip(),
            "monthly_volume": monthly_volume.strip(),
            "current_tools": list(current_tools),
            "budget_nis_monthly": float(budget_nis_monthly),
            "implementation_mode": implementation_mode.strip(),
            "human_sms_boundary_confirmed": True,
            "special_factors": list(special_factors or []),
        }
        state.discovery = discovery
        state.detected_flags = self._detect_israel_flags(discovery)
        state.phase = "DISCOVERY"

        return {
            "status": "OK",
            "session_id": session_id,
            "phase": state.phase,
            "detected_israel_flags": state.detected_flags,
            "next_required_tool": "propose_draft_plan",
            "guidance": (
                "Интервью зафиксировано. Подготовьте Черновик плана v1 по правилу "
                "Бритвы Оккама (минимально достаточный Tier) и вызовите propose_draft_plan."
            ),
        }

    def propose_draft_plan(
        self,
        session_id: str,
        tier: str,
        summary: str,
        tier3_justification: str = "",
        uses_chrome_human_login: bool = False,
        mcp_connectors: list[str] | None = None,
    ) -> dict[str, Any]:
        state = self._get_session(session_id)
        if state.phase not in ("DISCOVERY", "DRAFT_PROPOSED"):
            return {
                "status": "BLOCKED",
                "phase": state.phase,
                "reason": "Нельзя предлагать Черновик плана v1 до завершения Фазы 1 (record_discovery).",
            }

        if tier not in VALID_TIERS:
            return {
                "status": "BLOCKED",
                "phase": state.phase,
                "reason": f"Неизвестный уровень решения '{tier}'. Допустимые: {', '.join(VALID_TIERS)}.",
            }

        if tier == "tier_3" and len(tier3_justification.strip()) < 40:
            return {
                "status": "BLOCKED",
                "phase": state.phase,
                "reason": (
                    "Нарушено правило Бритвы Оккама: для выбора tier_3 (автономный/мультиагент) "
                    "необходимо развёрнутое обоснование (>= 40 символов), почему Tier 0-2 не справятся "
                    "и кто будет поддерживать систему."
                ),
            }

        state.draft_plan = {
            "tier": tier,
            "summary": summary.strip(),
            "tier3_justification": tier3_justification.strip(),
            "uses_chrome_human_login": bool(uses_chrome_human_login),
            "mcp_connectors": list(mcp_connectors or []),
        }
        state.phase = "DRAFT_PROPOSED"

        return {
            "status": "OK",
            "session_id": session_id,
            "phase": state.phase,
            "next_required_tool": "approve_draft_plan",
            "stop_gate": (
                "СТОП-ЛИНИЯ: покажите Черновик v1 владельцу и дождитесь его явного "
                "подтверждения («утверждаю»). Не запускайте Фазу 3 без approve_draft_plan."
            ),
        }

    def approve_draft_plan(
        self,
        session_id: str,
        user_confirmation_text: str,
    ) -> dict[str, Any]:
        state = self._get_session(session_id)
        if state.phase != "DRAFT_PROPOSED":
            return {
                "status": "BLOCKED",
                "phase": state.phase,
                "reason": "Сначала необходимо зафиксировать черновик плана (propose_draft_plan).",
            }
        if not user_confirmation_text.strip():
            return {
                "status": "BLOCKED",
                "phase": state.phase,
                "reason": "Требуется текст подтверждения от пользователя.",
            }

        state.phase = "DRAFT_APPROVED"
        mandates = [
            "Роль 1 (Рынок и MCP Израиля): проверить локальные SaaS, актуальные цены в ₪ (с учётом НДС) и безопасные MCP-коннекторы.",
            "Роль 2 (Риски и законы Израиля): проверить חוק הספאם, תיקון 13, WhatsApp Business API, налоговые лимиты/режимы и операционные ловушки отрасли.",
            "Роль 3 (Своё vs Готовое и ROI): сравнить 12-месячный бюджет в ₪ (вручную vs готовый сервис/специалист vs наш план).",
        ]
        if "osek_patur_tax_rules" in state.detected_flags:
            mandates.append(
                "Спецпроверка עוסק פטור: проверить актуальную תקרת עוסק פטור текущего года и применимость режима עוסק זעיר (авто-30% расходов без сбора чеков)."
            )

        return {
            "status": "OK",
            "session_id": session_id,
            "phase": state.phase,
            "next_required_tool": "record_domain_audit",
            "phase3_mandates": mandates,
            "detected_israel_flags": state.detected_flags,
        }

    def record_domain_audit(
        self,
        session_id: str,
        researched_sources: list[str],
        israel_alternatives: list[str],
        compliance_findings: list[str],
        recommended_changes_diff: list[str],
        offline_mode: bool = False,
    ) -> dict[str, Any]:
        state = self._get_session(session_id)
        if state.phase not in ("DRAFT_APPROVED", "AUDITED"):
            return {
                "status": "BLOCKED",
                "phase": state.phase,
                "reason": "Фаза 3 (Отраслевая экспертиза) доступна только после утверждения черновика (approve_draft_plan).",
            }

        violations: list[str] = []
        if not offline_mode and len([s for s in researched_sources if str(s).strip()]) < 2:
            violations.append(
                "Evidence Gate: укажите минимум 2 проверенных источника/домена из живого веб-поиска (или включите offline_mode=true с явной маркировкой)."
            )
        if len([a for a in israel_alternatives if str(a).strip()]) < 1:
            violations.append(
                "Требуется минимум 1 сравнение с готовым израильским сервисом или локальным специалистом (Build-vs-Buy)."
            )
        if len([c for c in compliance_findings if str(c).strip()]) < 1:
            violations.append(
                "Укажите минимум 1 проверенный отраслевой/юридический риск по Израилю."
            )

        if violations:
            return {
                "status": "BLOCKED",
                "phase": state.phase,
                "violations": violations,
            }

        state.domain_audit = {
            "researched_sources": list(researched_sources),
            "israel_alternatives": list(israel_alternatives),
            "compliance_findings": list(compliance_findings),
            "recommended_changes_diff": list(recommended_changes_diff),
            "offline_mode": bool(offline_mode),
        }
        state.phase = "AUDITED"

        return {
            "status": "OK",
            "session_id": session_id,
            "phase": state.phase,
            "next_required_tool": "audit_blueprint",
            "guidance": (
                "Отраслевая экспертиза зафиксирована. Покажите пользователю Diff (v1 -> v2), "
                "согласуйте финальные параметры и прогоните план через audit_blueprint."
            ),
        }

    def audit_blueprint(
        self,
        session_id: str,
        final_tier: str,
        estimated_monthly_cost_nis: float,
        blueprint_text: str,
        has_human_in_the_loop: bool,
        has_fallback_plan: bool,
        has_business_passport: bool,
        has_build_pack: bool,
        uses_bank_credential_scraper: bool = False,
        auto_submits_to_gov: bool = False,
        asks_for_user_sms_or_passwords: bool = False,
        sends_customer_outreach: bool = False,
        has_opt_in_and_unsubscribe: bool = False,
        has_shabbat_quiet_window: bool = False,
    ) -> dict[str, Any]:
        state = self._get_session(session_id)
        if state.phase not in ("AUDITED", "PASSED"):
            return {
                "status": "BLOCKED",
                "phase": state.phase,
                "violations": [
                    "Нельзя финализировать план до завершения Фазы 3 (record_domain_audit)."
                ],
            }

        violations: list[str] = []
        warnings: list[str] = []
        text_lower = blueprint_text.lower()
        local_rules = self._load_local_rules()

        if "_load_error" in local_rules:
            warnings.append(local_rules["_load_error"])

        if final_tier not in VALID_TIERS:
            violations.append(f"Некорректный final_tier: {final_tier}")

        # 1. Базовые нерушимые инварианты безопасности
        if not has_human_in_the_loop:
            violations.append("Отсутствует Human-in-the-Loop (подтверждение критичных действий человеком).")
        if not has_fallback_plan:
            violations.append("Отсутствует план отката (Fallback), если ИИ или сервис временно недоступен.")
        if not has_business_passport:
            violations.append("Отсутствует Бизнес-паспорт решения (Часть 1 для владельца без техжаргона).")
        if not has_build_pack:
            violations.append("Отсутствует Universal Build Pack (Часть 2 для сборки/подрядчика).")
        if uses_bank_credential_scraper:
            violations.append(
                "ЗАПРЕЩЕНО рекомендовать нетехническому SMB банковские скраперы с хранением паролей. "
                "Используйте Chrome с ручным входом владельца по SMS."
            )
        if auto_submits_to_gov:
            violations.append(
                "ЗАПРЕЩЕНА автономная отправка отчётов в רשות המסים / Gov.il. "
                "Агент готовит только черновик и карту полей; кнопку «Подать» нажимает человек."
            )
        if asks_for_user_sms_or_passwords:
            violations.append(
                "ЗАПРЕЩЕНО запрашивать у владельца пароли или SMS-коды в чате."
            )

        # 2. Израильский комплаенс для рассылок
        if sends_customer_outreach:
            if not has_opt_in_and_unsubscribe:
                violations.append(
                    "Нарушение חוק הספאם (ст. 30А): для рассылок/сообщений клиентам обязательны "
                    "явное согласие (opt-in) и механизм отписки (הסר / СТОП)."
                )
            if local_rules.get("require_shabbat_quiet_window_for_outreach") and not has_shabbat_quiet_window:
                violations.append(
                    "Локальное правило (local/mcp-rules.json): для рассылок клиентам обязательно "
                    "«тихое окно» на Шаббат и израильские праздники."
                )
            elif not has_shabbat_quiet_window:
                warnings.append(
                    "Рекомендуется добавить настройку «тихого окна» на Шаббат и праздники (שבת וחגים)."
                )

        # 3. Специфические израильские инварианты из флагов интервью
        if "foreign_gift_isolation" in state.detected_flags:
            if not any(k in text_lower for k in ("подарок", "מתנה", "foreign-gift", "gift")):
                violations.append(
                    "В интервью указан подарок из-за границы, но в плане не описана его изоляция "
                    "от оборота бизнеса и папка доказательств для банка/הצהרת הון."
                )

        if "osek_patur_tax_rules" in state.detected_flags:
            if not any(k in text_lower for k in ("עוסק זעיר", "30%", "30 %", "осек заир")):
                warnings.append(
                    "Для עוסק פטור рекомендуется явно зафиксировать проверку порога 30% расходов (режим עוסק זעיר)."
                )

        # 4. Проверка бюджета (пользовательский бюджет + локальный потолок из local/mcp-rules.json)
        user_budget = state.discovery.get("budget_nis_monthly")
        if user_budget is not None and estimated_monthly_cost_nis > float(user_budget) and float(user_budget) > 0:
            warnings.append(
                f"Оценочная стоимость ({estimated_monthly_cost_nis} ₪/мес) превышает ориентир владельца "
                f"({user_budget} ₪/мес) — обоснуйте окупаемость или упростите стек."
            )

        local_max_budget = local_rules.get("max_monthly_budget_nis")
        if isinstance(local_max_budget, (int, float)) and estimated_monthly_cost_nis > float(local_max_budget):
            violations.append(
                f"Локальное правило (local/mcp-rules.json): ежемесячная стоимость "
                f"({estimated_monthly_cost_nis} ₪/мес) превышает локальный лимит ({local_max_budget} ₪/мес)."
            )

        # 5. Пользовательские запрещённые паттерны из local/mcp-rules.json
        for rule in local_rules.get("forbidden_patterns", []):
            pattern = rule.get("pattern")
            reason = rule.get("reason", "Нарушено локальное правило запрещённого паттерна.")
            if pattern and re.search(pattern, blueprint_text, flags=re.IGNORECASE):
                violations.append(f"Локальное правило ({pattern}): {reason}")

        # 6. Обязательные элементы чеклиста из local/mcp-rules.json
        checklist_map = {
            "human_in_the_loop": has_human_in_the_loop,
            "fallback_plan": has_fallback_plan,
            "business_passport": has_business_passport,
            "build_pack": has_build_pack,
            "shabbat_quiet_window": has_shabbat_quiet_window,
        }
        for item in local_rules.get("required_checklist_items", []):
            if item in checklist_map and not checklist_map[item]:
                violations.append(
                    f"Локальное правило (local/mcp-rules.json): не выполнен обязательный пункт '{item}'."
                )

        status = "PASS" if not violations else "BLOCKED"
        if status == "PASS":
            state.phase = "PASSED"

        result = {
            "status": status,
            "session_id": session_id,
            "phase": state.phase,
            "violations": violations,
            "warnings": warnings,
            "local_rules_applied": bool(local_rules),
        }
        state.last_audit_result = result
        return result
