@echo off
set "CODEX_HOME=%~dp0codex_home"
echo Dang nhap Codex bang tai khoan ChatGPT, chi cho thu muc codex_home rieng cua nghien cuu.
echo Trinh duyet se mo; dang nhap xong quay lai day.
call codex login
echo ---
call codex login status
pause
