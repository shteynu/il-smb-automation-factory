#!/usr/bin/env python3
"""Лёгкий MCP-сервер (JSON-RPC 2.0 over stdio) для `il-smb-automation-factory`.

Работает на чистом Python 3 (stdlib) без `pip install`.
Совместим с Antigravity, Claude Code, Codex, Cursor, Windsurf и Gemini CLI.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

# Добавляем текущую директорию в sys.path для запуска как standalone-скрипта
sys.path.insert(0, str(Path(__file__).resolve().parent))

from engine import InspectorEngine, REPO_ROOT  # noqa: E402

SERVER_NAME = "il-smb-inspector"
SERVER_VERSION = "0.2.0"
PROTOCOL_VERSION = "2024-11-05"

TOOLS: list[dict[str, Any]] = [
    {
        "name": "get_local_customizations",
        "description": (
            "Показывает активные локальные файлы пользователя в папке local/ "
            "(overrides.md, guardrails.md, domains/*.md, mcp-rules.json), "
            "которые применяются поверх ядра и не попадают в Git."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {},
        },
    },
    {
        "name": "start_session",
        "description": "Запускает новую сессию проектирования (Фаза 0) и подгружает локальные правила.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "language": {
                    "type": "string",
                    "enum": ["ru", "he", "en"],
                    "default": "ru",
                    "description": "Язык общения с владельцем бизнеса.",
                },
                "capability_mode": {
                    "type": "string",
                    "enum": [
                        "mode_a_full_agentic",
                        "mode_b_solo_web",
                        "mode_c_offline",
                    ],
                    "default": "mode_a_full_agentic",
                    "description": "Режим возможностей текущей агентской среды.",
                },
            },
        },
    },
    {
        "name": "record_discovery",
        "description": "Фиксирует результаты Фазы 1 (Бизнес-интервью) и определяет израильские флаги риска.",
        "inputSchema": {
            "type": "object",
            "required": [
                "session_id",
                "business_type",
                "industry",
                "pain_point",
                "monthly_volume",
                "current_tools",
                "budget_nis_monthly",
                "implementation_mode",
                "human_sms_boundary_confirmed",
            ],
            "properties": {
                "session_id": {"type": "string"},
                "business_type": {"type": "string"},
                "industry": {"type": "string"},
                "pain_point": {"type": "string"},
                "monthly_volume": {"type": "string"},
                "current_tools": {"type": "array", "items": {"type": "string"}},
                "budget_nis_monthly": {"type": "number"},
                "implementation_mode": {"type": "string"},
                "human_sms_boundary_confirmed": {"type": "boolean"},
                "special_factors": {"type": "array", "items": {"type": "string"}},
            },
        },
    },
    {
        "name": "propose_draft_plan",
        "description": "Фиксирует Черновик плана v1 (Фаза 2) и проверяет правило Бритвы Оккама (Tier -1..3).",
        "inputSchema": {
            "type": "object",
            "required": ["session_id", "tier", "summary"],
            "properties": {
                "session_id": {"type": "string"},
                "tier": {
                    "type": "string",
                    "enum": ["tier_-1", "tier_0", "tier_1", "tier_2", "tier_3"],
                },
                "summary": {"type": "string"},
                "tier3_justification": {"type": "string"},
                "uses_chrome_human_login": {"type": "boolean"},
                "mcp_connectors": {"type": "array", "items": {"type": "string"}},
            },
        },
    },
    {
        "name": "approve_draft_plan",
        "description": "Фиксирует явное утверждение черновика владельцем и разблокирует Фазу 3 (Отраслевая экспертиза).",
        "inputSchema": {
            "type": "object",
            "required": ["session_id", "user_confirmation_text"],
            "properties": {
                "session_id": {"type": "string"},
                "user_confirmation_text": {"type": "string"},
            },
        },
    },
    {
        "name": "record_domain_audit",
        "description": "Фиксирует итоги Фазы 3 (Отраслевой аудит по Израилю) с проверкой Evidence Gate.",
        "inputSchema": {
            "type": "object",
            "required": [
                "session_id",
                "researched_sources",
                "israel_alternatives",
                "compliance_findings",
                "recommended_changes_diff",
            ],
            "properties": {
                "session_id": {"type": "string"},
                "researched_sources": {"type": "array", "items": {"type": "string"}},
                "israel_alternatives": {"type": "array", "items": {"type": "string"}},
                "compliance_findings": {"type": "array", "items": {"type": "string"}},
                "recommended_changes_diff": {"type": "array", "items": {"type": "string"}},
                "offline_mode": {"type": "boolean", "default": False},
            },
        },
    },
    {
        "name": "audit_blueprint",
        "description": (
            "Финальный жёсткий инспектор (Фаза 4): проверяет границы безопасности, "
            "израильский комплаенс и локальные правила из local/mcp-rules.json перед выдачей Фазы 5."
        ),
        "inputSchema": {
            "type": "object",
            "required": [
                "session_id",
                "final_tier",
                "estimated_monthly_cost_nis",
                "blueprint_text",
                "has_human_in_the_loop",
                "has_fallback_plan",
                "has_business_passport",
                "has_build_pack",
            ],
            "properties": {
                "session_id": {"type": "string"},
                "final_tier": {
                    "type": "string",
                    "enum": ["tier_-1", "tier_0", "tier_1", "tier_2", "tier_3"],
                },
                "estimated_monthly_cost_nis": {"type": "number"},
                "blueprint_text": {"type": "string"},
                "has_human_in_the_loop": {"type": "boolean"},
                "has_fallback_plan": {"type": "boolean"},
                "has_business_passport": {"type": "boolean"},
                "has_build_pack": {"type": "boolean"},
                "uses_bank_credential_scraper": {"type": "boolean", "default": False},
                "auto_submits_to_gov": {"type": "boolean", "default": False},
                "asks_for_user_sms_or_passwords": {"type": "boolean", "default": False},
                "sends_customer_outreach": {"type": "boolean", "default": False},
                "has_opt_in_and_unsubscribe": {"type": "boolean", "default": False},
                "has_shabbat_quiet_window": {"type": "boolean", "default": False},
            },
        },
    },
]


class MCPServer:
    def __init__(self, repo_root: Path = REPO_ROOT) -> None:
        self.engine = InspectorEngine(repo_root=repo_root)

    def handle_request(self, req: dict[str, Any]) -> dict[str, Any] | None:
        method = req.get("method")
        req_id = req.get("id")
        params = req.get("params") or {}

        # Уведомления (без id) не требуют ответа
        if req_id is None:
            return None

        if method == "initialize":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "protocolVersion": PROTOCOL_VERSION,
                    "capabilities": {"tools": {}},
                    "serverInfo": {
                        "name": SERVER_NAME,
                        "version": SERVER_VERSION,
                    },
                },
            }

        if method == "ping":
            return {"jsonrpc": "2.0", "id": req_id, "result": {}}

        if method == "tools/list":
            return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}

        if method == "tools/call":
            tool_name = params.get("name")
            arguments = params.get("arguments") or {}
            try:
                result = self._dispatch_tool(tool_name, arguments)
                is_error = isinstance(result, dict) and result.get("status") == "BLOCKED"
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "content": [
                            {
                                "type": "text",
                                "text": json.dumps(result, ensure_ascii=False, indent=2),
                            }
                        ],
                        "isError": is_error,
                    },
                }
            except Exception as exc:  # noqa: BLE001
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "content": [
                            {
                                "type": "text",
                                "text": json.dumps(
                                    {"status": "ERROR", "message": str(exc)},
                                    ensure_ascii=False,
                                ),
                            }
                        ],
                        "isError": True,
                    },
                }

        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {
                "code": -32601,
                "message": f"Method not found: {method}",
            },
        }

    def _dispatch_tool(self, name: str, args: dict[str, Any]) -> dict[str, Any]:
        dispatch = {
            "get_local_customizations": self.engine.get_local_customizations,
            "start_session": self.engine.start_session,
            "record_discovery": self.engine.record_discovery,
            "propose_draft_plan": self.engine.propose_draft_plan,
            "approve_draft_plan": self.engine.approve_draft_plan,
            "record_domain_audit": self.engine.record_domain_audit,
            "audit_blueprint": self.engine.audit_blueprint,
        }
        if name not in dispatch:
            raise ValueError(f"Неизвестный инструмент: {name}")
        return dispatch[name](**args)


def main() -> int:
    repo_root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else REPO_ROOT
    server = MCPServer(repo_root=repo_root)

    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as exc:
            err = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": f"Parse error: {exc}"},
            }
            sys.stdout.write(json.dumps(err, ensure_ascii=False) + "\n")
            sys.stdout.flush()
            continue

        resp = server.handle_request(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
