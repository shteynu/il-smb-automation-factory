#!/usr/bin/env python3
"""1-клик установщик `il-smb-automation-factory` для всех десктопных ИИ-агентов.

Поддерживает:
- Antigravity (`~/.gemini/config/plugins/il-smb-automation-factory/`)
- Claude Desktop (`claude_desktop_config.json` + сборка `dist/il-smb-automation-factory.mcpb`)
- Codex (`~/.codex/skills/il-smb-automation-factory/` + блок MCP в `~/.codex/config.toml`)
- Cursor (`~/.cursor/mcp.json` + правило)
- Gemini CLI (`~/.gemini/skills/il-smb-automation-factory/`)
- Сборка `dist/STANDALONE_PROMPT.md` для ChatGPT / Grok / Gemini Gems

Все изменения конфигов делают безопасный backup (`.bak`) и НЕ затрагивают файлы ядра в Git.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import sys
import zipfile
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
PLUGIN_NAME = "il-smb-automation-factory"
MCP_SERVER_NAME = "il-smb-inspector"


def _backup_if_exists(path: Path) -> None:
    if path.is_file():
        backup = path.with_suffix(path.suffix + ".bak")
        shutil.copy2(path, backup)


def _merge_json_mcp_config(config_path: Path, server_args: list[str], dry_run: bool) -> dict[str, Any]:
    data: dict[str, Any] = {}
    if config_path.is_file():
        try:
            loaded = json.loads(config_path.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                data = loaded
        except json.JSONDecodeError:
            data = {}

    servers = data.setdefault("mcpServers", {})
    if not isinstance(servers, dict):
        servers = {}
        data["mcpServers"] = servers

    servers[MCP_SERVER_NAME] = {
        "command": "python3",
        "args": server_args,
    }

    if not dry_run:
        config_path.parent.mkdir(parents=True, exist_ok=True)
        _backup_if_exists(config_path)
        config_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    return {"config_path": str(config_path), "mcp_server": MCP_SERVER_NAME}


def _claude_config_path(home: Path) -> Path:
    sys_name = platform.system()
    if sys_name == "Darwin":
        return home / "Library" / "Application Support" / "Claude" / "claude_desktop_config.json"
    if sys_name == "Windows":
        appdata = Path(os.environ.get("APPDATA", str(home / "AppData" / "Roaming")))
        return appdata / "Claude" / "claude_desktop_config.json"
    return home / ".config" / "Claude" / "claude_desktop_config.json"


def _server_args(repo_root: Path) -> list[str]:
    return [str((repo_root / "mcp-inspector" / "server.py").resolve()), str(repo_root.resolve())]


def install_antigravity(home: Path, repo_root: Path, dry_run: bool = False) -> dict[str, Any]:
    plugin_dir = home / ".gemini" / "config" / "plugins" / PLUGIN_NAME
    skill_dir = plugin_dir / "skills" / PLUGIN_NAME
    rules_dir = plugin_dir / "rules"
    assets_dir = plugin_dir / "assets"

    if not dry_run:
        for d in (skill_dir, rules_dir, assets_dir):
            d.mkdir(parents=True, exist_ok=True)

        shutil.copy2(repo_root / "packaging" / "antigravity" / "plugin.json", plugin_dir / "plugin.json")
        shutil.copy2(repo_root / "packaging" / "assets" / "logo.svg", assets_dir / "logo.svg")

        # В SKILL.md внутри плагина добавляем явный абсолютный путь к базе репозитория,
        # чтобы агент находил protocol/, israel/, domains/ и local/ из любой рабочей папки.
        skill_text = (repo_root / "SKILL.md").read_text(encoding="utf-8")
        repo_hint = (
            f"\n\n> **Путь к базе знаний и локальным оверрайдам (`local/`):** `{repo_root.resolve()}`\n"
        )
        (skill_dir / "SKILL.md").write_text(skill_text + repo_hint, encoding="utf-8")

        rules_text = (
            f"# Правила плагина {PLUGIN_NAME}\n\n"
            f"- Базовый репозиторий: `{repo_root.resolve()}`.\n"
            "- Всегда проверяй папку `local/` перед стартом диалога.\n"
            "- Никогда не редактируй файлы ядра под запросы пользователя; все локальные правки пиши только в `local/`.\n"
            "- Всегда используй инструменты `il-smb-inspector` (MCP) для контроля фаз и границ безопасности.\n"
        )
        (rules_dir / "AGENTS.md").write_text(rules_text, encoding="utf-8")

        mcp_cfg = {
            "mcpServers": {
                MCP_SERVER_NAME: {
                    "command": "python3",
                    "args": _server_args(repo_root),
                }
            }
        }
        (plugin_dir / "mcp_config.json").write_text(
            json.dumps(mcp_cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    return {"target": "antigravity", "plugin_dir": str(plugin_dir), "dry_run": dry_run}


def build_claude_mcpb(repo_root: Path, output_path: Path | None = None, dry_run: bool = False) -> Path:
    bundle_path = output_path or (repo_root / "dist" / f"{PLUGIN_NAME}.mcpb")
    if not dry_run:
        bundle_path.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(bundle_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            zf.write(repo_root / "packaging" / "claude-desktop" / "manifest.json", "manifest.json")
            zf.write(repo_root / "mcp-inspector" / "server.py", "server.py")
            zf.write(repo_root / "mcp-inspector" / "engine.py", "engine.py")
            zf.write(repo_root / "packaging" / "assets" / "logo.svg", "icon.svg")
    return bundle_path


def install_claude(home: Path, repo_root: Path, dry_run: bool = False) -> dict[str, Any]:
    cfg_path = _claude_config_path(home)
    merged = _merge_json_mcp_config(cfg_path, _server_args(repo_root), dry_run=dry_run)
    mcpb_path = build_claude_mcpb(repo_root, dry_run=dry_run)
    return {
        "target": "claude",
        **merged,
        "mcpb_bundle": str(mcpb_path),
        "dry_run": dry_run,
    }


def install_codex(home: Path, repo_root: Path, dry_run: bool = False) -> dict[str, Any]:
    codex_dir = home / ".codex"
    skill_dir = codex_dir / "skills" / PLUGIN_NAME
    toml_path = codex_dir / "config.toml"
    args_toml = ", ".join(json.dumps(a) for a in _server_args(repo_root))
    section_header = f"[mcp_servers.{MCP_SERVER_NAME}]"
    toml_block = (
        f"\n{section_header}\n"
        'command = "python3"\n'
        f"args = [{args_toml}]\n"
    )

    if not dry_run:
        skill_dir.mkdir(parents=True, exist_ok=True)
        skill_text = (repo_root / "SKILL.md").read_text(encoding="utf-8")
        skill_text += f"\n\n> **Путь к базе знаний и `local/`:** `{repo_root.resolve()}`\n"
        (skill_dir / "SKILL.md").write_text(skill_text, encoding="utf-8")

        existing = toml_path.read_text(encoding="utf-8") if toml_path.is_file() else ""
        if section_header not in existing:
            _backup_if_exists(toml_path)
            toml_path.write_text(existing.rstrip() + "\n" + toml_block, encoding="utf-8")

    return {
        "target": "codex",
        "skill_dir": str(skill_dir),
        "config_toml": str(toml_path),
        "dry_run": dry_run,
    }


def install_cursor(home: Path, repo_root: Path, dry_run: bool = False) -> dict[str, Any]:
    mcp_path = home / ".cursor" / "mcp.json"
    merged = _merge_json_mcp_config(mcp_path, _server_args(repo_root), dry_run=dry_run)
    return {"target": "cursor", **merged, "dry_run": dry_run}


def install_gemini(home: Path, repo_root: Path, dry_run: bool = False) -> dict[str, Any]:
    skill_dir = home / ".gemini" / "skills" / PLUGIN_NAME
    if not dry_run:
        skill_dir.mkdir(parents=True, exist_ok=True)
        skill_text = (repo_root / "SKILL.md").read_text(encoding="utf-8")
        skill_text += f"\n\n> **Путь к базе знаний и `local/`:** `{repo_root.resolve()}`\n"
        (skill_dir / "SKILL.md").write_text(skill_text, encoding="utf-8")
    return {"target": "gemini", "skill_dir": str(skill_dir), "dry_run": dry_run}


def run_install(
    targets: list[str],
    home: Path | None = None,
    repo_root: Path = REPO_ROOT,
    dry_run: bool = False,
) -> list[dict[str, Any]]:
    target_home = (home or Path.home()).resolve()
    runners = {
        "antigravity": install_antigravity,
        "claude": install_claude,
        "codex": install_codex,
        "cursor": install_cursor,
        "gemini": install_gemini,
    }
    chosen = list(runners.keys()) if "all" in targets else targets
    results: list[dict[str, Any]] = []
    for t in chosen:
        if t not in runners:
            raise ValueError(f"Неизвестная цель установки: {t}")
        results.append(runners[t](target_home, repo_root, dry_run=dry_run))
    return results


def interactive_prompt() -> list[str]:
    print("\n=== Подключение помощника для бизнеса в Израиле ===")
    print("Какая программа-помощник установлена у вас на компьютере?")
    print("  1) Antigravity")
    print("  2) Claude")
    print("  3) Codex / ChatGPT")
    print("  4) Cursor")
    print("  5) Gemini")
    print("  6) Подключить сразу ко всем программам [рекомендуется]")
    choice = input("\nВведите номер [по умолчанию 6]: ").strip() or "6"
    mapping = {
        "1": ["antigravity"],
        "2": ["claude"],
        "3": ["codex"],
        "4": ["cursor"],
        "5": ["gemini"],
        "6": ["all"],
    }
    return mapping.get(choice, ["all"])


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Установщик il-smb-automation-factory для десктопных ИИ-агентов."
    )
    parser.add_argument(
        "--target",
        nargs="+",
        choices=["antigravity", "claude", "codex", "cursor", "gemini", "all"],
        default=None,
        help="Целевые десктопные агенты (если не указано — интерактивное меню).",
    )
    parser.add_argument(
        "--home",
        type=Path,
        default=None,
        help="Переопределить домашнюю директорию (для тестов).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Показать, что будет установлено, без записи файлов.",
    )
    args = parser.parse_args()

    targets = args.target if args.target else interactive_prompt()
    results = run_install(targets=targets, home=args.home, repo_root=REPO_ROOT, dry_run=args.dry_run)

    # Также пересобираем standalone-промпт для веб-чатов (ChatGPT / Grok / Gemini Gems)
    if not args.dry_run:
        sys.path.insert(0, str(REPO_ROOT / "scripts"))
        import importlib.util

        spec = importlib.util.spec_from_file_location(
            "build_standalone", REPO_ROOT / "scripts" / "build-standalone.py"
        )
        assert spec and spec.loader
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        text, _ = mod.build_prompt(repo_root=REPO_ROOT, include_local=True)
        out = REPO_ROOT / "dist" / "STANDALONE_PROMPT.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")

    names_ru = {
        "antigravity": "Antigravity",
        "claude": "Claude",
        "codex": "Codex",
        "cursor": "Cursor",
        "gemini": "Gemini",
    }
    connected = ", ".join(names_ru.get(r["target"], r["target"]) for r in results)
    print(f"\n✅ Готово! Помощник подключён для: {connected}.")
    print("Перезапустите вашу программу-помощник и просто напишите ей вашу задачу обычными словами.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
