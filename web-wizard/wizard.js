const I18N = {
  ru: {
    dir: "ltr",
    appTitle: "Архитектор автоматизации для бизнеса в Израиле",
    appSubtitle: "От задачи в бизнесе → к проверенному плану и готовому чертежу без техжаргона",
    local_btn: "⚙️ Мои правила (local/)",
    local_heading: "Локальные границы безопасности (local/mcp-rules.json)",
    local_desc: "Сохраняются только на вашем компьютере (исключены из Git) и сразу применяются в MCP-инспекторе.",
    local_budget_label: "Жёсткий потолок бюджета на софт (₪ / мес, пусто = без лимита)",
    local_shabbat_label: "Обязательное «тихое окно» на Шаббат и праздники для рассылок",
    local_novps_label: "Запретить self-hosted серверы (VPS / Docker) в рекомендациях",
    local_save: "Сохранить локально (вне Git)",
    local_saved: "✅ Сохранено в local/mcp-rules.json",
    btn_close: "Закрыть",
    step1: "О бизнесе",
    step2: "Черновик v1",
    step3: "Аудит Израиля",
    step4: "Готовый пакет",
    s1_heading: "Шаг 1 · Расскажите коротко о задаче",
    s1_lead: "Выберите подходящую сферу и ответьте на несколько простых вопросов — без технических терминов.",
    domain_label: "1. Какая сфера ближе к вашей задаче?",
    business_type_label: "Форма бизнеса в Израиле",
    volume_label: "Сколько операций / заявок / чеков в месяц?",
    budget_label: "Комфортный бюджет на сервисы (₪ / мес)",
    impl_label: "Как планируете собирать решение?",
    pain_label: "Что именно сейчас отнимает время или создаёт хаос?",
    tools_label: "Какие сервисы уже используете (через запятую)",
    factors_label: "Особые факторы (супруг, пенсия, подарок из-за границы, WhatsApp и т.д.)",
    osek_30_label: "Реальные бизнес-расходы скорее меньше 30% от выручки (проверить режим עוסק זעיר)",
    sms_boundary_label: "Подтверждаю границу безопасности: вход по SMS/паролям (банки, Gov.il) и финальную подачу/оплату всегда выполняю лично я.",
    btn_draft: "Собрать черновик плана v1 →",
    s2_heading: "Шаг 2 · Черновик плана (v1) на утверждение",
    recommended_tier: "Рекомендованный уровень:",
    flags_heading: "Обнаруженные израильские красные флажки",
    s2_hint: "Если направление подходит — нажмите «Утверждаю». Сразу после этого система запустит отраслевой аудит по Израилю: сравнит готовые сервисы в ₪, проверит законы и уточнит план.",
    btn_back: "← Назад",
    btn_approve: "Утверждаю · Запустить аудит по Израилю →",
    s3_heading: "Шаг 3 · Отраслевая экспертиза по Израилю и правки (v1 → v2)",
    audit_market: "1. Рынок Израиля и альтернативы (в ₪)",
    audit_compliance: "2. Риски и законы Израиля",
    audit_diff: "3. Что меняем в плане (Diff v1 → v2)",
    final_cost_label: "Итоговый ориентир стоимости софта (₪ / мес)",
    outreach_label: "План включает рассылки / автосообщения клиентам (проверить חוק הספאם и Шаббат)",
    btn_finalize: "Проверить границы и собрать финальный пакет →",
    s4_heading: "Шаг 4 · Ваш готовый Двойной пакет",
    btn_copy: "Копировать",
    btn_copied: "Скопировано ✓",
    btn_download: "Скачать .md",
    btn_print: "Печать / PDF",
    utility_heading: "Готовые файлы для запуска сегодня:",
    btn_dl_ics: "📅 Календарь дедлайнов (.ics)",
    btn_dl_csv: "📊 Трекер для Excel (.csv)",
    btn_dl_gift: "✉️ Шаблон письма дарителя (HE/EN)",
    tab_passport: "📄 Бизнес-паспорт решения (для владельца)",
    tab_buildpack: "🧰 Технический Build Pack (для десктопного агента)",
    btn_restart: "Начать новый расчёт",
    pass_msg: "✅ Проверка границ (MCP Inspector) пройдена: PASS",
    no_flags: "Стандартные проверки Израиля",
    p_level: "Уровень",
    p_cost: "Бюджет",
    p_verified: "Проверено",
    p_compare: "Сравнение вариантов в ₪",
    p_col1: "Вариант",
    p_col2: "Стоимость",
    p_col3: "Время владельца",
    p_col4: "Главный вывод",
    p_diff: "Что улучшил отраслевой аудит по Израилю",
    p_shields: "Щиты безопасности и комплаенс Израиля",
    p_pilot: "План запуска пилота на 14 дней",
    p_disclaimer: "Граница ответственности: ИИ-ассистент — это инструмент порядка, сверки и подготовки черновиков, а не лицензированный רואה חשבון / יועץ מס или юрист. Вход по SMS и финальная отправка отчётов/денег всегда остаются за человеком.",
  },
  he: {
    dir: "rtl",
    appTitle: "אדריכל אוטומציה לעסקים קטנים ובינוניים בישראל",
    appSubtitle: "מבעיה עסקית → לתוכנית בדוקה בישראל ומפרט מוכן לביצוע בלי ז׳רגון טכני",
    local_btn: "⚙️ הכללים שלי (local/)",
    local_heading: "גבולות בטיחות מקומיים (local/mcp-rules.json)",
    local_desc: "נשמרים רק במחשב שלך (ללא Git) ומופעלים מיד בתוך ה-MCP Inspector.",
    local_budget_label: "תקרת תקציב קשיחה לתוכנה (₪ / חודש, ריק = ללא מגבלה)",
    local_shabbat_label: "חובת ״חלון שקט״ בשבתות וחגים לכל דיוור ללקוחות",
    local_novps_label: "איסור המלצה על שרתים עצמאיים (VPS / Docker)",
    local_save: "שמירה מקומית (ללא Git)",
    local_saved: "✅ נשמר ב-local/mcp-rules.json",
    btn_close: "סגירה",
    step1: "על העסק",
    step2: "טיוטה v1",
    step3: "בדיקת שוק בישראל",
    step4: "החבילה המוכנה",
    s1_heading: "שלב 1 · ספרו בקצרה על המשימה",
    s1_lead: "בחרו את התחום הקרוב ביותר לעסק וענו על כמה שאלות פשוטות.",
    domain_label: "1. איזה תחום הכי מתאים למשימה?",
    business_type_label: "סוג העסק בישראל",
    volume_label: "כמה פעולות / לידים / קבלות בחודש?",
    budget_label: "תקציב נוח לשירותים (₪ / חודש)",
    impl_label: "איך תרצו להקים את הפתרון?",
    pain_label: "מה הכי גוזל זמן או יוצר עומס כרגע?",
    tools_label: "באילו כלים אתם משתמשים היום (מופרד בפסיקים)",
    factors_label: "דגשים מיוחדים (בן/בת זוג, פנסיה, מתנה מחו\"ל, ווטסאפ וכו׳)",
    osek_30_label: "ההוצאות העסקיות נמוכות מ-30% מהמחזור (בדיקת מסלול עוסק זעיר)",
    sms_boundary_label: "אני מאשר/ת את גבול הבטיחות: כניסה ב-SMS/סיסמאות (בנקים, Gov.il) ולחיצה סופית על הגשה/תשלום תמיד יבוצעו על ידי.",
    btn_draft: "בניית טיוטת תוכנית v1 ←",
    s2_heading: "שלב 2 · טיוטת תוכנית (v1) לאישור",
    recommended_tier: "רמת הפתרון המומלצת:",
    flags_heading: "דגלים אדומים ונקודות ציות בישראל",
    s2_hint: "אם הכיוון מתאים — לחצו על ״מאשר/ת״ ונריץ בדיקת מומחה בישראל: השוואת שירותים ב-₪, חוקים ועדכון התוכנית.",
    btn_back: "חזרה →",
    btn_approve: "מאשר/ת · להריץ בדיקת שוק בישראל ←",
    s3_heading: "שלב 3 · חוות דעת מומחה בישראל ושינויים (v1 → v2)",
    audit_market: "1. השוק בישראל ואלטרנטיבות (ב-₪)",
    audit_compliance: "2. סיכונים וחוקים בישראל",
    audit_diff: "3. מה משנים בתוכנית (Diff)",
    final_cost_label: "עלות משוערת סופית לתוכנה (₪ / חודש)",
    outreach_label: "התוכנית כוללת שליחת הודעות/דיוור ללקוחות (בדיקת חוק הספאם ושבת)",
    btn_finalize: "בדיקת גבולות והפקת החבילה הסופית ←",
    s4_heading: "שלב 4 · החבילה הכפולה המוכנה שלכם",
    btn_copy: "העתקה",
    btn_copied: "הועתק ✓",
    btn_download: "הורדת .md",
    btn_print: "הדפסה / PDF",
    utility_heading: "קבצים מוכנים להתחלה כבר היום:",
    btn_dl_ics: "📅 תזכורות ליומן (.ics)",
    btn_dl_csv: "📊 גיליון מעקב ל-Excel (.csv)",
    btn_dl_gift: "✉️ תבנית תצהיר מתנה מחו\"ל (HE/EN)",
    tab_passport: "📄 דרכון עסקי (לבעל העסק)",
    tab_buildpack: "🧰 מפרט Build Pack (לסוכן שולחני)",
    btn_restart: "התחלת בדיקה חדשה",
    pass_msg: "✅ בדיקת גבולות בטיחות (MCP Inspector) עברה בהצלחה: PASS",
    no_flags: "בדיקות סטנדרטיות בישראל",
    p_level: "רמה",
    p_cost: "תקציב משוער",
    p_verified: "עודכן",
    p_compare: "השוואת חלופות ב-₪",
    p_col1: "חלופה",
    p_col2: "עלות",
    p_col3: "זמן בעל העסק",
    p_col4: "שורה תחתונה",
    p_diff: "מה שופר בעקבות בדיקת המומחה בישראל",
    p_shields: "מגני בטיחות וציות בישראל",
    p_pilot: "תוכנית פיילוט ל-14 יום",
    p_disclaimer: "גבול אחריות: סוכן ה-AI הוא כלי לארגון, סדר והכנת טיוטות ואינו מחליף רואה חשבון / יועץ מס או עורך דין מוסמך. כניסה ב-SMS והגשה סופית מתבצעות תמיד על ידך.",
  },
  en: {
    dir: "ltr",
    appTitle: "Israel SMB Automation Architect",
    appSubtitle: "From business problem → to an Israel-verified plan and portable build pack with zero tech jargon",
    local_btn: "⚙️ My Rules (local/)",
    local_heading: "Local Safety Boundaries (local/mcp-rules.json)",
    local_desc: "Saved strictly on your machine (gitignored) and enforced immediately by the MCP Inspector.",
    local_budget_label: "Hard monthly software budget cap (₪ / mo, blank = no cap)",
    local_shabbat_label: "Require Shabbat & holiday quiet window for customer outreach",
    local_novps_label: "Forbid self-hosted servers (VPS / Docker) in recommendations",
    local_save: "Save Locally (Gitignored)",
    local_saved: "✅ Saved to local/mcp-rules.json",
    btn_close: "Close",
    step1: "About Business",
    step2: "Draft v1",
    step3: "Israel Audit",
    step4: "Final Pack",
    s1_heading: "Step 1 · Tell us briefly about your task",
    s1_lead: "Pick the closest vertical and answer a few plain-language questions.",
    domain_label: "1. Which business area fits best?",
    business_type_label: "Israeli Business Entity",
    volume_label: "Monthly operations / leads / receipts",
    budget_label: "Comfortable software budget (₪ / month)",
    impl_label: "How do you plan to build it?",
    pain_label: "What currently wastes time or creates chaos?",
    tools_label: "Tools currently in use (comma-separated)",
    factors_label: "Special factors (spouse, pension, foreign gift, WhatsApp, etc.)",
    osek_30_label: "Actual business expenses are under 30% of revenue (check Osek Zair track)",
    sms_boundary_label: "I confirm the safety boundary: SMS/password logins (banks, Gov.il) and final submissions/payments are always done by me.",
    btn_draft: "Build Draft Plan v1 →",
    s2_heading: "Step 2 · Draft Plan (v1) for Approval",
    recommended_tier: "Recommended Level:",
    flags_heading: "Detected Israel Red Flags",
    s2_hint: "If this direction looks right, approve it to launch the Israel domain audit (local pricing in ₪, compliance, and plan refinements).",
    btn_back: "← Back",
    btn_approve: "Approve · Run Israel Audit →",
    s3_heading: "Step 3 · Israel Expert Audit & Refinements (v1 → v2)",
    audit_market: "1. Israel Market & Alternatives (₪)",
    audit_compliance: "2. Israel Compliance & Risks",
    audit_diff: "3. Plan Refinements (Diff v1 → v2)",
    final_cost_label: "Estimated final monthly software cost (₪ / month)",
    outreach_label: "Plan sends automated outreach to customers (check Anti-Spam Law & Shabbat)",
    btn_finalize: "Run Guardrails & Generate Final Pack →",
    s4_heading: "Step 4 · Your Dual Output Package",
    btn_copy: "Copy",
    btn_copied: "Copied ✓",
    btn_download: "Download .md",
    btn_print: "Print / PDF",
    utility_heading: "Ready-to-use starter files:",
    btn_dl_ics: "📅 Deadline Calendar (.ics)",
    btn_dl_csv: "📊 Excel Tracker (.csv)",
    btn_dl_gift: "✉️ Foreign Gift Letter (HE/EN)",
    tab_passport: "📄 Business Passport (for Owner)",
    tab_buildpack: "🧰 Technical Build Pack (for Desktop Agent)",
    btn_restart: "Start New Assessment",
    pass_msg: "✅ Guardrail Audit (MCP Inspector): PASS",
    no_flags: "Standard Israel checks",
    p_level: "Tier",
    p_cost: "Est. Budget",
    p_verified: "Verified",
    p_compare: "Option Comparison (₪)",
    p_col1: "Option",
    p_col2: "Cost",
    p_col3: "Owner Time",
    p_col4: "Bottom Line",
    p_diff: "What the Israel Domain Audit Improved",
    p_shields: "Israel Compliance & Safety Shields",
    p_pilot: "14-Day Pilot Plan",
    p_disclaimer: "Liability Boundary: This AI assistant organizes data and prepares drafts — it is not a licensed CPA, tax advisor, or lawyer. All SMS logins and final submissions remain strictly human-executed.",
  },
};

