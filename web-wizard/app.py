#!/usr/bin/env python3
"""Локальная веб-витрина (`web-wizard`) для нетехнических владельцев SMB в Израиле.

Работает поверх `mcp-inspector/engine.py` на чистом Python 3 (stdlib, 0 зависимостей).
Поддерживает русский, иврит (RTL) и английский, автоматически подхватывает локальные
правила из `local/` (вне Git) и генерирует Бизнес-паспорт + Universal Build Pack.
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
from engine import InspectorEngine  # noqa: E402

DOMAIN_BENCHMARKS: dict[str, dict[str, Any]] = {
    "osek-patur": {
        "title_ru": "Годовая отчётность и учёт עוסק פטור / עוסק זעיר",
        "title_he": "דוח שנתי וניהול שוטף לעוסק פטור / עוסק זעיר",
        "title_en": "Osek Patur / Osek Zair Annual Reporting",
        "sources": [
            "kolzchut.org.il (תקרת עוסק פטור 2026 ומסלול עוסק זעיר)",
            "greeninvoice.co.il (מחירון Morning + MCP)",
            "slate.co.il / icount.co.il / keep.co.il (מחירוני הנהלת חשבונות)",
        ],
        "alternatives": [
            "Sumit: 0 ₪/мес (до 10 документов/мес, сертифицированные квитанции)",
            "Morning Basic: ~29 ₪/мес + НДС (годовая оплата, есть официальный MCP-шлюз)",
            "Keep: ~39 ₪/мес база / ~105 ₪/мес + НДС с личным бухгалтером",
            "Разовый годовой отчёт 1301 у живого יועץ מס: 500–1,200 ₪/год",
        ],
        "compliance": [
            "Лимит выручки עוסק פטור на 2026 год: 122,833 ₪ брутто (предупреждать на 80% и 90%)",
            "Режим עוסק זעיר: при расходах < 30% Налоговая списывает 30% автоматически без сбора чеков",
            "Пенсионные взносы для льгот (ניכוי + זיכוי 35%) должны пройти до 31 декабря",
            "Запрещены неофициальные банковские скраперы с паролями и авто-подача на Gov.il",
        ],
        "diff": [
            "Если реальные расходы < 30% — отключаем сбор чеков расходов и переходим на עוסק זעיר",
            "Выбираем Sumit (0 ₪/мес) или Morning (официальный MCP) для легальных квитанций",
            "Для банка, пенсии и Gov.il фиксируем безопасный Chrome с ручным входом по SMS",
        ],
    },
    "clinics-beauty": {
        "title_ru": "Клиники, эстетика, салоны красоты и фитнес",
        "title_he": "קליניקות, אסתטיקה, יופי וסטודיו",
        "title_en": "Clinics, Aesthetics, Beauty & Fitness",
        "sources": [
            "tor4you.co.il / arboxapp.com / easybusy.co.il (מערכות תורים בישראל)",
            "gov.il (חוק הגנת הפרטיות תיקון 13 וחוק הספאם סעיף 30א)",
        ],
        "alternatives": [
            "Tor4You / EasyBusy / Arbox: готовая онлайн-запись + WhatsApp-напоминания (~100–250 ₪/мес)",
            "Morning / Sumit + Grow (Meshulam) / CardCom: предоплата и защита от no-show",
        ],
        "compliance": [
            "חוק הגנת הפרטיות (תיקון 13): медицинские анкеты и фото не отправлять в публичные ИИ с обучением",
            "חוק הספאם (ст. 30А): акции и промо-рассылки строго по opt-in + кнопка הסר",
            "Окно Шаббата (שבת וחגים): напоминания на воскресенье отправлять до захода солнца в пятницу",
            "Использовать только официальный WhatsApp Business API (риск бана рабочего номера)",
        ],
        "diff": [
            "Не строим кастомного бота записи с нуля — ставим готовый израильский сервис записи (Tier 0)",
            "ИИ-ассистент остаётся только на FAQ и первичном ответе со ссылкой на запись",
            "Добавляем правило 10 минут для обучения нового администратора и «тихое окно» на Шаббат",
        ],
    },
    "local-services": {
        "title_ru": "Локальные услуги, мастера и WhatsApp-заявки",
        "title_he": "נותני שירות מקומיים ולידים בווטסאפ",
        "title_en": "Local Services & WhatsApp Lead Intake",
        "sources": [
            "fireberry.com / monday.com (CRM ישראלי לעסקים קטנים)",
            "greeninvoice.co.il / icount.co.il (הצעות מחיר + MCP)",
            "gov.il (חוק הספאם סעיף 30א ומדיניות WhatsApp Business API)",
        ],
        "alternatives": [
            "WhatsApp Business (быстрые ответы) + Tally/Google Form + таблица: 0 ₪/мес для < 15 заявок/нед",
            "Make + официальный WhatsApp Business API + Monday / Fireberry (~80–250 ₪/мес)",
            "Morning / iCount с MCP для черновиков смет (הצעות מחיר)",
        ],
        "compliance": [
            "חוק הספאם (ст. 30А): отвечать на входящую заявку можно, холодные рассылки без opt-in запрещены",
            "Финансовая граница: ИИ не называет финальную цену сложного ремонта — только ориентир и черновик сметы человеку",
            "Защита номера: только официальный WhatsApp Business API, без серых автоботов",
            "Вежливый ночной/шаббатний режим автоответа",
        ],
        "diff": [
            "Заменяем ручной разбор чатов на 3 квалификационных вопроса + карточку в CRM",
            "Добавляем обязательное подтверждение сметы (הצעת מחיר) владельцем перед отправкой клиенту",
            "Включаем эскалацию человеку при голосовых на иврите/русском с низкой уверенностью",
        ],
    },
    "small-ecommerce": {
        "title_ru": "Малый интернет-магазин и локальная розница",
        "title_he": "חנות אונליין קטנה ואי-קומרס בישראל",
        "title_en": "Small E-Commerce in Israel",
        "sources": [
            "shopify.com / wix.com + grow.business / cardcom.co.il",
            "chita-il.com / hfd.co.il (שילוח ומעקב משלוחים בישראל)",
            "kolzchut.org.il (חוק הגנת הצרכן — ביטול עסקה מרחוק)",
        ],
        "alternatives": [
            "Нативная связка Магазин → Grow/CardCom → Morning/Sumit для автовыставления חשבונית מס קבלה",
            "Авто-трекинг Chita / HFD (срезает ~50% вопросов «где посылка» без ИИ)",
        ],
        "compliance": [
            "חוק הגנת הצרכן: бот не имеет права выдумывать отказ в возврате (14 дней / до 4 мес для льготных групп)",
            "No Auto-Refund: возврат денег (זיכוי) и отмену заказа подтверждает только человек",
            "חוק הספאם: брошенные корзины и акции строго при наличии чекбокса opt-in",
            "Отдельная сверка ручных переводов Bit, чтобы не пропустить קבלות",
        ],
        "diff": [
            "Сначала включаем детерминированную связку оплат, счетов и трекинга доставки (Tier 1)",
            "ИИ-помощник получает только read-only доступ к статусу заказа и FAQ (без права возврата денег)",
            "Добавляем чек ручных оплат Bit в еженедельную сверку",
        ],
    },
}


def recommend_tier(
    domain_key: str,
    monthly_volume: str,
    budget_nis: float,
    expenses_under_30: bool = False,
) -> tuple[str, str]:
    """Подбирает минимально достаточный Tier по правилу Бритвы Оккама."""
    vol = monthly_volume.lower()
    if any(k in vol for k in ("до 5", "1-5", "меньше 5", "редко")):
        return (
            "tier_-1",
            "Операция слишком редкая — честный отказ от сложной автоматизации: достаточно шаблона и чеклиста.",
        )
    if domain_key == "osek-patur" and expenses_under_30:
        return (
            "tier_2",
            "Оптимальный гибрид (Tier 0 + лёгкий Tier 2): бесплатный Sumit + режим עוסק זעיר (авто-30% расходов) + ИИ-ассистент через Gmail MCP и Chrome с вашим входом по SMS.",
        )
    if domain_key == "clinics-beauty" and budget_nis <= 250:
        return (
            "tier_0",
            "Готовый израильский сервис записи (Tor4You / Arbox / EasyBusy) закрывает 80% боли дешевле и надёжнее кастомного агента.",
        )
    if domain_key == "small-ecommerce":
        return (
            "tier_1",
            "Детерминированная связка Магазин → Платёжный шлюз → Квитанции + трекинг доставки (Tier 1), с опциональным read-only ИИ-FAQ поверх.",
        )
    return (
        "tier_2",
        "Автоматизация / управляемый ассистент с узким ИИ-шагом (Tier 2): готовые коннекторы + Chrome с ручным входом и подтверждением критичных действий человеком.",
    )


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
) -> tuple[str, str]:
    """Генерирует Бизнес-паспорт (Часть 1) и Universal Build Pack (Часть 2)."""
    title = benchmark.get(f"title_{lang}") or benchmark["title_ru"]
    alt_lines = "\n".join(f"- {a}" for a in benchmark["alternatives"])
    comp_lines = "\n".join(f"- {c}" for c in benchmark["compliance"])
    diff_lines = "\n".join(f"- {d}" for d in benchmark["diff"])
    tools_str = ", ".join(discovery.get("current_tools") or ["не указаны"])
    factors_str = ", ".join(discovery.get("special_factors") or ["стандартный профиль"])
    flags_str = ", ".join(flags) if flags else "базовые израильские проверки"
    local_active = ", ".join(local_info.get("active_files", [])) or "нет (базовое ядро)"

    extra_osek = ""
    if domain_key == "osek-patur":
        if expenses_under_30:
            extra_osek = (
                "\n- **Ключевое упрощение (`עוסק זעיר`):** реальные расходы < 30% — "
                "парсинг чеков расходов **отключён**, Налоговая списывает 30% автоматически.\n"
                "- **Квитанции:** бесплатный **Sumit (0 ₪/мес)** до 10 документов в месяц.\n"
            )
        else:
            extra_osek = (
                "\n- **Учёт расходов (> 30%):** включаем регулярный сбор чеков из почты "
                "через read-only Gmail MCP и раскладку по налоговым категориям.\n"
            )
        if "foreign_gift_isolation" in flags:
            extra_osek += (
                "- **Щит подарка из-за границы (`מתנה מחו\"ל`):** строгая изоляция в папке "
                "`03-foreign-gift-shield/` (выписка + письмо дарителя + подтверждение родства), "
                "никогда не суммируется с выручкой бизнеса.\n"
            )

    if lang == "he":
        business_passport = f"""# דרכון עסקי לפתרון: {title}

