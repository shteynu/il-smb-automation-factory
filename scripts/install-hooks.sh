#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

chmod +x .githooks/pre-commit
git config core.hooksPath .githooks

echo "✅ Защита ядра активирована (core.hooksPath = .githooks)."
echo "   - Локальные правки делайте в папке local/ (вне Git)."
echo "   - Официальные изменения ядра мейнтейнером: ALLOW_CORE_EDIT=1 git commit ..."