const FLAG_LABELS = {
  ru: {
    osek_patur_tax_rules: "Лимит עוסק פטור и режим 30% (עוסק זעיר)",
    foreign_gift_isolation: "Изоляция подарка из-за границы (AML / הצהרת הון)",
    spouse_joint_1301: "Совместный отчёт 1301 с супругом(ой)",
    pension_dec31_deadline: "Пенсия: дедлайн взносов до 31 декабря",
    israel_anti_spam_whatsapp: "חוק הספאם и официальный WhatsApp API",
    needs_certified_receipts: "Нужен сертифицированный сервис квитанций",
  },
  he: {
    osek_patur_tax_rules: "תקרת עוסק פטור ומסלול עוסק זעיר (30%)",
    foreign_gift_isolation: "הפרדת מתנה מחו\"ל מהמחזור ותיעוד לבנק",
    spouse_joint_1301: "דוח שנתי 1301 משותף לבני זוג",
    pension_dec31_deadline: "פנסיה לעצמאים: הפקדה עד 31 בדצמבר",
    israel_anti_spam_whatsapp: "חוק הספאם ו-WhatsApp Business API רשמי",
    needs_certified_receipts: "נדרשת מערכת קבלות מאושרת",
  },
  en: {
    osek_patur_tax_rules: "Osek Patur ceiling & Osek Zair (30%) track",
    foreign_gift_isolation: "Foreign gift isolation (AML / capital declaration)",
    spouse_joint_1301: "Joint Form 1301 with spouse",
    pension_dec31_deadline: "Self-employed pension: Dec 31 deadline",
    israel_anti_spam_whatsapp: "Israel Anti-Spam Law & Official WhatsApp API",
    needs_certified_receipts: "Certified Israeli receipt software required",
  },
};