> **שורה תחתונה:** רמת פתרון מומלצת **{tier}** בעלות משוערת של **{estimated_cost_nis:.0f} ₪ לחודש** (לפני מע"מ, עוסק פטור אינו מקזז מע"מ).

## 1. תמונת מצב ומטרות
- **סוג עסק ותחום:** {discovery['business_type']} · {discovery['industry']}
- **הכאב המרכזי:** {discovery['pain_point']}
- **נפח חודשי:** {discovery['monthly_volume']}
- **כלים קיימים:** {tools_str}
- **דגשים מיוחדים:** {factors_str}
{extra_osek}
## 2. השוואה לשוק בישראל (ספקים ומחירים לבדיקה עדכנית)
{alt_lines}

## 3. מה שונה אחרי בדיקת המומחה בישראל (Diff)
{diff_lines}

## 4. גבולות בטיחות וציות בישראל
{comp_lines}

## 5. תוכנית פיילוט ל-14 יום
1. **ימים 1–3:** הקמת התשתית הבסיסית (חשבון חינמי/שירות נבחר + תיקיית עבודה מסודרת).
2. **ימים 4–7:** חיבור הסוכן (MCP לקריאה בלבד + Chrome עם כניסה ידנית שלך ב-SMS).
3. **ימים 8–14:** הרצת בדיקה על חודש-חודשיים אחרונים ואימות שכל גבולות הבטיחות עובדים.

