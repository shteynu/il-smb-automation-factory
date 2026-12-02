"""100% нативные триязычные (HE / RU / EN) отраслевые бенчмарки для SMB в Израиле.

Все тексты написаны простым деловым языком без технического жаргона.
"""

from __future__ import annotations

from typing import Any

BENCHMARKS_LAST_VERIFIED = "2026-12-02"

TIER_HUMAN_LABELS: dict[str, dict[str, str]] = {
    "tier_-1": {
        "ru": "Лучше оставить вручную (без трат)",
        "he": "עדיף להשאיר ידני (ללא הוצאות)",
        "en": "Best Kept Manual (No Extra Spend)",
    },
    "tier_0": {
        "ru": "Готовый сервис (без настройки с нуля)",
        "he": "שירות מוכן (בלי לבנות מאפס)",
        "en": "Ready-Made Service (No Custom Build)",
    },
    "tier_1": {
        "ru": "Простая связка готовых сервисов",
        "he": "חיבור פשוט בין שירותים קיימים",
        "en": "Simple Connection of Ready Tools",
    },
    "tier_2": {
        "ru": "Готовый сервис + умный помощник",
        "he": "שירות מוכן + עוזר חכם",
        "en": "Ready Service + Smart Assistant",
    },
    "tier_3": {
        "ru": "Продвинутый ИИ-помощник",
        "he": "עוזר AI מתקדם",
        "en": "Advanced AI Assistant",
    },
}

