"""100% нативные триязычные (HE / RU / EN) отраслевые бенчмарки для SMB в Израиле."""

from __future__ import annotations

from typing import Any

BENCHMARKS_LAST_VERIFIED = "2026-12-02"

DOMAIN_BENCHMARKS: dict[str, dict[str, dict[str, Any]]] = {
    "osek-patur": {
        "ru": {
            "title": "Годовая отчётность и учёт עוסק פטור / עוסק זעיר",
            "sources": [
                "kolzchut.org.il — лимит עוסק פטור на 2026 год и режим עוסק זעיר",
                "greeninvoice.co.il — тарифы Morning и официальный MCP-шлюз",
                "slate.co.il / icount.co.il / keep.co.il — тарифы израильских сервисов учёта",
            ],
            "alternatives": [
                "Sumit: 0 ₪/мес (до 10 сертифицированных квитанций в месяц)",
                "Morning Basic: ~29 ₪/мес + НДС (годовая оплата, официальный MCP-шлюз)",
                "Keep: ~39 ₪/мес база / ~105 ₪/мес + НДС с личным бухгалтером",
                "Разовый годовой отчёт 1301 у живого יועץ מס: 500–1,200 ₪/год",
            ],
            "compliance": [
                "Лимит выручки עוסק פטור на 2026 год: 122,833 ₪ брутто (предупреждения на 80% и 90%)",
                "Режим עוסק זעיר: при расходах < 30% Налоговая списывает 30% автоматически без сбора чеков",
                "Взносы в пенсию для налоговых льгот (ניכוי + זיכוי 35%) должны пройти физически до 31 декабря",
                "Запрещены неофициальные банковские скраперы с паролями и автономная подача на Gov.il",
            ],
            "diff": [
                "При реальных расходах < 30% отключаем сбор чеков расходов и переходим на עוסק זעיר",
                "Для легальных квитанций выбираем Sumit (0 ₪/мес) или Morning (официальный MCP)",
                "Для банка, пенсии и Gov.il фиксируем Chrome с ручным входом владельца по SMS",
            ],
            "comparison_rows": [
                ["Вручную без системы", "0 ₪/год (высокий риск ошибок)", "Десятки часов весной", "Риск нарушить учёт קבלות и лимит"],
                ["Бухгалтер / Keep под ключ", "1,400–2,500 ₪/год", "Минимальное", "Удобно, но дороже для малого оборота"],
                ["Наш план (Sumit + עוסק זעיר + агент)", "0–410 ₪/год", "15 мин раз в квартал", "Максимум контроля и безопасности"],
            ],
            "pilot_steps": [
                ("Дни 1–3", "Открыть бесплатный Sumit (0 ₪/мес) и проверить статус עוסק זעיר на сайте Налоговой."),
                ("Дни 4–6", "Проверить пенсионные взносы до 31 декабря и собрать папку доказательств подарка (если был)."),
                ("Дни 7–10", "Подключить десктопного агента (Gmail MCP + Chrome с входом по SMS) и сделать сверку за 2 месяца."),
                ("Дни 11–14", "Проверить остаток до потолка 122,833 ₪ и добавить дедлайны .ics в календарь."),
            ],
        },
        "he": {
            "title": "דוח שנתי וניהול שוטף לעוסק פטור / עוסק זעיר",
            "sources": [
                "kolzchut.org.il — תקרת עוסק פטור לשנת 2026 ומסלול עוסק זעיר",
                "greeninvoice.co.il — מחירון Morning ושער MCP רשמי",
                "slate.co.il / icount.co.il / keep.co.il — מחירוני מערכות הנהלת חשבונות בישראל",
            ],
            "alternatives": [
                "Sumit (סאמיט): 0 ₪ לחודש (עד 10 קבלות מאושרות בחודש)",
                "Morning Basic (חשבונית ירוקה): כ-29 ₪ לחודש + מע\"מ (חיוב שנתי, כולל MCP רשמי)",
                "Keep (קיפ): כ-39 ₪ לחודש בסיסי / כ-105 ₪ לחודש + מע\"מ עם רואה חשבון אישי",
                "הגשת דוח שנתי 1301 חד-פעמית אצל יועץ מס / רו\"ח: 500–1,200 ₪ לשנה",
            ],
            "compliance": [
                "תקרת מחזור עוסק פטור לשנת 2026: 122,833 ₪ ברוטו (התראות ב-80% וב-90%)",
                "מסלול עוסק זעיר: בהוצאות מתחת ל-30% רשות המסים מכירה ב-30% הוצאות אוטומטית ללא איסוף קבלות",
                "הפקדות לפנסיה לצורך ניכוי וזיכוי מס (35%) חייבות להתבצע פיזית עד 31 בדצמבר",
                "איסור שימוש בסקרייפרים לא רשמיים לבנק ואיסור הגשה אוטומטית ב-Gov.il ללא אישור ידני",
            ],
            "diff": [
                "אם ההוצאות האמיתיות מתחת ל-30% — מבטלים איסוף קבלות חודשי ועוברים למסלול עוסק זעיר",
                "להפקת קבלות חוקיות בוחרים ב-Sumit (0 ₪ לחודש) או ב-Morning (עם MCP רשמי)",
                "עבור הבנק, קרן הפנסיה ו-Gov.il עובדים ב-Chrome עם כניסה ידנית שלך ב-SMS בלבד",
            ],
            "comparison_rows": [
                ["ניהול ידני ללא מערכת", "0 ₪ לשנה (סיכון גבוה לטעויות)", "עשרות שעות בסוף שנה", "סיכון בחריגת תקרה ובניהול קבלות"],
                ["רואה חשבון / Keep מלא", "1,400–2,500 ₪ לשנה", "מינימלי", "נוח אך יקר למחזור קטן"],
                ["התוכנית שלנו (Sumit + עוסק זעיר + סוכן)", "0–410 ₪ לשנה", "15 דקות ברבעון", "שליטה מלאה, פרטיות וחיסכון מקסימלי"],
            ],
            "pilot_steps": [
                ("ימים 1–3", "פתיחת חשבון חינמי ב-Sumit (0 ₪ לחודש) ובדיקת סטטוס עוסק זעיר באתר רשות המסים."),
                ("ימים 4–6", "בדיקת הפקדות פנסיה לפני 31 בדצמבר וסידור תיקיית הוכחות למתנה מחו\"ל (אם הייתה)."),
                ("ימים 7–10", "הפעלת הסוכן השולחני (Gmail MCP + Chrome עם כניסת SMS ידנית) והתאמת בנק לחודשיים אחרונים."),
                ("ימים 11–14", "אימות יתרה לתקרת 122,833 ₪ והוספת תזכורות .ics ליומן הטלפון."),
            ],
        },
        "en": {
            "title": "Osek Patur / Osek Zair Annual Tax Reporting (Israel)",
            "sources": [
                "kolzchut.org.il — 2026 Osek Patur ceiling & Osek Zair 30% track",
                "greeninvoice.co.il — Morning pricing & official MCP gateway",
                "slate.co.il / icount.co.il / keep.co.il — Israeli bookkeeping benchmarks",
            ],
            "alternatives": [
                "Sumit: 0 ₪/month (up to 10 legal receipts/month)",
                "Morning Basic: ~29 ₪/month + VAT (annual plan, official MCP gateway)",
                "Keep: ~39 ₪/month base / ~105 ₪/month + VAT with personal CPA",
                "One-time Form 1301 filing with an Israeli tax advisor: 500–1,200 ₪/year",
            ],
            "compliance": [
                "2026 Osek Patur gross revenue ceiling: 122,833 ₪ (alerts at 80% and 90%)",
                "Osek Zair track: if expenses are < 30%, Tax Authority grants automatic 30% deduction with zero receipt tracking",
                "Self-employed pension contributions must clear by Dec 31 to qualify for deduction & 35% credit",
                "No unofficial bank credential scrapers and no autonomous submission to Gov.il",
            ],
            "diff": [
                "When actual expenses are < 30%, drop monthly receipt scraping and use Osek Zair",
                "Use Sumit (0 ₪/mo) or Morning (official MCP) for legal receipts",
                "Use human-login Chrome (SMS 2FA) for banks, pension portals, and Gov.il",
            ],
            "comparison_rows": [
                ["Manual ad-hoc tracking", "0 ₪/year (high error risk)", "Dozens of hours", "Ceiling & receipt compliance risk"],
                ["Full CPA / Keep retainer", "1,400–2,500 ₪/year", "Minimal", "Convenient but costly for small turnover"],
                ["Our Plan (Sumit + Osek Zair + Agent)", "0–410 ₪/year", "15 min/quarter", "Full control, local privacy & low cost"],
            ],
            "pilot_steps": [
                ("Days 1–3", "Open free Sumit account (0 ₪/mo) and confirm Osek Zair eligibility on Tax Authority portal."),
                ("Days 4–6", "Verify Dec 31 pension contribution and organize Foreign Gift Shield folder if applicable."),
                ("Days 7–10", "Run desktop agent (read-only Gmail MCP + Chrome SMS login) to reconcile last 2 months."),
                ("Days 11–14", "Verify remaining room under 122,833 ₪ ceiling and import .ics deadline reminders."),
            ],
        },
    },
    "clinics-beauty": {
        "ru": {
            "title": "Клиники, эстетика, салоны красоты и фитнес",
            "sources": [
                "tor4you.co.il / arboxapp.com / easybusy.co.il — системы онлайн-записи в Израиле",
                "gov.il — Закон о защите приватности (Поправка 13) и Закон о спаме (ст. 30А)",
            ],
            "alternatives": [
                "Tor4You / EasyBusy / Arbox: готовая запись + WhatsApp-напоминания (~100–250 ₪/мес)",
                "Morning / Sumit + Grow (Meshulam) / CardCom: предоплата и защита от no-show",
            ],
            "compliance": [
                "חוק הגנת הפרטיות (Поправка 13): медицинские анкеты и фото не отправлять в публичные ИИ с обучением",
                "חוק הספאם (ст. 30А): промо-рассылки строго по opt-in с кнопкой отписки הסר",
                "Окно Шаббата (שבת וחגים): напоминания на воскресенье отправлять в четверг/пятницу до захода солнца",
                "Только официальный WhatsApp Business API (защита рабочего номера от блокировки)",
            ],
            "diff": [
                "Не строим кастомного бота записи с нуля — берём готовый израильский сервис записи (Tier 0)",
                "ИИ-ассистент остаётся только на FAQ и первичном ответе со ссылкой на запись",
                "Закладываем правило 10 минут для обучения нового администратора и «тихое окно» на Шаббат",
            ],
            "comparison_rows": [
                ["Запись вручную в WhatsApp", "0 ₪/мес", "1–2 часа/день", "Потеря 15–30% выручки из-за no-show"],
                ["Кастомный ИИ-бот с нуля", "500–1,500 ₪/мес + сборка", "Сложно чинить", "Ломается при уходе админа"],
                ["Наш план (Tor4You/Arbox + лёгкий FAQ)", "100–250 ₪/мес", "10 мин на обучение", "Надёжно, соблюдает תיקון 13 и Шаббат"],
            ],
            "pilot_steps": [
                ("Дни 1–3", "Выбрать и настроить базовый календарь записи (Tor4You / Arbox / EasyBusy) + прайс."),
                ("Дни 4–7", "Включить авто-напоминания за 24 часа с учётом Шаббата и предоплату через Grow/CardCom."),
                ("Дни 8–11", "Добавить быстрый FAQ-ответчик со ссылкой на запись (без сбора меданкет в ИИ)."),
                ("Дни 12–14", "Замерить снижение no-show и проверить, осваивает ли админ систему за 10 минут."),
            ],
        },
        "he": {
            "title": "קליניקות, אסתטיקה, מכוני יופי וסטודיו",
            "sources": [
                "tor4you.co.il / arboxapp.com / easybusy.co.il — מערכות זימון תורים מובילות בישראל",
                "gov.il — חוק הגנת הפרטיות (תיקון 13) וחוק הספאם (סעיף 30א)",
            ],
            "alternatives": [
                "Tor4You / EasyBusy / Arbox: זימון תורים אונליין + תזכורות ווטסאפ (כ-100–250 ₪ לחודש)",
                "Morning / Sumit + Grow (משולם) / CardCom: מקדמה ואשראי לביטחון נגד אי-הגעות",
            ],
            "compliance": [
                "חוק הגנת הפרטיות (תיקון 13): אין להזין שאלוני בריאות או תמונות מטופלים למודלי AI ציבוריים",
                "חוק הספאם (סעיף 30א): דיוור מבצעים מותר רק בהסכמה מפורשת (opt-in) וכפתור הסר",
                "חלון שבת וחגים: תזכורות לתורים ביום ראשון נשלחות בחמישי או בשישי לפני כניסת שבת",
                "עבודה אך ורק מול WhatsApp Business API רשמי למניעת חסימת המספר העסקי",
            ],
            "diff": [
                "לא בונים בוט תורים מאפס — מטמיעים מערכת תורים ישראלית מוכנה (Tier 0)",
                "הסוכן החכם מטפל רק בשאלות נפוצות (מחירון, חניה, הכנה) ומפנה לקישור קביעת תור",
                "מוסיפים כלל של 10 דקות הכשרה לפקידת קבלה חדשה וחלון שקט בשבתות וחגים",
            ],
            "comparison_rows": [
                ["תיאום ידני בווטסאפ", "0 ₪ לחודש", "1–2 שעות ביום", "אובדן 15–30% הכנסות מביטולים ואי-הגעה"],
                ["בניית בוט AI מותאם מאפס", "500–1,500 ₪ לחודש + פיתוח", "תחזוקה מורכבת", "תלות במפתח וסיכון פרטיות"],
                ["התוכנית שלנו (מערכת תורים + FAQ)", "100–250 ₪ לחודש", "10 דקות הטמעה", "יציב, חוקי ושומר על שבת ופרטיות"],
            ],
            "pilot_steps": [
                ("ימים 1–3", "הגדרת יומן ומחירון במערכת תורים מוכנה (Tor4You / Arbox / EasyBusy)."),
                ("ימים 4–7", "הפעלת תזכורות אוטומטיות 24 שעות מראש (כולל חלון שבת) ומדיניות ביטול עם Grow/CardCom."),
                ("ימים 8–11", "חיבור מענה מהיר לשאלות נפוצות עם קישור לתור (ללא איסוף מידע רפואי ב-AI)."),
                ("ימים 12–14", "מדידת ירידה ב-no-show ובדיקה שעובדת חדשה לומדת את המערכת ב-10 דקות."),
            ],
        },
        "en": {
            "title": "Clinics, Aesthetics, Beauty & Fitness Studios (Israel)",
            "sources": [
                "tor4you.co.il / arboxapp.com / easybusy.co.il — Israeli booking SaaS",
                "gov.il — Israel Privacy Law (Amendment 13) & Anti-Spam Law (Section 30A)",
            ],
            "alternatives": [
                "Tor4You / EasyBusy / Arbox: online booking + WhatsApp reminders (~100–250 ₪/mo)",
                "Morning / Sumit + Grow (Meshulam) / CardCom: card-on-file & no-show protection",
            ],
            "compliance": [
                "Privacy Law Amendment 13: never send health forms or patient photos to public training LLMs",
                "Anti-Spam Law (30A): promotional blasts require explicit opt-in and one-click unsubscribe",
                "Shabbat & Holiday quiet window: send Sunday reminders on Thursday or Friday before sundown",
                "Official WhatsApp Business API only to avoid losing the clinic's phone number",
            ],
            "diff": [
                "Skip building a custom booking bot — deploy proven Israeli booking SaaS (Tier 0)",
                "Limit AI assistant to FAQ answers + booking link handoff",
                "Enforce a 10-minute receptionist onboarding rule and Shabbat quiet window",
            ],
            "comparison_rows": [
                ["Manual WhatsApp booking", "0 ₪/mo", "1–2 hrs/day", "15–30% revenue lost to no-shows"],
                ["Custom AI booking bot", "500–1,500 ₪/mo + build", "High maintenance", "Breaks when staff changes"],
                ["Our Plan (Local SaaS + FAQ)", "100–250 ₪/mo", "10-min training", "Reliable, privacy-safe & Shabbat-aware"],
            ],
            "pilot_steps": [
                ("Days 1–3", "Configure services & schedule in Tor4You / Arbox / EasyBusy."),
                ("Days 4–7", "Enable 24h reminders with Shabbat quiet hours + card-on-file via Grow/CardCom."),
                ("Days 8–11", "Add FAQ assistant with booking link (strictly zero medical data in AI)."),
                ("Days 12–14", "Measure no-show drop and validate 10-minute staff onboarding."),
            ],
        },
    },
    "local-services": {
        "ru": {
            "title": "Локальные услуги, мастера и WhatsApp-заявки",
            "sources": [
                "fireberry.com / monday.com — популярные CRM для SMB в Израиле",
                "greeninvoice.co.il / icount.co.il — сметы (הצעות מחיר) и MCP-коннекторы",
                "gov.il — חוק הספאם (ст. 30А) и правила WhatsApp Business API",
            ],
            "alternatives": [
                "WhatsApp Business + форма квалификации + таблица: 0 ₪/мес (если < 15 заявок/нед)",
                "Make + официальный WhatsApp Business API + Monday / Fireberry (~80–250 ₪/мес)",
                "Morning / iCount с MCP для быстрых черновиков смет (הצעות מחיר)",
            ],
            "compliance": [
                "חוק הספאם (ст. 30А): ответ на входящий лид законен, холодные рассылки без opt-in запрещены",
                "Финансовая граница: ИИ называет только ориентировочный диапазон; финальную смету подтверждает владелец",
                "Защита номера: только официальный WhatsApp Business API, без серых автоответчиков",
                "Вежливый ночной и шаббатний режим автоответа",
            ],
            "diff": [
                "Заменяем ручной разбор чатов на 3 квалификационных вопроса + карточку в CRM",
                "Добавляем подтверждение сметы (הצעת מחיר) человеком перед отправкой клиенту",
                "Включаем ручную эскалацию при голосовых на иврите/русском с низкой уверенностью",
            ],
            "comparison_rows": [
                ["Разбор WhatsApp вечером вручную", "0 ₪/мес", "1–3 часа/вечер", "Лиды остывают за 3–4 часа"],
                ["Полностью автономный ИИ-продавец", "400–1,000 ₪/мес", "Риск ошибок в цене", "Галлюцинации смет и жалобы клиентов"],
                ["Наш план (Квалификация + черновик сметы)", "0–200 ₪/мес", "15 мин/день", "Ответ за 1 минуту + контроль цены владельцем"],
            ],
            "pilot_steps": [
                ("Дни 1–3", "Описать 3 вопроса квалификации (город, задача, срочность/фото) и диапазон цен."),
                ("Дни 4–7", "Настроить быструю запись входящих заявок в Monday/Fireberry или Google Таблицу."),
                ("Дни 8–11", "Подключить подготовку черновика сметы в Morning/Sumit на подтверждение владельцем."),
                ("Дни 12–14", "Проверить скорость первого ответа и работу ночного/шаббатнего режима."),
            ],
        },
        "he": {
            "title": "נותני שירות מקומיים, בעלי מקצוע ולידים בווטסאפ",
            "sources": [
                "fireberry.com / monday.com — מערכות CRM מובילות לעסקים קטנים בישראל",
                "greeninvoice.co.il / icount.co.il — הצעות מחיר וחיבורי MCP",
                "gov.il — חוק הספאם (סעיף 30א) ומדיניות WhatsApp Business API",
            ],
            "alternatives": [
                "WhatsApp Business + טופס סינון קצר + טבלה: 0 ₪ לחודש (עד 15 לידים בשבוע)",
                "Make + WhatsApp Business API רשמי + Monday / Fireberry (כ-80–250 ₪ לחודש)",
                "Morning / iCount עם MCP להכנת טיוטות הצעת מחיר מהירות",
            ],
            "compliance": [
                "חוק הספאם (סעיף 30א): מענה לליד נכנס מותר; שליחת דיוור קר ללא opt-in אסורה",
                "גבול פיננסי: ה-AI מציג רק טווח משוער; הצעת מחיר סופית מאושרת תמיד על ידי בעל העסק",
                "הגנה על המספר העסקי: רק WhatsApp Business API רשמי, ללא בוטים אפורים",
                "מענה אוטומטי מכבד בשעות הלילה ובשבתות וחגים",
            ],
            "diff": [
                "מחליפים סינון ידני ב-3 שאלות מיקוד קצרות + פתיחת כרטיס מסודר ב-CRM",
                "מוסיפים אישור ידני של בעל העסק לפני שליחת הצעת מחיר ללקוח",
                "מגדירים העברה לאדם במקרה של הודעות קוליות לא ברורות או תמונות מורכבות",
            ],
            "comparison_rows": [
                ["מענה ידני בווטסאפ בערב", "0 ₪ לחודש", "1–3 שעות בערב", "לידים מתקררים ועוברים למתחרים"],
                ["סוכן מכירות אוטונומי מלא", "400–1,000 ₪ לחודש", "סיכון טעויות תמחור", "הזיות מחיר ואובדן אמון"],
                ["התוכנית שלנו (סינון מהיר + טיוטת הצעה)", "0–200 ₪ לחודש", "15 דקות ביום", "תגובה תוך דקה ושליטה מלאה במחיר"],
            ],
            "pilot_steps": [
                ("ימים 1–3", "ניסוח 3 שאלות סינון (עיר, תקלה/צורך, תמונה/דחיפות) וטווחי מחיר."),
                ("ימים 4–7", "חיבור קליטת לידים אוטומטית ל-Monday / Fireberry או לגיליון מסודר."),
                ("ימים 8–11", "הפקת טיוטת הצעת מחיר ב-Morning / Sumit לאישור שלך בלחיצה."),
                ("ימים 12–14", "בדיקת זמן תגובה ראשון ואימות מצב שקט בלילה ובשבת."),
            ],
        },
        "en": {
            "title": "Local Services, Trades & WhatsApp Lead Intake (Israel)",
            "sources": [
                "fireberry.com / monday.com — Leading Israeli SMB CRMs",
                "greeninvoice.co.il / icount.co.il — Quotes & MCP connectors",
                "gov.il — Israel Anti-Spam Law (30A) & WhatsApp Business API rules",
            ],
            "alternatives": [
                "WhatsApp Business quick replies + Tally form + sheet: 0 ₪/mo (< 15 leads/week)",
                "Make + official WhatsApp Business API + Monday / Fireberry (~80–250 ₪/mo)",
                "Morning / iCount MCP for fast draft quotes",
            ],
            "compliance": [
                "Anti-Spam Law (30A): replying to inbound leads is legal; cold blasts without opt-in are illegal",
                "Pricing guardrail: AI gives approved ranges only; human approves every final quote",
                "Phone number safety: official WhatsApp Business API only",
                "Polite after-hours and Shabbat auto-responder",
            ],
            "diff": [
                "Replace messy chat triage with 3 qualification questions + clean CRM card",
                "Require owner sign-off before sending any final quote",
                "Add human escalation for unclear voice notes or complex site photos",
            ],
            "comparison_rows": [
                ["Manual evening WhatsApp replies", "0 ₪/mo", "1–3 hrs/evening", "Leads go cold within hours"],
                ["Fully autonomous AI closer", "400–1,000 ₪/mo", "Pricing error risk", "Hallucinated quotes hurt trust"],
                ["Our Plan (Triage + Draft Quotes)", "0–200 ₪/mo", "15 min/day", "1-minute response + owner price control"],
            ],
            "pilot_steps": [
                ("Days 1–3", "Define 3 qualification questions (city, job, photo/urgency) & price ranges."),
                ("Days 4–7", "Route inbound leads into Monday / Fireberry or structured sheet."),
                ("Days 8–11", "Add draft quote generation in Morning / Sumit for one-click owner approval."),
                ("Days 12–14", "Verify 1-minute response time and after-hours/Shabbat behavior."),
            ],
        },
    },
    "small-ecommerce": {
        "ru": {
            "title": "Малый интернет-магазин и локальная розница",
            "sources": [
                "shopify.com / wix.com + grow.business / cardcom.co.il",
                "chita-il.com / hfd.co.il — израильские службы доставки и трекинг",
                "kolzchut.org.il — Закон о защите прав потребителей Израиля (חוק הגנת הצרכן)",
            ],
            "alternatives": [
                "Нативная связка Магазин → Grow/CardCom → Morning/Sumit для автовыставления חשבונית מס קבלה",
                "Авто-трекинг Chita / HFD (снимает ~50% вопросов «где посылка» без ИИ)",
            ],
            "compliance": [
                "חוק הגנת הצרכן: бот не вправе отказывать в законном возврате (14 дней / до 4 мес для льготных групп)",
                "No Auto-Refund: возврат денег (זיכוי) и отмену заказа подтверждает только человек",
                "חוק הספאם: брошенные корзины и акции строго при наличии чекбокса opt-in при заказе",
                "Еженедельная сверка ручных переводов Bit, чтобы не пропустить קבלות",
            ],
            "diff": [
                "Первой очередью включаем детерминированную связку оплат, счетов и трекинга (Tier 1)",
                "ИИ-помощник получает только read-only доступ к статусу заказа и FAQ (без права возврата)",
                "Добавляем чек ручных оплат Bit в еженедельную сверку",
            ],
            "comparison_rows": [
                ["Ручные накладные и ответы в чате", "0 ₪/мес", "2+ часа/день", "Ошибки в трекинге и забытые квитанции Bit"],
                ["Полный AI-менеджер с правом возвратов", "400–900 ₪/мес", "Высокий фин. риск", "Риск ошибочных возвратов и нарушения закона"],
                ["Наш план (Tier 1 связка + read-only FAQ)", "50–180 ₪/мес", "20 мин/неделю", "Автосчета, автотрекинг и ноль авто-возвратов"],
            ],
            "pilot_steps": [
                ("Дни 1–3", "Включить автовыставление квитанций между магазином, Grow/CardCom и Morning/Sumit."),
                ("Дни 4–7", "Активировать автоматические уведомления трекинга Chita / HFD."),
                ("Дни 8–11", "Запустить read-only FAQ по размерам, доставке и законной политике возврата."),
                ("Дни 12–14", "Проверить еженедельную сверку ручных оплат Bit и снижение обращений в поддержку."),
            ],
        },
        "he": {
            "title": "חנות אונליין קטנה ואי-קומרס בישראל",
            "sources": [
                "shopify.com / wix.com + grow.business / cardcom.co.il",
                "chita-il.com / hfd.co.il — חברות שילוח ומעקב משלוחים בישראל",
                "kolzchut.org.il — חוק הגנת הצרכן (ביטול עסקה מרחוק)",
            ],
            "alternatives": [
                "חיבור מובנה חנות ← Grow/CardCom ← Morning/Sumit להפקת חשבונית מס קבלה אוטומטית",
                "עדכוני משלוח אוטומטיים של צ׳יטה / HFD (חותכים כ-50% מפניות ״איפה החבילה״ בלי AI)",
            ],
            "compliance": [
                "חוק הגנת הצרכן: לבוט אסור להמציא סירוב לביטול עסקה (14 יום / עד 4 חודשים לאוכלוסיות מוגנות)",
                "ללא זיכוי אוטומטי: החזר כספי וביטול הזמנה מאושרים אך ורק על ידי אדם",
                "חוק הספאם: תזכורות עגלה נטושה ומבצעים רק עם תיבת הסכמה (opt-in) בקופה",
                "התאמה שבועית להעברות Bit ידניות כדי לא לפספס הפקת קבלה",
            ],
            "diff": [
                "קודם מחברים אוטומציה דטרמיניסטית לתשלומים, קבלות ומעקב משלוח (Tier 1)",
                "סוכן ה-AI מקבל גישת קריאה בלבד לסטטוס הזמנה ול-FAQ (ללא הרשאת זיכוי)",
                "מוסיפים בדיקה שבועית של תשלומי Bit ידניים",
            ],
            "comparison_rows": [
                ["טיפול ידני במשלוחים ובפניות", "0 ₪ לחודש", "מעל שעתיים ביום", "טעויות מעקב וקבלות Bit שנשכחות"],
                ["סוכן AI אוטונומי עם גישת זיכוי", "400–900 ₪ לחודש", "סיכון פיננסי גבוה", "סכנת החזרים שגויים והפרת חוק"],
                ["התוכנית שלנו (אוטומציית Tier 1 + FAQ)", "50–180 ₪ לחודש", "20 דקות בשבוע", "קבלות ומעקב אוטומטיים ללא זיכוי אוטומטי"],
            ],
            "pilot_steps": [
                ("ימים 1–3", "חיבור הפקת קבלות אוטומטית בין החנות, Grow/CardCom ו-Morning/Sumit."),
                ("ימים 4–7", "הפעלת עדכוני משלוח אוטומטיים מצ׳יטה / HFD."),
                ("ימים 8–11", "הפעלת מענה FAQ לקריאה בלבד (מידות, משלוח ומדיניות החזרה חוקית)."),
                ("ימים 12–14", "בדיקת התאמת Bit שבועית ומדידת ירידה בפניות שירות."),
            ],
        },
        "en": {
            "title": "Small E-Commerce & Local Retail (Israel)",
            "sources": [
                "shopify.com / wix.com + grow.business / cardcom.co.il",
                "chita-il.com / hfd.co.il — Israeli courier & tracking services",
                "kolzchut.org.il — Israel Consumer Protection Law (remote cancellation)",
            ],
            "alternatives": [
                "Native Store → Grow/CardCom → Morning/Sumit auto-invoicing (zero AI needed)",
                "Automated Chita / HFD delivery tracking alerts (cuts ~50% of 'where is my order' tickets)",
            ],
            "compliance": [
                "Consumer Protection Law: bot must never invent unlawful return denials (14 days / up to 4 months for protected groups)",
                "No Auto-Refund: all refunds and order cancellations require human approval",
                "Anti-Spam Law: abandoned cart & promo messages require checkout opt-in",
                "Weekly reconciliation for manual Bit transfers so receipts are never missed",
            ],
            "diff": [
                "Start with deterministic payment, invoicing & tracking automation (Tier 1)",
                "Restrict AI support assistant to read-only order status + FAQ (zero refund rights)",
                "Add a weekly manual Bit payment reconciliation check",
            ],
            "comparison_rows": [
                ["Manual labels & support chats", "0 ₪/mo", "2+ hrs/day", "Tracking errors & missed Bit receipts"],
                ["Autonomous AI agent with refund rights", "400–900 ₪/mo", "High financial risk", "Accidental refunds & legal risk"],
                ["Our Plan (Tier 1 stack + read-only FAQ)", "50–180 ₪/mo", "20 min/week", "Auto-invoices, tracking & zero auto-refunds"],
            ],
            "pilot_steps": [
                ("Days 1–3", "Connect Store → Grow/CardCom → Morning/Sumit auto-invoicing."),
                ("Days 4–7", "Enable automated Chita / HFD shipping status alerts."),
                ("Days 8–11", "Launch read-only FAQ assistant (sizes, shipping, lawful returns)."),
                ("Days 12–14", "Verify weekly Bit reconciliation and support ticket drop."),
            ],
        },
    },
}

