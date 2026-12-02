@echo off
chcp 65001 >nul
cd /d "%~dp0"
python scripts\install-desktop-agent.py
pause