DOMAIN_BENCHMARKS: dict[str, dict[str, dict[str, Any]]] = {
    "osek-patur": {
        "ru": {
            "title": "Годовая отчётность и учёт עוסק פטור / עוסק זעיר",
            "sources": [
                "kolzchut.org.il — лимит עוסק פטור на 2026 год и режим עוסק זעיר",
                "greeninvoice.co.il — тарифы Morning и прямое подключение помощника",
                "slate.co.il / icount.co.il / keep.co.il — тарифы израильских программ учёта",
            ],
            "alternatives": [
                "Sumit: 0 ₪/мес (до 10 официальных квитанций в месяц)",
                "Morning Basic: ~29 ₪/мес + НДС (годовая оплата, есть прямое подключение к ИИ-помощнику)",
                "Keep: ~39 ₪/мес база / ~105 ₪/мес + НДС с личным бухгалтером",
                "Разовый годовой отчёт 1301 у живого налогового консультанта (יועץ מס): 500–1,200 ₪/год",
            ],
            "compliance": [
                "Лимит выручки עוסק פטור на 2026 год: 122,833 ₪ брутто (предупреждения на 80% и 90%)",
                "Режим עוסק זעיר: при расходах меньше 30% Налоговая списывает 30% автоматически без сбора чеков",
                "Взносы в пенсию для налоговых льгот (ניכוי + זיכוי 35%) должны пройти физически до 31 декабря",
                "Никогда не передавайте пароли от банка сторонним программам; вход в банк и на Gov.il всегда делаете вы лично по SMS",
            ],
            "diff": [
                "При реальных расходах меньше 30% убираем ежемесячный сбор чеков и используем режим עוסק זעיר",
                "Для официальных квитанций выбираем бесплатный Sumit (0 ₪/мес) или Morning",
                "Для банка, пенсионного кабинета и Налоговой вы заходите сами в Chrome по SMS, а помощник помогает сверить цифры",
            ],
            "comparison_rows": [
                ["Вручную без системы", "0 ₪/год (высокий риск ошибок)", "Десятки часов весной", "Риск нарушить учёт квитанций и превысить лимит"],
                ["Бухгалтер / Keep под ключ", "1,400–2,500 ₪/год", "Минимальное", "Удобно, но дорого при небольшом обороте"],
                ["Наш план (Sumit + עוסק זעיר + помощник)", "0–410 ₪/год", "15 мин раз в квартал", "Полный контроль, приватность и минимум трат"],
            ],
            "pilot_steps": [
                ("Дни 1–3", "Открыть бесплатный Sumit (0 ₪/мес) и проверить статус עוסק זעיר на сайте Налоговой."),
                ("Дни 4–6", "Проверить пенсионные взносы до 31 декабря и собрать отдельную папку для документов по подарку (если был)."),
                ("Дни 7–10", "Подключить помощника к почте (только просмотр нужных справок) и провести сверку с банком за 2 месяца."),
                ("Дни 11–14", "Проверить остаток до лимита 122,833 ₪ и добавить напоминания о сроках в календарь телефона."),
            ],
        },
        "he": {
            "title": "דוח שנתי וניהול שוטף לעוסק פטור / עוסק זעיר",
            "sources": [
                "kolzchut.org.il — תקרת עוסק פטור לשנת 2026 ומסלול עוסק זעיר",
                "greeninvoice.co.il — מחירון Morning וחיבור ישיר לעוזר חכם",
                "slate.co.il / icount.co.il / keep.co.il — מחירוני מערכות הנהלת חשבונות בישראל",
            ],
            "alternatives": [
                "Sumit (סאמיט): 0 ₪ לחודש (עד 10 קבלות מאושרות בחודש)",
                "Morning Basic (חשבונית ירוקה): כ-29 ₪ לחודש + מע\"מ (חיוב שנתי, כולל חיבור ישיר לעוזר חכם)",
                "Keep (קיפ): כ-39 ₪ לחודש בסיסי / כ-105 ₪ לחודש + מע\"מ עם רואה חשבון אישי",
                "הגשת דוח שנתי 1301 חד-פעמית אצל יועץ מס / רו\"ח: 500–1,200 ₪ לשנה",
            ],
            "compliance": [
                "תקרת מחזור עוסק פטור לשנת 2026: 122,833 ₪ ברוטו (התראות ב-80% וב-90%)",
                "מסלול עוסק זעיר: בהוצאות מתחת ל-30% רשות המסים מכירה ב-30% הוצאות אוטומטית ללא איסוף קבלות",
                "הפקדות לפנסיה לצורך ניכוי וזיכוי מס (35%) חייבות להתבצע פיזית עד 31 בדצמבר",
                "לא מוסרים סיסמאות בנק לשום תוכנה חיצונית; הכניסה לבנק ול-Gov.il תמיד נעשית על ידך ב-SMS",
            ],
            "diff": [
                "אם ההוצאות האמיתיות מתחת ל-30% — מבטלים איסוף קבלות חודשי ועוברים למסלול עוסק זעיר",
                "להפקת קבלות חוקיות בוחרים ב-Sumit חינמי (0 ₪ לחודש) או ב-Morning",
                "עבור הבנק, קרן הפנסיה ורשות המסים את/ה נכנס/ת עצמאית ב-Chrome ב-SMS, והעוזר מסייע בהתאמת הנתונים",
            ],
            "comparison_rows": [
                ["ניהול ידני ללא מערכת", "0 ₪ לשנה (סיכון גבוה לטעויות)", "עשרות שעות בסוף שנה", "סיכון בחריגת תקרה ובניהול קבלות"],
                ["רואה חשבון / Keep מלא", "1,400–2,500 ₪ לשנה", "מינימלי", "נוח אך יקר למחזור קטן"],
                ["התוכנית שלנו (Sumit + עוסק זעיר + עוזר)", "0–410 ₪ לשנה", "15 דקות ברבעון", "שליטה מלאה, פרטיות וחיסכון מקסימלי"],
            ],
            "pilot_steps": [
                ("ימים 1–3", "פתיחת חשבון חינמי ב-Sumit (0 ₪ לחודש) ובדיקת סטטוס עוסק זעיר באתר רשות המסים."),
                ("ימים 4–6", "בדיקת הפקדות פנסיה לפני 31 בדצמבר וסידור תיקייה נפרדת למסמכי מתנה מחו\"ל (אם הייתה)."),
                ("ימים 7–10", "חיבור העוזר למייל (לקריאת אישורים בלבד) והתאמת בנק לחודשיים האחרונים דרך Chrome."),
                ("ימים 11–14", "אימות יתרה לתקרת 122,833 ₪ והוספת תזכורות ליומן הטלפון."),
            ],
        },
        "en": {
            "title": "Osek Patur / Osek Zair Annual Tax Reporting (Israel)",
            "sources": [
                "kolzchut.org.il — 2026 Osek Patur ceiling & Osek Zair 30% track",
                "greeninvoice.co.il — Morning pricing & direct assistant connection",
                "slate.co.il / icount.co.il / keep.co.il — Israeli bookkeeping benchmarks",
            ],
            "alternatives": [
                "Sumit: 0 ₪/month (up to 10 official receipts/month)",
                "Morning Basic: ~29 ₪/month + VAT (annual plan, direct assistant connection)",
                "Keep: ~39 ₪/month base / ~105 ₪/month + VAT with personal CPA",
                "One-time Form 1301 filing with an Israeli tax advisor: 500–1,200 ₪/year",
            ],
            "compliance": [
                "2026 Osek Patur gross revenue ceiling: 122,833 ₪ (alerts at 80% and 90%)",
                "Osek Zair track: if expenses are under 30%, Tax Authority grants automatic 30% deduction with zero receipt tracking",
                "Self-employed pension contributions must clear by Dec 31 to qualify for tax deduction & 35% credit",
                "Never share bank passwords with third-party apps; bank & Gov.il SMS logins are always done by you",
            ],
            "diff": [
                "When actual expenses are under 30%, drop monthly receipt tracking and use Osek Zair",
                "Use free Sumit (0 ₪/mo) or Morning for legal receipts",
                "Log into banks, pension portals, and Gov.il yourself in Chrome while the assistant helps reconcile numbers",
            ],
            "comparison_rows": [
                ["Manual ad-hoc tracking", "0 ₪/year (high error risk)", "Dozens of hours", "Ceiling & receipt compliance risk"],
                ["Full CPA / Keep retainer", "1,400–2,500 ₪/year", "Minimal", "Convenient but costly for small turnover"],
                ["Our Plan (Sumit + Osek Zair + Assistant)", "0–410 ₪/year", "15 min/quarter", "Full control, local privacy & low cost"],
            ],
            "pilot_steps": [
                ("Days 1–3", "Open free Sumit account (0 ₪/mo) and confirm Osek Zair status on the Tax Authority portal."),
                ("Days 4–6", "Verify Dec 31 pension contribution and create a separate folder for any foreign gift paperwork."),
                ("Days 7–10", "Connect your assistant to email (view-only for tax documents) and reconcile the last 2 months."),
                ("Days 11–14", "Check remaining room under the 122,833 ₪ ceiling and add deadline reminders to your calendar."),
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
                "Tor4You / EasyBusy / Arbox: готовая запись + напоминания в WhatsApp (~100–250 ₪/мес)",
                "Morning / Sumit + Grow (Meshulam) / CardCom: предоплата и защита от пропусков визитов",
            ],
            "compliance": [
                "Закон о приватности (Поправка 13): медицинские анкеты и фото пациентов не загружать в открытые ИИ-чаты",
                "Закон о спаме (חוק הספאם): акции и скидки отправляются только с явного согласия клиента и с кнопкой отписки הסר",
                "Окно Шаббата (שבת וחגים): напоминания на воскресенье отправлять в четверг/пятницу до захода солнца",
                "Использовать только официальный бизнес-WhatsApp, чтобы рабочий номер студии не заблокировали",
            ],
            "diff": [
                "Не строим своего бота записи с нуля — берём готовый проверенный израильский сервис записи",
                "Умный помощник отвечает только на частые вопросы (цены, адрес, парковка) и даёт ссылку на запись",
                "Делаем систему такой простой, чтобы новый администратор осваивал её за 10 минут",
            ],
            "comparison_rows": [
                ["Запись вручную в WhatsApp", "0 ₪/мес", "1–2 часа/день", "Потеря 15–30% выручки из-за пропусков визитов"],
                ["Свой ИИ-бот на заказ", "500–1,500 ₪/мес + сборка", "Сложно чинить", "Ломается при уходе администратора"],
                ["Наш план (готовый сервис + частые вопросы)", "100–250 ₪/мес", "10 мин на обучение", "Надёжно, соблюдает законы приватности и Шаббат"],
            ],
            "pilot_steps": [
                ("Дни 1–3", "Настроить расписание и прайс в готовом сервисе записи (Tor4You / Arbox / EasyBusy)."),
                ("Дни 4–7", "Включить авто-напоминания за 24 часа (с учётом Шаббата) и привязку карты через Grow/CardCom."),
                ("Дни 8–11", "Добавить быстрые ответы на частые вопросы со ссылкой на запись (без меданкет в ИИ)."),
                ("Дни 12–14", "Проверить, уменьшились ли пропуски и осваивает ли новый админ систему за 10 минут."),
            ],
        },
        "he": {
            "title": "קליניקות, אסתטיקה, מכוני יופי וסטודיו",
            "sources": [
                "tor4you.co.il / arboxapp.com / easybusy.co.il — מערכות זימון תורים מובילות בישראל",
                "gov.il — חוק הגנת הפרטיות (תיקון 13) וחוק הספאם (סעיף 30א)",
            ],
            "alternatives": [
                "Tor4You / EasyBusy / Arbox: זימון תורים אונליין + תזכורות בווטסאפ (כ-100–250 ₪ לחודש)",
                "Morning / Sumit + Grow (משולם) / CardCom: מקדמה ואשראי לביטחון נגד ביטולים",
            ],
            "compliance": [
                "חוק הגנת הפרטיות (תיקון 13): אין להעלות שאלוני בריאות או תמונות מטופלים לצ׳אטים ציבוריים",
                "חוק הספאם (סעיף 30א): הודעות מבצעים נשלחות רק בהסכמה מפורשת מראש וכפתור הסר",
                "חלון שבת וחגים: תזכורות לתורים ביום ראשון נשלחות בחמישי או בשישי לפני כניסת שבת",
                "עבודה רק דרך ווטסאפ עסקי רשמי כדי להגן על המספר של העסק מחסימה",
            ],
            "diff": [
                "לא בונים מערכת תורים מאפס — משתמשים בשירות תורים ישראלי מוכן ומוכח",
                "העוזר החכם עונה רק על שאלות נפוצות (מחירון, חניה, הכנה) ומפנה לקישור קביעת תור",
                "דואגים שהמערכת תהיה פשוטה כך שפקידת קבלה חדשה תלמד אותה ב-10 דקות",
            ],
            "comparison_rows": [
                ["תיאום ידני בווטסאפ", "0 ₪ לחודש", "1–2 שעות ביום", "אובדן 15–30% מההכנסות בגלל אי-הגעות"],
                ["פיתוח בוט מותאם מאפס", "500–1,500 ₪ לחודש + הקמה", "תחזוקה מורכבת", "תלות במתכנת וסיכון פרטיות"],
                ["התוכנית שלנו (מערכת מוכנה + מענה מהיר)", "100–250 ₪ לחודש", "10 דקות הכשרה", "יציב, חוקי ושומר על שבת ופרטיות"],
            ],
            "pilot_steps": [
                ("ימים 1–3", "הגדרת יומן ומחירון במערכת תורים מוכנה (Tor4You / Arbox / EasyBusy)."),
                ("ימים 4–7", "הפעלת תזכורות 24 שעות מראש (כולל חלון שבת) ושמירת אשראי דרך Grow/CardCom."),
                ("ימים 8–11", "חיבור מענה מהיר לשאלות נפוצות עם קישור לתור (ללא איסוף מידע רפואי)."),
                ("ימים 12–14", "בדיקת ירידה באי-הגעות ווידוא שעובדת חדשה לומדת את המערכת ב-10 דקות."),
            ],
        },
        "en": {
            "title": "Clinics, Aesthetics, Beauty & Fitness Studios (Israel)",
            "sources": [
                "tor4you.co.il / arboxapp.com / easybusy.co.il — Israeli booking services",
                "gov.il — Israel Privacy Law (Amendment 13) & Anti-Spam Law",
            ],
            "alternatives": [
                "Tor4You / EasyBusy / Arbox: online booking + WhatsApp reminders (~100–250 ₪/mo)",
                "Morning / Sumit + Grow (Meshulam) / CardCom: deposit & no-show protection",
            ],
            "compliance": [
                "Privacy Law (Amendment 13): never paste medical forms or patient photos into public AI chats",
                "Anti-Spam Law: promotional blasts require prior client consent and a simple unsubscribe option",
                "Shabbat & Holiday quiet hours: send Sunday reminders on Thursday or Friday before sundown",
                "Use official business WhatsApp only so your clinic phone number is never banned",
            ],
            "diff": [
                "Skip building a custom booking bot — use a proven Israeli booking service",
                "Keep the smart assistant strictly for common questions (prices, parking, directions) + booking link",
                "Make the workflow simple enough for any new receptionist to learn in 10 minutes",
            ],
            "comparison_rows": [
                ["Manual WhatsApp booking", "0 ₪/mo", "1–2 hrs/day", "15–30% revenue lost to no-shows"],
                ["Custom-built AI bot", "500–1,500 ₪/mo + build", "Hard to maintain", "Breaks when staff changes"],
                ["Our Plan (Ready Service + Quick Answers)", "100–250 ₪/mo", "10-min training", "Reliable, privacy-safe & Shabbat-aware"],
            ],
            "pilot_steps": [
                ("Days 1–3", "Set up services & schedule in Tor4You / Arbox / EasyBusy."),
                ("Days 4–7", "Turn on 24h reminders with Shabbat quiet hours + card-on-file via Grow/CardCom."),
                ("Days 8–11", "Add quick answers for common questions with your booking link (zero health forms in AI)."),
                ("Days 12–14", "Measure no-show drop and check that staff learn it in 10 minutes."),
            ],
        },
    },
    "local-services": {
        "ru": {
            "title": "Локальные услуги, мастера и WhatsApp-заявки",
            "sources": [
                "fireberry.com / monday.com — популярные системы учёта клиентов в Израиле",
                "greeninvoice.co.il / icount.co.il — сметы (הצעות מחיר) и счета",
                "gov.il — Закон о спаме (ст. 30А) и правила бизнес-WhatsApp",
            ],
            "alternatives": [
                "Бизнес-WhatsApp + короткая анкета + таблица: 0 ₪/мес (если меньше 15 заявок в неделю)",
                "Готовая связка официального бизнес-WhatsApp + Monday / Fireberry (~80–250 ₪/мес)",
                "Morning / iCount для быстрых черновиков смет (הצעות מחיר)",
            ],
            "compliance": [
                "Закон о спаме (חוק הספאם): отвечать на входящую заявку можно, холодные рассылки без согласия запрещены",
                "Защита цены: помощник называет только примерную вилку из прайса; финальную смету всегда подтверждаете вы",
                "Защита номера: только официальный бизнес-WhatsApp, без «серых» программ",
                "Вежливый ночной и шаббатний автоответ с указанием времени работы",
            ],
            "diff": [
                "Заменяем ручной разбор переписок на 3 коротких уточняющих вопроса и карточку клиента",
                "Добавляем обязательное подтверждение сметы (הצעת מחיר) владельцем перед отправкой",
                "Сложные голосовые и фото сразу передаются лично вам, без догадок со стороны ИИ",
            ],
            "comparison_rows": [
                ["Разбор WhatsApp вечером вручную", "0 ₪/мес", "1–3 часа/вечер", "Клиенты остывают за 3–4 часа и уходят"],
                ["Полностью самостоятельный ИИ-продавец", "400–1,000 ₪/мес", "Риск ошибок в цене", "Может назвать неверную цену ремонта"],
                ["Наш план (Быстрый отбор + черновик сметы)", "0–200 ₪/мес", "15 мин/день", "Ответ за 1 минуту + полный контроль цены"],
            ],
            "pilot_steps": [
                ("Дни 1–3", "Составить 3 коротких вопроса клиенту (город, задача, фото/срочность) и вилку цен."),
                ("Дни 4–7", "Настроить сохранение всех заявок в Monday / Fireberry или понятную таблицу."),
                ("Дни 8–11", "Подключить подготовку черновика сметы в Morning / Sumit на ваше подтверждение."),
                ("Дни 12–14", "Проверить скорость первого ответа и вежливую работу в ночные часы и Шаббат."),
            ],
        },
        "he": {
            "title": "נותני שירות מקומיים, בעלי מקצוע ולידים בווטסאפ",
            "sources": [
                "fireberry.com / monday.com — מערכות ניהול לקוחות מובילות בישראל",
                "greeninvoice.co.il / icount.co.il — הצעות מחיר וקבלות",
                "gov.il — חוק הספאם (סעיף 30א) וכללי ווטסאפ עסקי",
            ],
            "alternatives": [
                "ווטסאפ עסקי + טופס קצר + טבלה: 0 ₪ לחודש (עד 15 פניות בשבוע)",
                "חיבור אוטומטי בין ווטסאפ עסקי רשמי ל-Monday / Fireberry (כ-80–250 ₪ לחודש)",
                "Morning / iCount להכנת טיוטות הצעת מחיר מהירות",
            ],
            "compliance": [
                "חוק הספאם (סעיף 30א): מענה לפנייה נכנסת מותר; שליחת דיוור קר ללא הסכמה מראש אסורה",
                "הגנת מחיר: העוזר מציג רק טווח משוער; הצעת מחיר סופית מאושרת תמיד על ידך",
                "הגנה על המספר העסקי: רק ווטסאפ עסקי רשמי, ללא תוכנות אפורות",
                "מענה אוטומטי מכבד בשעות הלילה ובשבתות וחגים",
            ],
            "diff": [
                "מחליפים התכתבות ארוכה ב-3 שאלות מיקוד קצרות וכרטיס לקוח מסודר",
                "מוסיפים אישור שלך לפני שליחת כל הצעת מחיר ללקוח",
                "הודעות קוליות או תמונות מורכבות עוברות מיד אליך ללא ניחושים",
            ],
            "comparison_rows": [
                ["מענה ידני בווטסאפ בערב", "0 ₪ לחודש", "1–3 שעות בערב", "פניות מתקררות ועוברות למתחרים"],
                ["מוכר אוטומטי מלא ללא בקרה", "400–1,000 ₪ לחודש", "סיכון טעויות מחיר", "טעויות בתמחור ואובדן אמון"],
                ["התוכנית שלנו (סינון מהיר + טיוטת הצעה)", "0–200 ₪ לחודש", "15 דקות ביום", "מענה תוך דקה ושליטה מלאה במחיר"],
            ],
            "pilot_steps": [
                ("ימים 1–3", "ניסוח 3 שאלות קצרות ללקוח (עיר, תקלה/צורך, תמונה/דחיפות) וטווחי מחיר."),
                ("ימים 4–7", "חיבור שמירת פניות אוטומטית ל-Monday / Fireberry או לטבלה מסודרת."),
                ("ימים 8–11", "הכנת טיוטת הצעת מחיר ב-Morning / Sumit לאישור שלך בלחיצה."),
                ("ימים 12–14", "בדיקת זמן התגובה הראשון ווידוא מצב שקט בלילה ובשבת."),
            ],
        },
        "en": {
            "title": "Local Services, Trades & WhatsApp Lead Intake (Israel)",
            "sources": [
                "fireberry.com / monday.com — Popular Israeli client management tools",
                "greeninvoice.co.il / icount.co.il — Quotes & receipts",
                "gov.il — Israel Anti-Spam Law & official business WhatsApp rules",
            ],
            "alternatives": [
                "WhatsApp Business quick replies + short form + sheet: 0 ₪/mo (< 15 leads/week)",
                "Connected official business WhatsApp + Monday / Fireberry (~80–250 ₪/mo)",
                "Morning / iCount for fast draft quotes",
            ],
            "compliance": [
                "Anti-Spam Law: replying to inbound inquiries is legal; cold blasts without consent are illegal",
                "Price protection: assistant shares approved ranges only; you approve every final quote",
                "Phone number safety: official business WhatsApp only",
                "Polite after-hours and Shabbat auto-reply",
            ],
            "diff": [
                "Replace long back-and-forth chats with 3 short intake questions and a clean client card",
                "Require your approval before any final quote goes to a client",
                "Send unclear voice notes or complex site photos straight to you",
            ],
            "comparison_rows": [
                ["Manual evening WhatsApp replies", "0 ₪/mo", "1–3 hrs/evening", "Leads go cold within hours"],
                ["Fully autonomous AI closer", "400–1,000 ₪/mo", "Pricing mistake risk", "Wrong quotes hurt reputation"],
                ["Our Plan (Fast Intake + Draft Quotes)", "0–200 ₪/mo", "15 min/day", "1-minute response + full price control"],
            ],
            "pilot_steps": [
                ("Days 1–3", "Write 3 short intake questions (city, job, photo/urgency) and approved price ranges."),
                ("Days 4–7", "Save all inbound requests automatically into Monday / Fireberry or a clean sheet."),
                ("Days 8–11", "Prepare draft quotes in Morning / Sumit for your one-click sign-off."),
                ("Days 12–14", "Check response speed and after-hours / Shabbat behavior."),
            ],
        },
    },
    "small-ecommerce": {
        "ru": {
            "title": "Малый интернет-магазин и локальная розница",
            "sources": [
                "shopify.com / wix.com + grow.business / cardcom.co.il",
                "chita-il.com / hfd.co.il — израильские службы доставки и отслеживание посылок",
                "kolzchut.org.il — Закон о защите прав потребителей Израиля (חוק הגנת הצרכן)",
            ],
            "alternatives": [
                "Встроенная связка Магазин → Grow/CardCom → Morning/Sumit для автовыставления квитанций",
                "Авто-уведомления доставки Chita / HFD (убирают ~50% вопросов «где посылка» без ИИ)",
            ],
            "compliance": [
                "Закон о защите прав потребителей (חוק הגנת הצרכן): помощник не вправе отказывать в законном возврате (14 дней / до 4 мес для льготных групп)",
                "Запрет авто-возвратов: возврат денег (זיכוי) и отмену заказа подтверждаете только вы",
                "Закон о спаме: напоминания о брошенной корзине и акции — только при галочке согласия при заказе",
                "Еженедельная сверка ручных переводов Bit, чтобы не пропустить квитанции",
            ],
            "diff": [
                "Сначала включаем автоматические счета и уведомления доставки (без сложного ИИ)",
                "Помощник в чате может только смотреть статус заказа и отвечать на частые вопросы (без права делать возвраты)",
                "Добавляем еженедельную проверку ручных оплат Bit",
            ],
            "comparison_rows": [
                ["Ручные накладные и ответы в чате", "0 ₪/мес", "2+ часа/день", "Ошибки в доставке и забытые квитанции Bit"],
                ["Полный AI-менеджер с правом возвратов", "400–900 ₪/мес", "Высокий фин. риск", "Риск ошибочных возвратов и жалоб"],
                ["Наш план (Автосчета + трекинг + ответы на вопросы)", "50–180 ₪/мес", "20 мин/неделю", "Меньше рутины и ноль случайных возвратов"],
            ],
            "pilot_steps": [
                ("Дни 1–3", "Включить автовыставление квитанций между магазином, Grow/CardCom и Morning/Sumit."),
                ("Дни 4–7", "Включить автоматические SMS/email о статусе посылки от Chita / HFD."),
                ("Дни 8–11", "Настроить ответы на частые вопросы о размерах, доставке и законном возврате."),
                ("Дни 12–14", "Проверить сверку ручных оплат Bit и снижение числа обращений в поддержку."),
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
                "חיבור מובנה חנות ← Grow/CardCom ← Morning/Sumit להפקת חשבונית קבלה אוטומטית",
                "עדכוני משלוח אוטומטיים של צ׳יטה / HFD (מורידים כ-50% מפניות ״איפה החבילה״)",
            ],
            "compliance": [
                "חוק הגנת הצרכן: אסור להמציא סירוב לביטול עסקה חוקי (14 יום / עד 4 חודשים לאוכלוסיות מוגנות)",
                "ללא זיכוי אוטומטי: החזר כספי וביטול הזמנה מאושרים אך ורק על ידך",
                "חוק הספאם: תזכורות עגלה נטושה ומבצעים רק עם תיבת הסכמה מראש בקופה",
                "התאמה שבועית להעברות Bit ידניות כדי לא לפספס הפקת קבלה",
            ],
            "diff": [
                "קודם מפעילים קבלות אוטומטיות ועדכוני משלוח בלי להסתבך",
                "העוזר בצ׳אט בודק רק סטטוס הזמנה ועונה על שאלות נפוצות (בלי גישה להחזרים כספיים)",
                "מוסיפים בדיקה שבועית של תשלומי Bit ידניים",
            ],
            "comparison_rows": [
                ["טיפול ידני במשלוחים ובפניות", "0 ₪ לחודש", "מעל שעתיים ביום", "טעויות מעקב וקבלות Bit שנשכחות"],
                ["סוכן אוטונומי עם גישת זיכוי", "400–900 ₪ לחודש", "סיכון פיננסי גבוה", "סכנת החזרים שגויים והפרת חוק"],
                ["התוכנית שלנו (קבלות ומעקב + מענה מהיר)", "50–180 ₪ לחודש", "20 דקות בשבוע", "פחות עבודה ידנית וללא זיכוי אוטומטי"],
            ],
            "pilot_steps": [
                ("ימים 1–3", "חיבור הפקת קבלות אוטומטית בין החנות, Grow/CardCom ו-Morning/Sumit."),
                ("ימים 4–7", "הפעלת עדכוני משלוח אוטומטיים מצ׳יטה / HFD."),
                ("ימים 8–11", "הגדרת מענה לשאלות נפוצות (מידות, משלוח ומדיניות החזרה חוקית)."),
                ("ימים 12–14", "בדיקת התאמת Bit שבועית ומדידת ירידה בפניות שירות."),
            ],
        },
        "en": {
            "title": "Small E-Commerce & Local Retail (Israel)",
            "sources": [
                "shopify.com / wix.com + grow.business / cardcom.co.il",
                "chita-il.com / hfd.co.il — Israeli courier & parcel tracking",
                "kolzchut.org.il — Israel Consumer Protection Law (remote cancellation)",
            ],
            "alternatives": [
                "Built-in Store → Grow/CardCom → Morning/Sumit auto-receipts",
                "Automatic Chita / HFD delivery status alerts (cuts ~50% of 'where is my order' messages)",
            ],
            "compliance": [
                "Consumer Protection Law: never deny lawful returns (14 days / up to 4 months for protected groups)",
                "No automatic refunds: every refund and cancellation requires your personal approval",
                "Anti-Spam Law: abandoned cart reminders and promos require checkout consent",
                "Weekly check for manual Bit transfers so receipts are never missed",
            ],
            "diff": [
                "Turn on automatic receipts and courier updates first (simple and reliable)",
                "Limit the chat helper to order status lookups and common questions (no refund access)",
                "Add a weekly check for manual Bit transfers",
            ],
            "comparison_rows": [
                ["Manual labels & support chats", "0 ₪/mo", "2+ hrs/day", "Tracking errors & missed Bit receipts"],
                ["Autonomous AI agent with refund rights", "400–900 ₪/mo", "High financial risk", "Accidental refunds & legal risk"],
                ["Our Plan (Auto-receipts + tracking + Q&A)", "50–180 ₪/mo", "20 min/week", "Less busywork & zero accidental refunds"],
            ],
            "pilot_steps": [
                ("Days 1–3", "Connect Store → Grow/CardCom → Morning/Sumit auto-receipts."),
                ("Days 4–7", "Turn on automatic Chita / HFD delivery status notifications."),
                ("Days 8–11", "Add quick answers for sizes, shipping, and lawful return rules."),
                ("Days 12–14", "Check weekly Bit reconciliation and support message reduction."),
            ],
        },
    },
}