TIER_REASONS: dict[str, dict[str, str]] = {
    "tier_-1": {
        "ru": "Операция слишком редкая — честный отказ от сложной автоматизации: достаточно простого шаблона и чеклиста.",
        "he": "הפעולה נדירה מדי — המלצה כנה לא לבנות אוטומציה יקרה: תבנית פשוטה וצ׳קליסט מספיקים לחלוטין.",
        "en": "Operation is too infrequent — honest refusal to over-engineer: a simple template and checklist are enough.",
    },
    "osek_under_30": {
        "ru": "Оптимальный гибрид (Tier 0 + лёгкий Tier 2): бесплатный Sumit + режим עוסק זעיר (авто-30% расходов) + десктопный ассистент через Gmail MCP и Chrome с вашим входом по SMS.",
        "he": "שילוב אופטימלי (Tier 0 + Tier 2 קל): Sumit חינמי + מסלול עוסק זעיר (30% הוצאות אוטומטית) + סוכן שולחני דרך Gmail MCP ו-Chrome עם כניסה ידנית שלך ב-SMS.",
        "en": "Optimal hybrid (Tier 0 + light Tier 2): free Sumit + Osek Zair (30% auto-expenses) + desktop assistant via read-only Gmail MCP and human-login Chrome.",
    },
    "clinics_tier_0": {
        "ru": "Готовый израильский сервис записи (Tor4You / Arbox / EasyBusy) закрывает 80% боли дешевле и надёжнее кастомного агента.",
        "he": "מערכת תורים ישראלית מוכנה (Tor4You / Arbox / EasyBusy) פותרת 80% מהכאב בזול ובאמינות גבוהה יותר מבוט מותאם.",
        "en": "A ready-made Israeli booking SaaS (Tor4You / Arbox / EasyBusy) solves 80% of the pain cheaper and more reliably than a custom bot.",
    },
    "ecommerce_tier_1": {
        "ru": "Детерминированная связка Магазин → Платёжный шлюз → Квитанции + трекинг доставки (Tier 1), с опциональным read-only FAQ поверх.",
        "he": "אוטומציה דטרמיניסטית חנות ← סליקה ← קבלות + מעקב משלוח (Tier 1), עם שכבת FAQ לקריאה בלבד מעל.",
        "en": "Deterministic Store → Payment → Receipts + courier tracking pipeline (Tier 1), with optional read-only FAQ on top.",
    },
    "default_tier_2": {
        "ru": "Автоматизация / управляемый десктопный ассистент с узким ИИ-шагом (Tier 2): безопасные коннекторы + Chrome с ручным входом и подтверждением критичных действий человеком.",
        "he": "אוטומציה / סוכן שולחני מבוקר עם שלב AI ממוקד (Tier 2): חיבורים מאובטחים + Chrome בכניסה ידנית ואישור אנושי לכל פעולה קריטית.",
        "en": "Managed automation / desktop assistant with a focused AI step (Tier 2): safe read-only connectors + human-login Chrome and human sign-off on critical actions.",
    },
}