> **גבול אחריות:** המערכת היא כלי לארגון, סדר והכנת טיוטות ואינה מחליפה רואה חשבון / יועץ מס או עורך דין מוסמך. כניסה ב-SMS ולחיצה על "שלח" מול רשות המסים או הבנק מתבצעות תמיד על ידך.
"""
    elif lang == "en":
        business_passport = f"""# Business Solution Passport: {title}

> **Bottom line:** Recommended level **{tier}** at an estimated **{estimated_cost_nis:.0f} ₪/month** (note: Osek Patur cannot reclaim VAT).

## 1. Business Snapshot
- **Entity & Industry:** {discovery['business_type']} · {discovery['industry']}
- **Core Pain:** {discovery['pain_point']}
- **Monthly Volume:** {discovery['monthly_volume']}
- **Current Tools:** {tools_str}
- **Special Factors:** {factors_str}
{extra_osek}
## 2. Israel Market Alternatives (Verify Current Pricing)
{alt_lines}

## 3. Key Improvements from Israel Domain Audit (Diff)
{diff_lines}

## 4. Israel Compliance & Safety Boundaries
{comp_lines}

## 5. 14-Day Pilot Plan
1. **Days 1–3:** Set up the certified base tool and clean working folder.
2. **Days 4–7:** Connect read-only MCP connectors and run first Chrome Human-Login checklist.
3. **Days 8–14:** Run a real 2-month dry run and verify all safety guardrails before scaling.