TIER_REASONS: dict[str, dict[str, str]] = {
    "tier_-1": {
        "ru": "Задача случается слишком редко — честно рекомендуем не тратить время и деньги на автоматизацию: достаточно простого шаблона.",
        "he": "הפעולה נדירה מדי — המלצה כנה לא לבזבז זמן וכסף על אוטומציה: תבנית פשוטה מספיקה לחלוטין.",
        "en": "This happens too rarely — our honest advice is to skip automation and stick to a simple template.",
    },
    "osek_under_30": {
        "ru": "Самый простой и выгодный путь: бесплатный Sumit для квитанций + режим עוסק זעיר (автоматические 30% расходов без сбора чеков) + помощник для сверки почты и банка через ваш Chrome.",
        "he": "הדרך הכי פשוטה ומשתלמת: Sumit חינמי לקבלות + מסלול עוסק זעיר (30% הוצאות אוטומטית בלי לאסוף קבלות) + עוזר חכם להתאמות מול המייל והבנק דרך ה-Chrome שלך.",
        "en": "The simplest, most cost-effective path: free Sumit for receipts + Osek Zair (30% automatic expenses without collecting receipts) + a helper to reconcile email and bank files via your Chrome.",
    },
    "clinics_tier_0": {
        "ru": "Готовый израильский сервис записи (Tor4You / Arbox / EasyBusy) закрывает 80% боли дешевле и надёжнее, чем сборка чего-то с нуля.",
        "he": "מערכת תורים ישראלית מוכנה (Tor4You / Arbox / EasyBusy) פותרת 80% מהכאב בזול ובאמינות גבוהה יותר מבנייה מאפס.",
        "en": "A ready-made Israeli booking service (Tor4You / Arbox / EasyBusy) solves 80% of the pain cheaper and more reliably than building anything custom.",
    },
    "ecommerce_tier_1": {
        "ru": "Простая связка готовых сервисов (Магазин → Оплата → Квитанции + уведомления доставки) снимает основную рутину без сложного ИИ.",
        "he": "חיבור פשוט בין השירותים הקיימים (חנות ← תשלום ← קבלות + עדכוני משלוח) חוסך את רוב העבודה בלי להסתבך.",
        "en": "A simple connection between your store, payments, receipts, and courier updates removes most busywork without complex AI.",
    },
    "default_tier_2": {
        "ru": "Готовые инструменты + управляемый умный помощник на вашем компьютере: берёт на себя рутину, а важные шаги (вход по SMS, деньги, отправка) всегда подтверждаете вы.",
        "he": "כלים מוכנים + עוזר חכם במחשב שלך: מטפל בשגרה, וכל צעד חשוב (כניסה ב-SMS, כסף, שליחה) תמיד באישור שלך.",
        "en": "Ready tools + a guided assistant on your computer: handles the busywork while you stay in charge of every SMS login, payment, and final send.",
    },
}


def get_tier_label(tier: str, lang: str = "ru") -> str:
    l = lang if lang in ("ru", "he", "en") else "ru"
    return TIER_HUMAN_LABELS.get(tier, TIER_HUMAN_LABELS["tier_2"])[l]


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
    """Подбирает минимально достаточный уровень решения простым языком (HE / RU / EN)."""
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
