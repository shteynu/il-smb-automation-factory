#!/usr/bin/env python3
"""Собирает единый системный промпт для веб-чатов (ChatGPT / Gemini Gems / Grok).

Автоматически объединяет защищённое ядро репозитория и локальные правки
пользователя из папки `local/` (если не указан флаг `--no-local`).
Результат по умолчанию записывается в `dist/STANDALONE_PROMPT.md` (вне Git).
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def strip_frontmatter(text: str) -> str:
    """Удаляет YAML frontmatter (--- ... ---) в начале SKILL.md."""
    return re.sub(r"\A---\s*\n.*?\n---\s*\n", "", text, flags=re.DOTALL).strip()


def read_md(path: Path) -> str:
    return strip_frontmatter(path.read_text(encoding="utf-8"))


def collect_local_files(repo_root: Path) -> dict[str, list[Path]]:
    """Находит активные локальные файлы пользователя в `local/`, исключая примеры."""
    local_dir = repo_root / "local"
    result: dict[str, list[Path]] = {
        "overrides": [],
        "guardrails": [],
        "domains": [],
        "mcp_rules": [],
    }
    if not local_dir.exists():
        return result

    overrides = local_dir / "overrides.md"
    if overrides.is_file():
        result["overrides"].append(overrides)

    guardrails = local_dir / "guardrails.md"
    if guardrails.is_file():
        result["guardrails"].append(guardrails)

    mcp_rules = local_dir / "mcp-rules.json"
    if mcp_rules.is_file():
        result["mcp_rules"].append(mcp_rules)

    local_domains = local_dir / "domains"
    if local_domains.is_dir():
        for p in sorted(local_domains.glob("*.md")):
            if not p.name.endswith(".example.md") and p.name != "_template.md":
                result["domains"].append(p)

    return result


def build_prompt(
    repo_root: Path = REPO_ROOT,
    include_local: bool = True,
    domain_filter: str | None = None,
) -> tuple[str, list[str]]:
    """Собирает текст единого промпта и возвращает (текст, список включённых файлов)."""
    sections: list[str] = []
    included: list[str] = []

    sections.append(
        "# СИСТЕМНАЯ ИНСТРУКЦИЯ: Архитектор автоматизации для SMB в Израиле\n\n"
        "> Этот файл автоматически собран из репозитория `il-smb-automation-factory` "
        "для работы в веб-чатах (ChatGPT, Gemini Gems, Grok, Claude Projects) без MCP-сервера.\n"
        "> Соблюдай порядок фаз (0 → 1 → 2 → Утверждение → 3 → 4 → 5) строго последовательно."
    )

    skill_path = repo_root / "SKILL.md"
    sections.append(strip_frontmatter(read_md(skill_path)))
    included.append("SKILL.md")

    protocol_dir = repo_root / "protocol"
    for p in sorted(protocol_dir.glob("*.md")):
        sections.append(read_md(p))
        included.append(str(p.relative_to(repo_root)))

    israel_dir = repo_root / "israel"
    for name in ("ecosystem.md", "compliance-guardrails.md"):
        p = israel_dir / name
        if p.is_file():
            sections.append(read_md(p))
            included.append(str(p.relative_to(repo_root)))

    domains_dir = repo_root / "domains"
    for p in sorted(domains_dir.glob("*.md")):
        if p.name == "_template.md":
            continue
        if domain_filter and domain_filter.lower() not in p.stem.lower():
            continue
        sections.append(read_md(p))
        included.append(str(p.relative_to(repo_root)))

    if include_local:
        local_files = collect_local_files(repo_root)
        local_blocks: list[str] = []

        for p in local_files["overrides"]:
            local_blocks.append(read_md(p))
            included.append(str(p.relative_to(repo_root)))

        for p in local_files["guardrails"]:
            local_blocks.append(read_md(p))
            included.append(str(p.relative_to(repo_root)))

        for p in local_files["domains"]:
            if domain_filter and domain_filter.lower() not in p.stem.lower():
                continue
            local_blocks.append(read_md(p))
            included.append(str(p.relative_to(repo_root)))

        for p in local_files["mcp_rules"]:
            rules_data = json.loads(p.read_text(encoding="utf-8"))
            local_blocks.append(
                "## Локальные жёсткие правила проверки (`local/mcp-rules.json`)\n\n"
                "Учитывай эти локальные ограничения при оценке плана в Фазе 4:\n\n"
                "```json\n"
                + json.dumps(rules_data, ensure_ascii=False, indent=2)
                + "\n```"
            )
            included.append(str(p.relative_to(repo_root)))

        if local_blocks:
            sections.append(
                "# ЛОКАЛЬНЫЕ ПРАВКИ И УСИЛЕНИЯ ПОЛЬЗОВАТЕЛЯ (ПРИОРИТЕТ ПОВЕРХ ЯДРА)\n\n"
                + "\n\n---\n\n".join(local_blocks)
            )

    content = "\n\n---\n\n".join(sections) + "\n"
    return content, included


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Сборка единого промпта для ChatGPT / Gemini Gems / Grok."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=REPO_ROOT / "dist" / "STANDALONE_PROMPT.md",
        help="Путь для сохранения итогового файла (по умолчанию dist/STANDALONE_PROMPT.md).",
    )
    parser.add_argument(
        "--no-local",
        action="store_true",
        help="Не включать локальные правки из папки local/.",
    )
    parser.add_argument(
        "--domain",
        type=str,
        default=None,
        help="Включить только отраслевые плейбуки, содержащие подстроку в имени файла.",
    )
    args = parser.parse_args()

    content, included = build_prompt(
        repo_root=REPO_ROOT,
        include_local=not args.no_local,
        domain_filter=args.domain,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(content, encoding="utf-8")

    local_count = sum(1 for item in included if item.startswith("local/"))
    print(f"✅ Собрано: {args.output}")
    print(f"   Файлов включено: {len(included)} (локальных оверрайдов: {local_count})")
    print(f"   Размер: {len(content):,} символов")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
