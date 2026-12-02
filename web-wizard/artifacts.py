"""Генератор прикладных файлов (Instant Utility Artifacts) для владельцев SMB в Израиле:
- `.ics` календарь налоговых и пилотных дедлайнов;
- `.csv` трекер (UTF-8 с BOM для корректного открытия иврита/кириллицы в Excel);
- шаблон письма-декларации о подарке из-за границы (HE + EN для банков Израиля).
"""

from __future__ import annotations

from datetime import date, timedelta


def _ics_escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;").replace("\n", "\\n")


def _ics_event(uid: str, dt: date, summary: str, description: str) -> str:
    dt_start = dt.strftime("%Y%m%d")
    dt_end = (dt + timedelta(days=1)).strftime("%Y%m%d")
    return (
        "BEGIN:VEVENT\r\n"
        f"UID:{uid}@il-smb-automation-factory\r\n"
        f"DTSTART;VALUE=DATE:{dt_start}\r\n"
        f"DTEND;VALUE=DATE:{dt_end}\r\n"
        f"SUMMARY:{_ics_escape(summary)}\r\n"
        f"DESCRIPTION:{_ics_escape(description)}\r\n"
        "END:VEVENT\r\n"
    )


def build_ics_calendar(domain_key: str, lang: str = "ru", today: date | None = None) -> tuple[str, str]:
    """Возвращает (filename, ics_content) с актуальными напоминаниями."""
    base = today or date.today()
    year = base.year
    events: list[str] = []

    if domain_key == "osek-patur":
        dec_31 = date(year, 12, 20)
        if dec_31 < base:
            dec_31 = date(year + 1, 12, 20)
        jan_31 = date(year + 1, 1, 20)
        mar_15 = date(year + 1, 3, 15)

        copy = {
            "ru": [
                (dec_31, "Пенсия עוסק פטור: проверка взносов до 31.12", "Проверьте взносы в пенсионный фонд до 31 декабря, чтобы получить льготы ניכוי и זיכוי 35%."),
                (jan_31, "Декларация в מע\"מ (הצהרת עוסק פטור) — срок до 31.01", "Выгрузите оборот из Sumit, сверьте с банком (исключив подарки) и подайте הצהרת עוסק פטור на Gov.il."),
                (mar_15, "Сбор документов к годовому отчёту (עוסק זעיר / 1301)", "Соберите אישור שנתי למס по пенсии, טופס 106 супруга и проверьте порог 30% расходов."),
            ],
            "he": [
                (dec_31, "פנסיה לעצמאים: בדיקת הפקדה לפני 31.12", "לוודא הפקדה לקרן הפנסיה עד 31 בדצמבר לצורך ניכוי וזיכוי מס (35%)."),
                (jan_31, "הצהרת עוסק פטור למע\"מ — דדליין 31.01", "לייצא מחזור מ-Sumit, להתאים לבנק (ללא מתנות) ולהגיש הצהרה באתר רשות המסים."),
                (mar_15, "איסוף מסמכים לדיווח השנתי (עוסק זעיר / טופס 1301)", "לאסוף אישור שנתי למס מהפנסיה, טופס 106 של בן/בת הזוג ולוודא שההוצאות מתחת ל-30%."),
            ],
            "en": [
                (dec_31, "Israel Self-Employed Pension Deadline (by Dec 31)", "Verify pension contributions clear before Dec 31 for tax deduction & 35% credit."),
                (jan_31, "Osek Patur Annual VAT Declaration (Due Jan 31)", "Export annual turnover from Sumit, reconcile bank (exclude gifts), and file on Gov.il."),
                (mar_15, "Prepare Annual Tax Packet (Osek Zair / Form 1301)", "Collect pension annual certificate, spouse Form 106, and re-check 30% expense threshold."),
            ],
        }.get(lang, [])

        for idx, (dt, title, desc) in enumerate(copy, start=1):
            events.append(_ics_event(f"osek-{year}-{idx}", dt, title, desc))
    else:
        copy = {
            "ru": [
                (base + timedelta(days=3), "Пилот (День 3): базовая настройка сервиса", "Подключить базовый инструмент и проверить структуру рабочей папки."),
                (base + timedelta(days=7), "Пилот (День 7): тестовый прогон с десктопным агентом", "Провести первую сверку и проверить все границы безопасности."),
                (base + timedelta(days=14), "Пилот (День 14): итоги и решение о масштабировании", "Оценить сэкономленное время и зафиксировать регулярный ритм."),
            ],
            "he": [
                (base + timedelta(days=3), "פיילוט (יום 3): הקמת תשתית בסיסית", "להגדיר את השירות הנבחר ותיקיית העבודה."),
                (base + timedelta(days=7), "פיילוט (יום 7): הרצת ניסיון עם הסוכן השולחני", "להריץ בדיקה ראשונה ולאמת את כל גבולות הבטיחות."),
                (base + timedelta(days=14), "פיילוט (יום 14): סיכום והחלטה", "לבדוק כמה זמן נחסך ולקבע שגרת עבודה."),
            ],
            "en": [
                (base + timedelta(days=3), "Pilot Day 3: Base Tool Setup", "Configure the certified base tool and working folder."),
                (base + timedelta(days=7), "Pilot Day 7: Desktop Agent Dry Run", "Run first reconciliation and verify all safety guardrails."),
                (base + timedelta(days=14), "Pilot Day 14: Review & Decide", "Measure saved hours and lock in the recurring workflow."),
            ],
        }.get(lang, [])

        for idx, (dt, title, desc) in enumerate(copy, start=1):
            events.append(_ics_event(f"pilot-{domain_key}-{idx}", dt, title, desc))

    ics = (
        "BEGIN:VCALENDAR\r\n"
        "VERSION:2.0\r\n"
        "PRODID:-//shteynu//il-smb-automation-factory//EN\r\n"
        "CALSCALE:GREGORIAN\r\n"
        + "".join(events)
        + "END:VCALENDAR\r\n"
    )
    return f"deadlines-{domain_key}-{lang}.ics", ics


