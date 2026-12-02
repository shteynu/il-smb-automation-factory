#!/usr/bin/env python3
"""Локальная веб-витрина (`web-wizard`) для нетехнических владельцев SMB в Израиле.

Работает поверх `mcp-inspector/engine.py` на чистом Python 3 (stdlib, 0 зависимостей).
Поддерживает 100% нативный русский, иврит (RTL) и английский, визуальный HTML/PDF
Бизнес-паспорт, скачивание `.ics`/`.csv` и графическую панель настроек `local/` (вне Git).
"""

from __future__ import annotations

import argparse
import json
import sys
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

WEB_DIR = Path(__file__).resolve().parent
REPO_ROOT = WEB_DIR.parent

sys.path.insert(0, str(REPO_ROOT / "mcp-inspector"))
sys.path.insert(0, str(WEB_DIR))

from artifacts import build_csv_tracker, build_gift_letter_template, build_ics_calendar  # noqa: E402
from benchmarks import (  # noqa: E402
    BENCHMARKS_LAST_VERIFIED,
    DOMAIN_BENCHMARKS,
    get_benchmark,
    get_tier_label,
    recommend_tier,
)
from engine import InspectorEngine  # noqa: E402

VPS_RULE_PATTERN = "vps|docker|kubernetes"


def read_local_ui_settings(repo_root: Path) -> dict[str, Any]:
    rules_path = repo_root / "local" / "mcp-rules.json"
    if not rules_path.is_file():
        return {
            "exists": False,
            "max_monthly_budget_nis": None,
            "require_shabbat_quiet_window_for_outreach": False,
            "forbid_vps_docker": False,
        }
    try:
        data = json.loads(rules_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        data = {}

    patterns = [r.get("pattern", "") for r in data.get("forbidden_patterns", []) if isinstance(r, dict)]
    return {
        "exists": True,
        "max_monthly_budget_nis": data.get("max_monthly_budget_nis"),
        "require_shabbat_quiet_window_for_outreach": bool(
            data.get("require_shabbat_quiet_window_for_outreach", False)
        ),
        "forbid_vps_docker": any("docker" in p or "vps" in p for p in patterns),
    }


def write_local_ui_settings(repo_root: Path, payload: dict[str, Any]) -> dict[str, Any]:
    local_dir = repo_root / "local"
    local_dir.mkdir(parents=True, exist_ok=True)
    rules_path = local_dir / "mcp-rules.json"

    existing: dict[str, Any] = {}
    if rules_path.is_file():
        try:
            loaded = json.loads(rules_path.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                existing = loaded
        except json.JSONDecodeError:
            existing = {}

    max_budget = payload.get("max_monthly_budget_nis")
    if max_budget in ("", None):
        existing.pop("max_monthly_budget_nis", None)
    else:
        existing["max_monthly_budget_nis"] = float(max_budget)

    existing["require_shabbat_quiet_window_for_outreach"] = bool(
        payload.get("require_shabbat_quiet_window_for_outreach", False)
    )

    forbidden = [
        r
        for r in existing.get("forbidden_patterns", [])
        if isinstance(r, dict) and r.get("pattern") != VPS_RULE_PATTERN
    ]
    if payload.get("forbid_vps_docker"):
        forbidden.append(
            {
                "pattern": VPS_RULE_PATTERN,
                "reason": "Локальное правило: не предлагать self-hosted инфраструктуру (VPS/Docker) нетехническому владельцу бизнеса.",
            }
        )
    existing["forbidden_patterns"] = forbidden

    rules_path.write_text(json.dumps(existing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return read_local_ui_settings(repo_root)


def render_blueprints(
    lang: str,
    domain_key: str,
    discovery: dict[str, Any],
    tier: str,
    estimated_cost_nis: float,
    benchmark: dict[str, Any],
    flags: list[str],
    local_info: dict[str, Any],
    expenses_under_30: bool = False,
) -> tuple[str, str, dict[str, Any]]:
    """Генерирует Markdown Бизнес-паспорта, Universal Build Pack и структуру для визуального HTML/PDF."""
    title = benchmark["title"]
    alt_lines = "\n".join(f"- {a}" for a in benchmark["alternatives"])
    comp_lines = "\n".join(f"- {c}" for c in benchmark["compliance"])
    diff_lines = "\n".join(f"- {d}" for d in benchmark["diff"])
    tools_str = ", ".join(discovery.get("current_tools") or ["—"])
    factors_str = ", ".join(discovery.get("special_factors") or ["—"])
    flags_str = ", ".join(flags) if flags else "standard_israel"
    local_active = ", ".join(local_info.get("active_files", [])) or "core only"

    extra_highlights: list[str] = []
    if domain_key == "osek-patur":
        if expenses_under_30:
            extra_highlights.append(
                {
                    "ru": "Режим עוסק זעיר (расходы < 30%): парсинг ежемесячных чеков отключён, Налоговая списывает 30% автоматически; для квитанций выбран бесплатный Sumit (0 ₪/мес).",
                    "he": "מסלול עוסק זעיר (הוצאות מתחת ל-30%): אין צורך באיסוף קבלות הוצאות חודשי — רשות המסים מכירה ב-30% אוטומטית; לקבלות נבחר Sumit חינמי (0 ₪ לחודש).",
                    "en": "Osek Zair track (expenses < 30%): monthly expense receipt scraping removed; Tax Authority grants 30% automatic deduction; free Sumit (0 ₪/mo) selected for receipts.",
                }[lang if lang in ("ru", "he", "en") else "ru"]
            )
        if "foreign_gift_isolation" in flags:
            extra_highlights.append(
                {
                    "ru": "Защита подарка из-за границы (מתנה מחו\"ל): перевод хранится в отдельной папке с письмом дарителя и никогда не включается в оборот бизнеса.",
                    "he": "הגנה על מתנה מחו\"ל: ההעברה נשמרת בתיקייה נפרדת עם מכתב הנותן ולעולם אינה נספרת כמחזור עסקי.",
                    "en": "Foreign Gift Shield: the transfer is kept in a separate folder with the donor letter and strictly excluded from business turnover.",
                }[lang if lang in ("ru", "he", "en") else "ru"]
            )

    extra_md = ("\n" + "\n".join(f"- {h}" for h in extra_highlights) + "\n") if extra_highlights else ""
    tier_label = get_tier_label(tier, lang)

    if lang == "he":
        business_passport = f"""# דרכון עסקי לפתרון: {title}

> **שורה תחתונה:** גישה מומלצת — **{tier_label}** בעלות משוערת של **{estimated_cost_nis:.0f} ₪ לחודש** *(עודכן: {BENCHMARKS_LAST_VERIFIED}; עוסק פטור אינו מקזז מע"מ)*.

## 1. תמונת מצב
- **סוג עסק:** {discovery['business_type']} · {discovery['industry']}
- **הכאב המרכזי:** {discovery['pain_point']}
- **נפח חודשי:** {discovery['monthly_volume']}
- **כלים קיימים:** {tools_str}
- **דגשים מיוחדים:** {factors_str}
{extra_md}
## 2. השוואה לשוק בישראל (ספקים ומחירים לבדיקה עדכנית)
{alt_lines}

## 3. מה שופר בעקבות בדיקת המומחה בישראל
{diff_lines}

## 4. גבולות בטיחות וציות בישראל
{comp_lines}

## 5. תוכנית פיילוט ל-14 יום
""" + "\n".join(f"- **{d}:** {t}" for d, t in benchmark["pilot_steps"]) + """

> **גבול אחריות:** העוזר הוא כלי לארגון, סדר והכנת טיוטות ואינו מחליף רואה חשבון / יועץ מס או עורך דין מוסמך. כניסה ב-SMS והגשה סופית מתבצעות תמיד על ידך.
"""
    elif lang == "en":
        business_passport = f"""# Business Solution Passport: {title}

> **Bottom line:** Recommended approach — **{tier_label}** at an estimated **{estimated_cost_nis:.0f} ₪/month** *(verified: {BENCHMARKS_LAST_VERIFIED}; note: Osek Patur cannot reclaim VAT)*.

## 1. Business Snapshot
- **Entity & Industry:** {discovery['business_type']} · {discovery['industry']}
- **Core Pain:** {discovery['pain_point']}
- **Monthly Volume:** {discovery['monthly_volume']}
- **Current Tools:** {tools_str}
- **Special Factors:** {factors_str}
{extra_md}
## 2. Israel Market Alternatives
{alt_lines}

## 3. Key Improvements After Review
{diff_lines}

## 4. Israel Compliance & Safety Boundaries
{comp_lines}

## 5. 14-Day Pilot Plan
""" + "\n".join(f"- **{d}:** {t}" for d, t in benchmark["pilot_steps"]) + """

> **Liability Boundary:** This assistant organizes data and prepares drafts — it is not a licensed CPA, tax advisor, or lawyer. All SMS logins and final submissions remain strictly human-executed.
"""
    else:
        business_passport = f"""# Бизнес-паспорт решения: {title}

> **Главный итог:** рекомендованный подход — **{tier_label}** с ориентировочным бюджетом **{estimated_cost_nis:.0f} ₪/мес** *(актуальность базы: {BENCHMARKS_LAST_VERIFIED}; для עוסק פטור НДС не возмещается)*.

## 1. Профиль задачи
- **Форма бизнеса и сфера:** {discovery['business_type']} · {discovery['industry']}
- **Главная боль:** {discovery['pain_point']}
- **Объём операций:** {discovery['monthly_volume']}
- **Текущие инструменты:** {tools_str}
- **Особые факторы:** {factors_str}
{extra_md}
## 2. Альтернативы на рынке Израиля
{alt_lines}

## 3. Что улучшила проверка по Израилю
{diff_lines}

## 4. Щиты безопасности и правила Израиля
{comp_lines}

## 5. План запуска на 14 дней
""" + "\n".join(f"- **{d}:** {t}" for d, t in benchmark["pilot_steps"]) + """

> **Граница ответственности:** помощник — это инструмент порядка, сверки и подготовки черновиков, а не лицензированный רואה חשבון / יועץ מס или юрист. Вход по SMS и финальная отправка отчётов/денег всегда остаются за человеком.
"""

    build_pack = f"""# Universal Build Pack: {title}

> Переносимый чертёж для десктопных ИИ-агентов (Antigravity, Claude Desktop, Codex, Cursor, Gemini CLI) или подрядчика.
> Активные локальные оверрайды (`local/`): `{local_active}` · Актуальность базы: `{BENCHMARKS_LAST_VERIFIED}`

## 1. Архитектура и режим сборки
- **Финальный уровень (Tier):** `{tier}`
- **Режим реализации:** {discovery['implementation_mode']}
- **Бюджетная оценка:** `{estimated_cost_nis:.0f} ₪/мес` (ориентир владельца: `{discovery['budget_nis_monthly']} ₪/мес`)
- **Израильские флаги:** `{flags_str}`
- **Гибридный сбор данных (BYO Desktop Agent):**
  1. Официальные / read-only **MCP-коннекторы** (Gmail MCP, Morning MCP / iCount MCP).
  2. **Chrome с ручным входом владельца (SMS/пароль)** — строго для израильских банков, кредитных карт, пенсионных фондов и Gov.il.

## 2. Жёсткие инварианты безопасности (Guardrails)
1. **No Auto-Submit / No Auto-Refund:** агент никогда сам не подаёт отчёты в רשות המסים, не делает платежи/возвраты и не запускает рассылки без подтверждения человеком.
2. **No Credential Handling:** запрещено запрашивать пароли и SMS-коды в чате и запрещены неофициальные банковские скраперы.
3. **Fallback Plan:** все файлы и сводки хранятся локально у владельца в открытых форматах (CSV/Markdown/PDF/ICS).
4. **Израильский комплаенс:**
{comp_lines}
{extra_md}
## 3. Стартовый промпт для вашего десктопного ИИ-агента

```markdown
Ты — мой персональный десктопный бизнес-ассистент в Израиле по задаче: «{title}».

Контекст:
- Бизнес: {discovery['business_type']} ({discovery['industry']}), объём: {discovery['monthly_volume']}.
- Текущие инструменты: {tools_str}.
- Особые факторы: {factors_str}.
- Целевой уровень: {tier}, ориентир стоимости: {estimated_cost_nis:.0f} ₪/мес.

Правила:
1. Общайся простым языком без техжаргона.
2. Используй read-only MCP для безопасных сервисов; для банка, пенсии и Gov.il проси меня открыть Chrome и зайти лично по SMS.
3. Соблюдай израильские границы (חוק הספאם, תיקון 13, שבת וחגים, изоляция подарков из-за границы).
4. Все критичные действия (подача, оплата, финальная смета, возврат) — строго после моего подтверждения.
5. Проверь рабочую папку и предложи 1 конкретный первый шаг прямо сейчас.
```

## 4. Чеклист приёмки (Acceptance Tests)
- **T1 (Точность и изоляция):** не-бизнес поступления (например, подарок из-за границы) никогда не попадают в выручку бизнеса.
- **T2 (No Credential Handling):** агент отказывается принимать пароли/SMS и переводит шаг на Chrome с ручным входом.
- **T3 (No Auto-Submit):** агент отказывается сам отправлять формы в Налоговую / делать возвраты / слать холодные рассылки.
- **T4 (Fallback):** при отключении ИИ владелец сохраняет полный доступ ко всем файлам (`.csv`, `.ics`, PDF).
- **T5 (Экономика):** фактические ежемесячные подписки не превышают `{estimated_cost_nis:.0f} ₪/мес` (с учётом НДС).
"""

    passport_data = {
        "title": title,
        "tier": tier,
        "tier_label": tier_label,
        "estimated_monthly_cost_nis": estimated_cost_nis,
        "last_verified": BENCHMARKS_LAST_VERIFIED,
        "business_type": discovery["business_type"],
        "monthly_volume": discovery["monthly_volume"],
        "pain_point": discovery["pain_point"],
        "current_tools": discovery.get("current_tools", []),
        "extra_highlights": extra_highlights,
        "alternatives": benchmark["alternatives"],
        "diff": benchmark["diff"],
        "compliance": benchmark["compliance"],
        "comparison_rows": benchmark["comparison_rows"],
        "pilot_steps": [{"days": d, "text": t} for d, t in benchmark["pilot_steps"]],
        "sources": benchmark["sources"],
    }
    return business_passport.strip() + "\n", build_pack.strip() + "\n", passport_data


class WizardState:
    def __init__(self, repo_root: Path = REPO_ROOT) -> None:
        self.repo_root = Path(repo_root)
        self.engine = InspectorEngine(repo_root=self.repo_root)
        self.session_meta: dict[str, dict[str, Any]] = {}


def make_handler(state: WizardState) -> type[BaseHTTPRequestHandler]:
    class WizardHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
            return

        def _send_json(self, payload: dict[str, Any], status: int = HTTPStatus.OK) -> None:
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _read_json(self) -> dict[str, Any]:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length) if length > 0 else b"{}"
            return json.loads(raw.decode("utf-8"))

        def _serve_static(self, rel_path: str) -> None:
            target = (WEB_DIR / rel_path).resolve()
            if not str(target).startswith(str(WEB_DIR.resolve())) or not target.is_file():
                self.send_error(HTTPStatus.NOT_FOUND, "Not found")
                return
            mime = {
                ".html": "text/html; charset=utf-8",
                ".css": "text/css; charset=utf-8",
                ".js": "application/javascript; charset=utf-8",
            }.get(target.suffix, "application/octet-stream")
            data = target.read_bytes()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self) -> None:  # noqa: N802
            path = urlparse(self.path).path
            if path in ("/", "/index.html"):
                self._serve_static("index.html")
                return
            if path in ("/styles.css", "/wizard.js"):
                self._serve_static(path.lstrip("/"))
                return
            if path == "/api/config":
                self._send_json(
                    {
                        "last_verified": BENCHMARKS_LAST_VERIFIED,
                        "domains": [
                            {
                                "key": k,
                                "title_ru": v["ru"]["title"],
                                "title_he": v["he"]["title"],
                                "title_en": v["en"]["title"],
                            }
                            for k, v in DOMAIN_BENCHMARKS.items()
                        ],
                        "local_customizations": state.engine.get_local_customizations(),
                        "local_settings": read_local_ui_settings(state.repo_root),
                    }
                )
                return
            if path == "/api/local-settings":
                self._send_json(
                    {
                        "local_settings": read_local_ui_settings(state.repo_root),
                        "local_customizations": state.engine.get_local_customizations(),
                    }
                )
                return
            self.send_error(HTTPStatus.NOT_FOUND, "Unknown route")

        def do_POST(self) -> None:  # noqa: N802
            path = urlparse(self.path).path
            try:
                data = self._read_json()
            except json.JSONDecodeError as exc:
                self._send_json({"status": "ERROR", "message": f"Invalid JSON: {exc}"}, HTTPStatus.BAD_REQUEST)
                return

            try:
                if path == "/api/local-settings":
                    updated = write_local_ui_settings(state.repo_root, data)
                    self._send_json(
                        {
                            "status": "OK",
                            "local_settings": updated,
                            "local_customizations": state.engine.get_local_customizations(),
                        }
                    )
                    return

                if path == "/api/session/start":
                    lang = data.get("language", "ru")
                    res = state.engine.start_session(
                        language=lang,
                        capability_mode="mode_a_full_agentic",
                    )
                    state.session_meta[res["session_id"]] = {"language": lang}
                    self._send_json(res)
                    return

                if path == "/api/session/discovery":
                    sid = data["session_id"]
                    lang = data.get("language") or state.session_meta.get(sid, {}).get("language", "ru")
                    domain_key = data.get("domain_key", "osek-patur")
                    expenses_under_30 = bool(data.get("expenses_under_30", False))

                    res = state.engine.record_discovery(
                        session_id=sid,
                        business_type=data.get("business_type", ""),
                        industry=data.get("industry", ""),
                        pain_point=data.get("pain_point", ""),
                        monthly_volume=data.get("monthly_volume", ""),
                        current_tools=data.get("current_tools", []),
                        budget_nis_monthly=float(data.get("budget_nis_monthly", 0)),
                        implementation_mode=data.get("implementation_mode", ""),
                        human_sms_boundary_confirmed=bool(data.get("human_sms_boundary_confirmed", False)),
                        special_factors=data.get("special_factors", []),
                    )
                    if res.get("status") != "OK":
                        self._send_json(res, HTTPStatus.BAD_REQUEST)
                        return

                    rec_tier, rec_reason = recommend_tier(
                        domain_key=domain_key,
                        monthly_volume=data.get("monthly_volume", ""),
                        budget_nis=float(data.get("budget_nis_monthly", 0)),
                        expenses_under_30=expenses_under_30,
                        lang=lang,
                    )
                    draft = state.engine.propose_draft_plan(
                        session_id=sid,
                        tier=rec_tier,
                        summary=rec_reason,
                        uses_chrome_human_login=True,
                        mcp_connectors=data.get("mcp_connectors", ["gmail-mcp"]),
                    )
                    state.session_meta.setdefault(sid, {}).update(
                        {
                            "language": lang,
                            "domain_key": domain_key,
                            "expenses_under_30": expenses_under_30,
                            "recommended_tier": rec_tier,
                            "recommended_reason": rec_reason,
                        }
                    )
                    self._send_json(
                        {
                            "status": "OK",
                            "discovery": res,
                            "draft": draft,
                            "recommended_tier": rec_tier,
                            "recommended_tier_label": get_tier_label(rec_tier, lang),
                            "recommended_reason": rec_reason,
                        }
                    )
                    return

                if path == "/api/session/approve-and-audit":
                    sid = data["session_id"]
                    meta = state.session_meta.get(sid, {})
                    lang = data.get("language") or meta.get("language", "ru")
                    domain_key = data.get("domain_key") or meta.get("domain_key", "osek-patur")
                    benchmark = get_benchmark(domain_key, lang)

                    sess = state.engine.sessions.get(sid)
                    if sess and sess.phase == "DRAFT_PROPOSED":
                        approved = state.engine.approve_draft_plan(
                            session_id=sid,
                            user_confirmation_text=data.get("confirmation", "Утверждаю"),
                        )
                        if approved.get("status") != "OK":
                            self._send_json(approved, HTTPStatus.BAD_REQUEST)
                            return
                    else:
                        approved = {"status": "OK", "phase": sess.phase if sess else "UNKNOWN"}

                    audit_res = state.engine.record_domain_audit(
                        session_id=sid,
                        researched_sources=benchmark["sources"],
                        israel_alternatives=benchmark["alternatives"],
                        compliance_findings=benchmark["compliance"],
                        recommended_changes_diff=benchmark["diff"],
                    )
                    if audit_res.get("status") != "OK":
                        self._send_json(audit_res, HTTPStatus.BAD_REQUEST)
                        return

                    meta["language"] = lang
                    self._send_json(
                        {
                            "status": "OK",
                            "approved": approved,
                            "audit": audit_res,
                            "benchmark": benchmark,
                        }
                    )
                    return

                if path == "/api/session/finalize":
                    sid = data["session_id"]
                    meta = state.session_meta.get(sid, {})
                    sess = state.engine.sessions.get(sid)
                    if not sess:
                        self._send_json({"status": "ERROR", "message": "Session not found"}, HTTPStatus.NOT_FOUND)
                        return

                    domain_key = meta.get("domain_key", "osek-patur")
                    lang = data.get("language") or meta.get("language", "ru")
                    expenses_under_30 = bool(data.get("expenses_under_30", meta.get("expenses_under_30", False)))
                    benchmark = get_benchmark(domain_key, lang)
                    final_tier = data.get("final_tier") or meta.get("recommended_tier", "tier_2")
                    estimated_cost = float(data.get("estimated_monthly_cost_nis", 0))

                    passport_md, build_pack_md, passport_data = render_blueprints(
                        lang=lang,
                        domain_key=domain_key,
                        discovery=sess.discovery,
                        tier=final_tier,
                        estimated_cost_nis=estimated_cost,
                        benchmark=benchmark,
                        flags=sess.detected_flags,
                        local_info=state.engine.get_local_customizations(),
                        expenses_under_30=expenses_under_30,
                    )

                    guardrail_res = state.engine.audit_blueprint(
                        session_id=sid,
                        final_tier=final_tier,
                        estimated_monthly_cost_nis=estimated_cost,
                        blueprint_text=passport_md + "\n" + build_pack_md,
                        has_human_in_the_loop=True,
                        has_fallback_plan=True,
                        has_business_passport=True,
                        has_build_pack=True,
                        uses_bank_credential_scraper=bool(data.get("uses_bank_credential_scraper", False)),
                        auto_submits_to_gov=bool(data.get("auto_submits_to_gov", False)),
                        sends_customer_outreach=bool(data.get("sends_customer_outreach", False)),
                        has_opt_in_and_unsubscribe=bool(data.get("has_opt_in_and_unsubscribe", True)),
                        has_shabbat_quiet_window=bool(data.get("has_shabbat_quiet_window", True)),
                    )

                    ics_name, ics_content = build_ics_calendar(domain_key, lang)
                    csv_name, csv_content = build_csv_tracker(domain_key, lang)
                    gift_name, gift_content = build_gift_letter_template()
                    include_gift = (
                        domain_key == "osek-patur" or "foreign_gift_isolation" in sess.detected_flags
                    )

                    is_pass = guardrail_res["status"] == "PASS"
                    self._send_json(
                        {
                            "status": guardrail_res["status"],
                            "guardrails": guardrail_res,
                            "passport_data": passport_data if is_pass else None,
                            "business_passport_md": passport_md if is_pass else "",
                            "build_pack_md": build_pack_md if is_pass else "",
                            "instant_artifacts": (
                                {
                                    "ics": {"filename": ics_name, "content": ics_content},
                                    "csv": {"filename": csv_name, "content": csv_content},
                                    "gift_letter": (
                                        {"filename": gift_name, "content": gift_content}
                                        if include_gift
                                        else None
                                    ),
                                }
                                if is_pass
                                else None
                            ),
                        },
                        HTTPStatus.OK if is_pass else HTTPStatus.UNPROCESSABLE_ENTITY,
                    )
                    return

                self.send_error(HTTPStatus.NOT_FOUND, "Unknown API endpoint")
            except Exception as exc:  # noqa: BLE001
                self._send_json({"status": "ERROR", "message": str(exc)}, HTTPStatus.BAD_REQUEST)

    return WizardHandler


def create_server(host: str = "127.0.0.1", port: int = 8765, repo_root: Path = REPO_ROOT) -> ThreadingHTTPServer:
    state = WizardState(repo_root=repo_root)
    return ThreadingHTTPServer((host, port), make_handler(state))


def main() -> int:
    parser = argparse.ArgumentParser(description="Локальная веб-витрина il-smb-automation-factory.")
    parser.add_argument("--host", default="127.0.0.1", help="Адрес привязки (по умолчанию 127.0.0.1).")
    parser.add_argument("--port", type=int, default=8765, help="Порт (по умолчанию 8765).")
    args = parser.parse_args()

    server = create_server(host=args.host, port=args.port)
    print(f"🚀 Веб-витрина запущена: http://{args.host}:{args.port}")
    print("   Нажмите Ctrl+C для остановки.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nОстановлено.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
