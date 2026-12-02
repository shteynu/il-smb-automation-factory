#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 scripts/install-desktop-agent.py
echo ""
read -n 1 -s -r -p "Нажмите любую клавишу, чтобы закрыть окно..."
echo ""
