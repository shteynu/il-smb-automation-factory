# `il-smb-automation-factory` — Automation Architect for Israeli SMBs

A universal system (skill + protocol + optional **MCP inspector** + standalone web-chat bundle builder) that guides non-technical small and medium business owners in Israel from a vague problem to an **Israel-validated, safe, and ROI-positive automation plan**.

Works in **any agentic environment**: Antigravity, Claude Code, Codex, Gemini CLI, Cursor, Windsurf, as well as web chats (ChatGPT, Gemini Gems, Grok).

---

## What the System Does (6 Phases)

1. **Phase 0 · Environment Routing:** detects the owner's language (Hebrew / Russian / English), agent capabilities (subagents, web search, MCP), and loads local rules from `local/`.
2. **Phase 1 · Business Interview (Zero Tech Jargon):** 2–3 short questions at a time to capture key numbers, current tools, budget in `₪`, and implementation mode.
3. **Phase 2 · Minimal Tier Selection (`Tier -1..3`) & Draft v1:** Occam's Razor rule — never recommends an AI agent where an off-the-shelf SaaS tool or the `עוסק זעיר` regime is enough. Waits for explicit approval of the draft.
4. **Phase 3 · Israel Domain Research:** after draft approval, runs 3 independent research tracks (local market & MCP connectors, Israeli laws & compliance risks, build-vs-buy economics).
5. **Phase 4 · Guardrail Inspection & Diff (`v1 → v2`):** strict safety checks (`mcp-inspector` + checklists): hybrid data collection (`MCP read-only` → `Chrome` with owner SMS login), ban on password-based bank scrapers, ban on automated Gov.il submissions, `חוק הספאם` (Anti-Spam Law), and `תיקון 13` (Privacy Protection Law Amendment 13).
6. **Phase 5 · Dual Output Package:**
   - **Business Passport** *(for the owner: zero tech jargon, economics in `₪`, 14-day pilot plan)*.
   - **Universal Build Pack** *(portable blueprint + prompt + test cases for any agentic environment or contractor)*.

---

## Quick Start

### 1. Clone & Enable Core Protection
```bash
git clone https://github.com/shteynu/il-smb-automation-factory.git
cd il-smb-automation-factory
bash scripts/install-hooks.sh
```

### 2. 1-Click Install for ALL Desktop AI Agents (BYO Desktop Agent)
If the client uses their own desktop AI agent (**Antigravity**, **Claude Desktop**, **Codex**, **Cursor**, **Gemini CLI**), run the installer (or double-click `Install-Desktop-Agent.command` on macOS / `Install-Desktop-Agent.bat` on Windows):

```bash
python3 scripts/install-desktop-agent.py --target all
```

What the installer configures automatically (with `.bak` backups):
- **Antigravity:** builds a complete plugin in `~/.gemini/config/plugins/il-smb-automation-factory/` (`plugin.json`, `assets/logo.svg`, `skills/`, `rules/AGENTS.md`, `mcp_config.json`).
- **Claude Desktop:** safely adds `il-smb-inspector` to `claude_desktop_config.json` and builds the `dist/il-smb-automation-factory.mcpb` bundle.
- **Codex / Cursor / Gemini CLI:** installs the skill and/or MCP config block into local configuration files.
- Rebuilds `dist/STANDALONE_PROMPT.md` for web chats (ChatGPT / Grok / Gemini Gems).

### 3. Web Showcase & Visual PDF Passport (`web-wizard`, RU / עברית RTL / EN)
Launch the local wizard and visual report generator using pure Python 3 (no `npm` or `pip` required):
```bash
python3 web-wizard/app.py
```
Open `http://127.0.0.1:8765`:
- 100% native trilingual reports (**Russian / עברית RTL / English**) with no language mixing;
- visual **Business Passport** with a `₪` comparison table and clean print-to-PDF layout;
- 1-click downloads for practical files (`.ics` deadline calendar, `.csv` Excel tracker, bilingual HE/EN donor letter template);
- **⚙️ My Rules (`local/`)** UI panel — saves your budget limits and Shabbat rules to `local/mcp-rules.json` without manual JSON editing and outside Git.

---

## Local User Customizations & Git Core Protection

Users can **locally apply any custom extensions** (new features, custom industry playbooks, budget limits, MCP inspector rules), while the **core stays protected from accidental Git commits**:

- All local customizations belong strictly in **`local/`** (see `local/README.md` for details):
  - `local/overrides.md` — extra steps, features, and protocol rules;
  - `local/guardrails.md` — additional safety boundaries;
  - `local/domains/*.md` — your custom industry playbooks;
  - `local/mcp-rules.json` — custom rules for `mcp-inspector`.
- Both `local/` and `dist/` are listed in `.gitignore`.
- The `.githooks/pre-commit` hook **blocks committing** private local files and accidental edits to the core.
- For intentional official core updates by a maintainer, use:
  ```bash
  ALLOW_CORE_EDIT=1 git commit -m "..."
  ```

---

## Repository Structure

```text
il-smb-automation-factory/
├── SKILL.md                     # Entry point for agentic systems
├── AGENTS.md                    # Entry point for IDE agents
├── protocol/                    # 6 protocol modules (Phases 0–5)
├── israel/                      # Israeli ecosystem, MCP map, and compliance
├── domains/                     # Israeli industry playbooks (עוסק פטור, clinics, services, e-commerce)
├── local/                       # Local user overrides (outside Git!)
├── mcp-inspector/               # Lightweight MCP server (state machine + guardrail inspector)
├── web-wizard/                  # Web showcase for business owners (RU / HE RTL / EN)
├── packaging/                   # Desktop agent plugin & bundle packaging templates
├── scripts/                     # Standalone prompt builder, desktop installer, and Git hook setup
├── tests/                       # Automated tests for MCP inspector, overrides, wizard, and builder
└── .githooks/                   # Pre-commit protection for core and private local files
```

---

## Verification & Tests

```bash
python3 -m unittest discover -s tests -v
```