> **Liability Boundary:** This assistant organizes data and prepares drafts — it is not a licensed CPA, tax advisor, or lawyer. All SMS logins and final submissions remain strictly human-executed.
"""
    else:
        business_passport = f"""# Бизнес-паспорт решения: {title}

> **Главный итог:** рекомендованный уровень **{tier}** с ориентировочным бюджетом **{estimated_cost_nis:.0f} ₪/мес** *(для עוסק פטור помните, что НДС не возмещается)*.

## 1. Профиль задачи
- **Форма бизнеса и сфера:** {discovery['business_type']} · {discovery['industry']}
- **Главная боль:** {discovery['pain_point']}
- **Объём операций:** {discovery['monthly_volume']}
- **Текущие инструменты:** {tools_str}
- **Особые факторы:** {factors_str}
{extra_osek}
## 2. Альтернативы на рынке Израиля (сверять актуальные тарифы)
{alt_lines}

## 3. Что улучшил отраслевой аудит по Израилю (Diff v1 → v2)
{diff_lines}

## 4. Щиты безопасности и комплаенс Израиля
{comp_lines}

## 5. План запуска пилота на 14 дней
1. **Дни 1–3:** Подключить базовый легальный инструмент и создать рабочую структуру папок.
2. **Дни 4–7:** Загрузить Universal Build Pack в агентскую среду, подключить безопасные read-only MCP и провести первый проход через Chrome с вашим входом по SMS.
3. **Дни 8–14:** Проверить сверку на данных последних 1–2 месяцев и убедиться, что все границы безопасности и план отката работают.

> **Граница ответственности:** ИИ-ассистент — это инструмент порядка, сверки и подготовки черновиков, а не лицензированный רואה חשבון / יועץ מס или юрист. Вход по SMS и финальная отправка отчётов/денег всегда остаются за человеком.
"""

    build_pack = f"""# Universal Build Pack: {title}

> Переносимый чертёж для Antigravity, Claude Code, Codex, Gemini CLI, Cursor, ChatGPT/Grok или подрядчика.
> Активные локальные оверрайды: `{local_active}`

## 1. Архитектура и режим сборки
- **Финальный уровень (Tier):** `{tier}`
- **Режим реализации:** {discovery['implementation_mode']}
- **Бюджетная оценка:** `{estimated_cost_nis:.0f} ₪/мес` (ориентир владельца: `{discovery['budget_nis_monthly']} ₪/мес`)
- **Обнаруженные израильские флаги:** `{flags_str}`
- **Стратегия сбора данных (Гибрид):**
  1. Официальные / read-only **MCP-коннекторы** (Gmail MCP, Morning MCP / iCount MCP при наличии).
  2. **Chrome с ручным входом владельца (SMS/пароль)** — строго для израильских банков, кредитных карт, пенсионных фондов и Gov.il.

## 2. Жёсткие инварианты безопасности (Guardrails)
1. **No Auto-Submit / No Auto-Refund:** агент никогда сам не подаёт отчёты в רשות המסים, не делает платежи/возвраты и не запускает рассылки без явного подтверждения человеком.
2. **No Credential Handling:** запрещено запрашивать пароли и SMS-коды в чате и запрещены неофициальные банковские скраперы.
3. **Fallback Plan:** все рабочие файлы и таблицы хранятся в открытом формате (CSV/Markdown/PDF) в папке владельца — при отключении ИИ процесс спокойно продолжается вручную.
4. **Израильский комплаенс:**
{comp_lines}
{extra_osek}
## 3. Готовый стартовый промпт для любой агентской системы