const appState = {
  lang: "ru",
  domains: [],
  selectedDomain: "osek-patur",
  sessionId: null,
  activeStep: 1,
  activeTab: "passport",
  detectedFlags: [],
  passportData: null,
  artifacts: null,
  docs: { passport: "", buildpack: "" },
};

const $ = (id) => document.getElementById(id);

function showAlert(msg) {
  const box = $("alert-box");
  if (!msg) {
    box.hidden = true;
    box.textContent = "";
    return;
  }
  box.textContent = msg;
  box.hidden = false;
}

function setStep(step) {
  appState.activeStep = step;
  showAlert("");
  for (let i = 1; i <= 4; i++) {
    $(`panel-${i}`).hidden = i !== step;
  }
  document.querySelectorAll(".step-pill").forEach((pill) => {
    const num = Number(pill.dataset.step);
    pill.classList.toggle("is-active", num === step);
    pill.classList.toggle("is-done", num < step);
  });
}

function appendBidiSafe(parent, text) {
  const str = String(text);
  if (appState.lang === "he") {
    // Изолируем числовые диапазоны (1–3, 1,400–2,500) и ASCII-пути (03-foreign-gift-shield/) в LTR внутри RTL
    const heParts = str.split(/([0-9][0-9.,]*[–\-][0-9][0-9.,]*|[A-Za-z0-9_.-]+\/[A-Za-z0-9_.\-/]*)/g);
    heParts.forEach((part) => {
      if (!part) return;
      if (/^[0-9][0-9.,]*[–\-][0-9]|^[A-Za-z0-9_.-]+\//.test(part)) {
        const bdi = document.createElement("bdi");
        bdi.dir = "ltr";
        bdi.textContent = part;
        parent.appendChild(bdi);
      } else {
        parent.appendChild(document.createTextNode(part));
      }
    });
    return;
  }
  const parts = str.split(/([\u0590-\u05FF]+(?:[\s"'״׳\-/]+[\u0590-\u05FF]+)*)/g);
  parts.forEach((part) => {
    if (!part) return;
    if (/[\u0590-\u05FF]/.test(part)) {
      const bdi = document.createElement("bdi");
      bdi.dir = "rtl";
      bdi.textContent = part;
      parent.appendChild(bdi);
    } else {
      parent.appendChild(document.createTextNode(part));
    }
  });
}

function renderFlags() {
  const flagsBox = $("flags-list");
  if (!flagsBox) return;
  flagsBox.innerHTML = "";
  const labels = FLAG_LABELS[appState.lang] || FLAG_LABELS.ru;
  const items = appState.detectedFlags.length
    ? appState.detectedFlags.map((f) => labels[f] || f)
    : [I18N[appState.lang].no_flags];
  items.forEach((label) => {
    const span = document.createElement("span");
    span.className = "chip";
    appendBidiSafe(span, label);
    flagsBox.appendChild(span);
  });
}

function renderDomainCards() {
  const grid = $("domain-grid");
  grid.innerHTML = "";
  const titleKey = `title_${appState.lang}`;
  appState.domains.forEach((d) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "domain-card" + (d.key === appState.selectedDomain ? " is-selected" : "");
    btn.setAttribute("role", "radio");
    btn.setAttribute("aria-checked", String(d.key === appState.selectedDomain));
    appendBidiSafe(btn, d[titleKey] || d.title_ru);
    btn.addEventListener("click", () => {
      appState.selectedDomain = d.key;
      $("osek-30-wrap").hidden = d.key !== "osek-patur";
      renderDomainCards();
    });
    grid.appendChild(btn);
  });
}

function renderList(elId, items) {
  const ul = $(elId);
  ul.innerHTML = "";
  items.forEach((item) => {
    const li = document.createElement("li");
    appendBidiSafe(li, item);
    ul.appendChild(li);
  });
}

function renderVisualPassport() {
  const root = $("passport-visual");
  const p = appState.passportData;
  const dict = I18N[appState.lang] || I18N.ru;
  root.innerHTML = "";
  if (!p) return;

  // 1. Hero
  const hero = document.createElement("div");
  hero.className = "passport-hero";
  const h3 = document.createElement("h3");
  appendBidiSafe(h3, p.title);
  hero.appendChild(h3);

  const metrics = document.createElement("div");
  metrics.className = "passport-metrics";
  [
    `${dict.p_level}: ${String(p.tier).toUpperCase()}`,
    `${dict.p_cost}: ${Math.round(p.estimated_monthly_cost_nis)} ₪/мес`.replace("₪/мес", appState.lang === "he" ? "₪/חודש" : appState.lang === "en" ? "₪/mo" : "₪/мес"),
    `${dict.p_verified}: ${p.last_verified}`,
  ].forEach((m) => {
    const span = document.createElement("span");
    span.className = "metric-pill";
    span.textContent = m;
    metrics.appendChild(span);
  });
  hero.appendChild(metrics);
  root.appendChild(hero);

  // 2. Extra Highlights + Audit Diff
  const diffSec = document.createElement("section");
  diffSec.className = "passport-section";
  const diffH4 = document.createElement("h4");
  diffH4.textContent = dict.p_diff;
  diffSec.appendChild(diffH4);
  const diffUl = document.createElement("ul");
  diffUl.className = "shield-list";
  (p.extra_highlights || []).forEach((h) => {
    const li = document.createElement("li");
    li.className = "shield-item is-highlight";
    appendBidiSafe(li, h);
    diffUl.appendChild(li);
  });
  (p.diff || []).forEach((d) => {
    const li = document.createElement("li");
    li.className = "shield-item";
    appendBidiSafe(li, d);
    diffUl.appendChild(li);
  });
  diffSec.appendChild(diffUl);
  root.appendChild(diffSec);

  // 3. Comparison Table
  const tblSec = document.createElement("section");
  tblSec.className = "passport-section";
  const tblH4 = document.createElement("h4");
  tblH4.textContent = dict.p_compare;
  tblSec.appendChild(tblH4);

  const wrap = document.createElement("div");
  wrap.className = "table-wrap";
  const table = document.createElement("table");
  table.className = "compare-table";
  const thead = document.createElement("thead");
  const hr = document.createElement("tr");
  [dict.p_col1, dict.p_col2, dict.p_col3, dict.p_col4].forEach((col) => {
    const th = document.createElement("th");
    th.textContent = col;
    hr.appendChild(th);
  });
  thead.appendChild(hr);
  table.appendChild(thead);

  const tbody = document.createElement("tbody");
  (p.comparison_rows || []).forEach((row) => {
    const tr = document.createElement("tr");
    row.forEach((cell) => {
      const td = document.createElement("td");
      appendBidiSafe(td, cell);
      tr.appendChild(td);
    });
    tbody.appendChild(tr);
  });
  table.appendChild(tbody);
  wrap.appendChild(table);
  tblSec.appendChild(wrap);
  root.appendChild(tblSec);

  // 4. Compliance Shields
  const compSec = document.createElement("section");
  compSec.className = "passport-section";
  const compH4 = document.createElement("h4");
  compH4.textContent = dict.p_shields;
  compSec.appendChild(compH4);
  const compUl = document.createElement("ul");
  compUl.className = "shield-list";
  (p.compliance || []).forEach((c) => {
    const li = document.createElement("li");
    li.className = "shield-item";
    appendBidiSafe(li, c);
    compUl.appendChild(li);
  });
  compSec.appendChild(compUl);
  root.appendChild(compSec);

  // 5. 14-Day Pilot
  const pilotSec = document.createElement("section");
  pilotSec.className = "passport-section";
  const pilotH4 = document.createElement("h4");
  pilotH4.textContent = dict.p_pilot;
  pilotSec.appendChild(pilotH4);
  const grid = document.createElement("div");
  grid.className = "pilot-grid";
  (p.pilot_steps || []).forEach((step) => {
    const card = document.createElement("div");
    card.className = "pilot-card";
    const badge = document.createElement("span");
    badge.className = "pilot-days";
    appendBidiSafe(badge, step.days);
    const text = document.createElement("p");
    appendBidiSafe(text, step.text);
    card.appendChild(badge);
    card.appendChild(text);
    grid.appendChild(card);
  });
  pilotSec.appendChild(grid);
  root.appendChild(pilotSec);

  // 6. Disclaimer
  const disc = document.createElement("div");
  disc.className = "passport-disclaimer";
  appendBidiSafe(disc, dict.p_disclaimer);
  root.appendChild(disc);
}

function renderActiveTabView() {
  const isPassport = appState.activeTab === "passport";
  $("passport-visual").hidden = !isPassport;
  $("doc-viewer").hidden = isPassport;
  if (isPassport) {
    renderVisualPassport();
  } else {
    $("doc-viewer").textContent = appState.docs.buildpack || "";
  }
}

function downloadFile(filename, content, mime = "text/plain;charset=utf-8") {
  const blob = new Blob([content], { type: mime });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = filename;
  a.click();
  URL.revokeObjectURL(a.href);
}

async function apiPost(url, payload) {
  const resp = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const data = await resp.json();
  return { ok: resp.ok, data };
}

function syncLocalBadge(localCustomizations) {
  const count = (localCustomizations?.active_files || []).length;
  const badge = $("local-badge");
  if (count > 0) {
    badge.textContent = String(count);
    badge.hidden = false;
  } else {
    badge.hidden = true;
  }
}

function hydrateLocalSettingsForm(settings) {
  if (!settings) return;
  $("local-max-budget").value =
    settings.max_monthly_budget_nis !== null && settings.max_monthly_budget_nis !== undefined
      ? String(settings.max_monthly_budget_nis)
      : "";
  $("local-shabbat").checked = Boolean(settings.require_shabbat_quiet_window_for_outreach);
  $("local-no-vps").checked = Boolean(settings.forbid_vps_docker);
}

async function runAuditStep(advanceToStep3 = true) {
  showAlert("");
  const res = await apiPost("/api/session/approve-and-audit", {
    session_id: appState.sessionId,
    domain_key: appState.selectedDomain,
    language: appState.lang,
    confirmation: "Утверждаю",
  });
  if (!res.ok || res.data.status !== "OK") {
    showAlert(res.data.reason || "Не удалось запустить отраслевой аудит");
    return;
  }
  const bm = res.data.benchmark;
  renderList("audit-alternatives", bm.alternatives || []);
  renderList("audit-compliance", bm.compliance || []);
  renderList("audit-diff", bm.diff || []);
  if (advanceToStep3) setStep(3);
}

async function runFinalize(advanceToStep4 = true) {
  showAlert("");
  const res = await apiPost("/api/session/finalize", {
    session_id: appState.sessionId,
    language: appState.lang,
    estimated_monthly_cost_nis: Number($("final-cost-nis").value || 0),
    expenses_under_30: $("expenses-under-30").checked,
    sends_customer_outreach: $("sends-outreach").checked,
    has_opt_in_and_unsubscribe: true,
    has_shabbat_quiet_window: true,
  });

  if (!res.ok || res.data.status !== "PASS") {
    const violations = res.data.guardrails?.violations || [res.data.message || "Нарушены границы безопасности"];
    showAlert(violations.join(" | "));
    return;
  }

  appState.docs.passport = res.data.business_passport_md;
  appState.docs.buildpack = res.data.build_pack_md;
  appState.passportData = res.data.passport_data;
  appState.artifacts = res.data.instant_artifacts;

  $("guardrail-summary").textContent = I18N[appState.lang].pass_msg;

  const warnings = res.data.guardrails?.warnings || [];
  const warnBox = $("warnings-box");
  if (warnings.length) {
    warnBox.textContent = warnings.join(" • ");
    warnBox.hidden = false;
  } else {
    warnBox.hidden = true;
  }

  if (appState.artifacts) {
    $("utility-bar").hidden = false;
    $("btn-dl-gift").hidden = !appState.artifacts.gift_letter;
  }

  if (advanceToStep4) {
    appState.activeTab = "passport";
    document.querySelectorAll(".tab-btn").forEach((b) => {
      const active = b.dataset.tab === "passport";
      b.classList.toggle("is-active", active);
      b.setAttribute("aria-selected", String(active));
    });
    setStep(4);
  }
  renderActiveTabView();
}

async function applyLanguage(lang) {
  appState.lang = lang;
  const dict = I18N[lang] || I18N.ru;
  document.documentElement.lang = lang;
  document.documentElement.dir = dict.dir;
  document.title = dict.appTitle;
  $("app-title").textContent = dict.appTitle;
  $("app-subtitle").textContent = dict.appSubtitle;

  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.dataset.i18n;
    if (dict[key]) el.textContent = dict[key];
  });
  document.querySelectorAll(".lang-btn").forEach((btn) => {
    btn.classList.toggle("is-active", btn.dataset.lang === lang);
  });
  renderDomainCards();
  renderFlags();

  if (appState.activeStep === 3 && appState.sessionId) {
    await runAuditStep(false);
  } else if (appState.activeStep === 4 && appState.sessionId) {
    $("guardrail-summary").textContent = dict.pass_msg;
    await runFinalize(false);
  }
}

async function init() {
  const resp = await fetch("/api/config");
  const cfg = await resp.json();
  appState.domains = cfg.domains || [];
  syncLocalBadge(cfg.local_customizations);
  hydrateLocalSettingsForm(cfg.local_settings);
  await applyLanguage("ru");

  document.querySelectorAll(".lang-btn").forEach((btn) => {
    btn.addEventListener("click", () => applyLanguage(btn.dataset.lang));
  });

  // Панель локальных настроек local/
  $("btn-toggle-local").addEventListener("click", () => {
    const panel = $("local-settings-panel");
    const open = panel.hidden;
    panel.hidden = !open;
    $("btn-toggle-local").setAttribute("aria-expanded", String(open));
    $("local-saved-msg").hidden = true;
  });
  $("btn-close-local").addEventListener("click", () => {
    $("local-settings-panel").hidden = true;
    $("btn-toggle-local").setAttribute("aria-expanded", "false");
  });
  $("btn-save-local").addEventListener("click", async () => {
    const budgetVal = $("local-max-budget").value.trim();
    const res = await apiPost("/api/local-settings", {
      max_monthly_budget_nis: budgetVal === "" ? null : Number(budgetVal),
      require_shabbat_quiet_window_for_outreach: $("local-shabbat").checked,
      forbid_vps_docker: $("local-no-vps").checked,
    });
    if (res.ok) {
      syncLocalBadge(res.data.local_customizations);
      const msg = $("local-saved-msg");
      msg.textContent = I18N[appState.lang].local_saved;
      msg.hidden = false;
    }
  });

  $("btn-to-draft").addEventListener("click", async () => {
    showAlert("");
    const startRes = await apiPost("/api/session/start", { language: appState.lang });
    if (!startRes.ok) {
      showAlert(startRes.data.message || "Ошибка запуска сессии");
      return;
    }
    appState.sessionId = startRes.data.session_id;

    const tools = $("current-tools").value.split(",").map((s) => s.trim()).filter(Boolean);
    const factors = $("special-factors").value.split(",").map((s) => s.trim()).filter(Boolean);

    const discRes = await apiPost("/api/session/discovery", {
      session_id: appState.sessionId,
      language: appState.lang,
      domain_key: appState.selectedDomain,
      business_type: $("business-type").value,
      industry: appState.selectedDomain,
      pain_point: $("pain-point").value,
      monthly_volume: $("monthly-volume").value,
      current_tools: tools,
      budget_nis_monthly: Number($("budget-nis").value || 0),
      implementation_mode: $("impl-mode").value,
      human_sms_boundary_confirmed: $("confirm-sms-boundary").checked,
      special_factors: factors,
      expenses_under_30: $("expenses-under-30").checked,
    });

    if (!discRes.ok || discRes.data.status !== "OK") {
      showAlert(discRes.data.reason || discRes.data.message || "Проверьте обязательные поля");
      return;
    }

    $("draft-tier-badge").textContent = discRes.data.recommended_tier;
    $("draft-reason").textContent = "";
    appendBidiSafe($("draft-reason"), discRes.data.recommended_reason);

    appState.detectedFlags = discRes.data.discovery.detected_israel_flags || [];
    renderFlags();

    if (appState.selectedDomain === "osek-patur" && $("expenses-under-30").checked) {
      $("final-cost-nis").value = "0";
    } else {
      $("final-cost-nis").value = $("budget-nis").value || "80";
    }

    setStep(2);
  });

  $("btn-back-1").addEventListener("click", () => setStep(1));
  $("btn-back-2").addEventListener("click", () => setStep(2));
  $("btn-approve-audit").addEventListener("click", () => runAuditStep(true));
  $("btn-finalize").addEventListener("click", () => runFinalize(true));

  document.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      appState.activeTab = btn.dataset.tab;
      document.querySelectorAll(".tab-btn").forEach((b) => {
        const active = b === btn;
        b.classList.toggle("is-active", active);
        b.setAttribute("aria-selected", String(active));
      });
      renderActiveTabView();
    });
  });

  $("btn-copy").addEventListener("click", async () => {
    await navigator.clipboard.writeText(appState.docs[appState.activeTab] || "");
    const btn = $("btn-copy");
    btn.textContent = I18N[appState.lang].btn_copied;
    setTimeout(() => {
      btn.textContent = I18N[appState.lang].btn_copy;
    }, 1500);
  });

  $("btn-download").addEventListener("click", () => {
    const filename =
      appState.activeTab === "passport"
        ? `business-passport-${appState.selectedDomain}-${appState.lang}.md`
        : `universal-build-pack-${appState.selectedDomain}.md`;
    downloadFile(filename, appState.docs[appState.activeTab] || "", "text/markdown;charset=utf-8");
  });

  $("btn-dl-ics").addEventListener("click", () => {
    if (appState.artifacts?.ics) {
      downloadFile(appState.artifacts.ics.filename, appState.artifacts.ics.content, "text/calendar;charset=utf-8");
    }
  });
  $("btn-dl-csv").addEventListener("click", () => {
    if (appState.artifacts?.csv) {
      downloadFile(appState.artifacts.csv.filename, appState.artifacts.csv.content, "text/csv;charset=utf-8");
    }
  });
  $("btn-dl-gift").addEventListener("click", () => {
    if (appState.artifacts?.gift_letter) {
      downloadFile(
        appState.artifacts.gift_letter.filename,
        appState.artifacts.gift_letter.content,
        "text/markdown;charset=utf-8"
      );
    }
  });

  $("btn-print").addEventListener("click", () => window.print());
  $("btn-restart").addEventListener("click", () => setStep(1));
}

init();