def get_benchmark(domain_key: str, lang: str = "ru") -> dict[str, Any]:
    domain_map = DOMAIN_BENCHMARKS.get(domain_key, DOMAIN_BENCHMARKS["osek-patur"])
    return domain_map.get(lang) or domain_map["ru"]


def recommend_tier(
    domain_key: str,
    monthly_volume: str,
    budget_nis: float,
    expenses_under_30: bool = False,
    lang: str = "ru",
) -> tuple[str, str]:
    """Подбирает минимально достаточный Tier на языке пользователя (HE / RU / EN)."""
    vol = monthly_volume.lower()
    l = lang if lang in ("ru", "he", "en") else "ru"
    if any(k in vol for k in ("до 5", "1-5", "меньше 5", "редко", "עד 5", "under 5")):
        return "tier_-1", TIER_REASONS["tier_-1"][l]
    if domain_key == "osek-patur" and expenses_under_30:
        return "tier_2", TIER_REASONS["osek_under_30"][l]
    if domain_key == "clinics-beauty" and budget_nis <= 250:
        return "tier_0", TIER_REASONS["clinics_tier_0"][l]
    if domain_key == "small-ecommerce":
        return "tier_1", TIER_REASONS["ecommerce_tier_1"][l]
    return "tier_2", TIER_REASONS["default_tier_2"][l]