def build_csv_tracker(domain_key: str, lang: str = "ru") -> tuple[str, str]:
    """Возвращает (filename, csv_content_with_utf8_bom) для Excel / Google Sheets."""
    if domain_key == "osek-patur":
        rows = {
            "ru": [
                "Дата,Клиент / Источник,Номер квитанции Sumit,Сумма (₪),Тип (Бизнес / Подарок / Личное),Входит в лимит 122833 ₪?,Комментарий",
                "2026-01-15,Клиент A (пример),1001,4500,Бизнес,Да,Оплата по договору",
                "2026-02-10,Родственник из-за границы (пример),-,20000,Подарок,НЕТ,Изолировано в 03-foreign-gift-shield/",
            ],
            "he": [
                "תאריך,לקוח / מקור,מספר קבלה ב-Sumit,סכום (₪),סוג (עסקי / מתנה / אישי),נכלל בתקרת 122833 ₪?,הערה",
                "2026-01-15,לקוח לדוגמה,1001,4500,עסקי,כן,תשלום על פי חוזה",
                "2026-02-10,קרוב משפחה מחו\"ל (דוגמה),-,20000,מתנה,לא,מופרד בתיקיית 03-foreign-gift-shield/",
            ],
            "en": [
                "Date,Client / Source,Sumit Receipt #,Amount (NIS),Type (Business / Gift / Personal),Counts Toward 122833 NIS Ceiling?,Notes",
                "2026-01-15,Client A (sample),1001,4500,Business,Yes,Contract payment",
                "2026-02-10,Family Abroad (sample),-,20000,Gift,NO,Isolated in 03-foreign-gift-shield/",
            ],
        }.get(lang) or []
    else:
        rows = {
            "ru": [
                "Дата,Канал (WhatsApp / Сайт / Телефон),Статус,Потрачено минут вручную,Подтверждено человеком?,Комментарий",
                "2026-12-02,WhatsApp,Новая заявка,5,Да,Тестовая запись пилота",
            ],
            "he": [
                "תאריך,ערוץ (ווטסאפ / אתר / טלפון),סטטוס,דקות עבודה ידנית,אושר על ידי אדם?,הערה",
                "2026-12-02,WhatsApp,ליד חדש,5,כן,רשומת בדיקה לפיילוט",
            ],
            "en": [
                "Date,Channel (WhatsApp / Web / Phone),Status,Manual Minutes,Human Approved?,Notes",
                "2026-12-02,WhatsApp,New Lead,5,Yes,Pilot test entry",
            ],
        }.get(lang) or []

    content = "\ufeff" + "\r\n".join(rows) + "\r\n"
    return f"tracker-{domain_key}-{lang}.csv", content


def build_gift_letter_template() -> tuple[str, str]:
    """Двуязычный шаблон письма-декларации о подарке из-за границы (HE + EN для банков Израиля)."""
    text = """# תצהיר מתנה כספית מחו"ל / Foreign Cash Gift Declaration Letter

> **הערה / Note:** טיוטת עזר לתיעוד מול הבנק בישראל ורשות המסים (אינה ייעוץ משפטי).
> Helpful template for Israeli bank AML compliance & record-keeping (not legal advice).

---

**Date / תאריך:** ____ / ____ / 202__

**To Whom It May Concern (Bank / Israel Tax Authority)**
**לכל מאן דבעי (בנק / רשות המסים בישראל)**

I, the undersigned, **[Full Name of Donor / שם מלא של נותן המתנה]**, Passport / ID No. **[Number]**, residing at **[Full Address Abroad]**, hereby declare as follows:

1. I am the **[Relationship: e.g., Mother / Father / Brother / Sister]** of **[Full Name of Recipient]**, Israeli ID No. **[ת.ז.]**.
2. On **[Date of Transfer]**, I transferred the sum of **[Amount & Currency]** to the Israeli bank account of **[Recipient Name]** as a **genuine, irrevocable, unconditional cash gift** made out of love and affection.
3. This transfer is **NOT** a loan (there is no obligation to repay), and it is **NOT** payment for any services, work, or business transaction.
4. The source of these funds is **[e.g., personal savings / salary / sale of property]**, lawfully earned and held in my account.

---

**אני החתום/ה מטה מצהיר/ה בזאת** כי הסכום שהועבר הינו **מתנה כספית אמיתית, בלתי חוזרת וללא כל תמורה** מקרוב משפחה, אינו מהווה הלוואה ואינו תשלום עבור עבודה או שירות כלשהו.

**Donor Signature / חתימת נותן המתנה:** ______________________
**Full Name / שם מלא:** ______________________
**Attachments / נספחים מומלצים:**
- [ ] Copy of Donor's Passport / צילום דרכון של הנותן
- [ ] Proof of Family Relationship / הוכחת קרבה משפחתית (תעודת לידה וכו׳)
- [ ] Bank Wire Confirmation / אישור העברה בנקאית (SWIFT)
"""
    return "foreign-gift-declaration-HE-EN.md", text.strip() + "\n"
