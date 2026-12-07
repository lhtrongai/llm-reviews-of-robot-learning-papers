@echo off

powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0run_one.ps1" -Paper pilot1 -Arm A

pause