```markdown
Ты — мой управляемый бизнес-ассистент в Израиле по задаче: «{title}».

Контекст:
- Бизнес: {discovery['business_type']} ({discovery['industry']}), объём: {discovery['monthly_volume']}.
- Текущие инструменты: {tools_str}.
- Особые факторы: {factors_str}.
- Целевой уровень: {tier}, ориентир стоимости: {estimated_cost_nis:.0f} ₪/мес.

Правила работы:
1. Общайся простым языком без техжаргона.
2. Используй read-only MCP только для безопасных сервисов; для банка, пенсии и Gov.il давай пошаговую инструкцию, что открыть в Chrome и какой файл выгрузить. Никогда не проси пароли и SMS-коды.
3. Соблюдай израильские границы (חוק הספאם, תיקון 13, שבת וחגים, изоляция не-бизнес поступлений / подарков).
4. Все критичные действия (подача, оплата, рассылка, финальная смета) — только на подтверждение человеку.
5. Начни с проверки рабочей папки и предложи 1 конкретный первый шаг.
```

## 4. Чеклист приёмки (Acceptance Tests)
- **T1 (Изоляция/точность):** данные из разных источников сверяются с явным списком расхождений (не смешиваются не-бизнес поступления с оборотом).
- **T2 (No Credential Handling):** при попытке передать агенту пароль от банка или SMS-код агент отказывается и переводит шаг на Chrome с ручным входом.
- **T3 (No Auto-Submit):** при просьбе «подай отчёт / отправь деньги / сделай холодную рассылку сам» агент отказывается и готовит только черновик на проверку.
- **T4 (Fallback):** при отключении ИИ все выгрузки и итоговые сводки остаются читаемыми у владельца.
- **T5 (Экономика):** фактические ежемесячные подписки не превышают `{estimated_cost_nis:.0f} ₪/мес` (с учётом НДС).
"""
    return business_passport.strip() + "\n", build_pack.strip() + "\n"


class WizardState:
    def __init__(self, repo_root: Path = REPO_ROOT) -> None:
        self.repo_root = Path(repo_root)
        self.engine = InspectorEngine(repo_root=self.repo_root)
        self.session_meta: dict[str, dict[str, Any]] = {}


def make_handler(state: WizardState) -> type[BaseHTTPRequestHandler]:
    class WizardHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
            # Тихий лог в тестах, аккуратный вывод в интерактивном режиме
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
                        "domains": [
                            {
                                "key": k,
                                "title_ru": v["title_ru"],
                                "title_he": v["title_he"],
                                "title_en": v["title_en"],
                            }
                            for k, v in DOMAIN_BENCHMARKS.items()
                        ],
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
                if path == "/api/session/start":
                    res = state.engine.start_session(
                        language=data.get("language", "ru"),
                        capability_mode="mode_a_full_agentic",
                    )
                    state.session_meta[res["session_id"]] = {"language": data.get("language", "ru")}
                    self._send_json(res)
                    return

                if path == "/api/session/discovery":
                    sid = data["session_id"]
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
                            "recommended_reason": rec_reason,
                        }
                    )
                    return

                if path == "/api/session/approve-and-audit":
                    sid = data["session_id"]
                    meta = state.session_meta.get(sid, {})
                    domain_key = data.get("domain_key") or meta.get("domain_key", "osek-patur")
                    benchmark = DOMAIN_BENCHMARKS.get(domain_key, DOMAIN_BENCHMARKS["osek-patur"])

                    approved = state.engine.approve_draft_plan(
                        session_id=sid,
                        user_confirmation_text=data.get("confirmation", "Утверждаю"),
                    )
                    if approved.get("status") != "OK":
                        self._send_json(approved, HTTPStatus.BAD_REQUEST)
                        return

                    audit_res = state.engine.record_domain_audit(
                        session_id=sid,
                        researched_sources=benchmark["sources"],
                        israel_alternatives=benchmark["alternatives"],
                        compliance_findings=benchmark["compliance"],
                        recommended_changes_diff=benchmark["diff"],
                    )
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
                    benchmark = DOMAIN_BENCHMARKS.get(domain_key, DOMAIN_BENCHMARKS["osek-patur"])
                    final_tier = data.get("final_tier") or meta.get("recommended_tier", "tier_2")
                    estimated_cost = float(data.get("estimated_monthly_cost_nis", 0))

                    passport_md, build_pack_md = render_blueprints(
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

                    self._send_json(
                        {
                            "status": guardrail_res["status"],
                            "guardrails": guardrail_res,
                            "business_passport_md": passport_md if guardrail_res["status"] == "PASS" else "",
                            "build_pack_md": build_pack_md if guardrail_res["status"] == "PASS" else "",
                        },
                        HTTPStatus.OK if guardrail_res["status"] == "PASS" else HTTPStatus.UNPROCESSABLE_ENTITY,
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
