@echo off
setlocal
set "CODEX_HOME=%~dp0codex_home"
set "OUT=%~dp0env_check.txt"
> "%OUT%" echo checked_at=%DATE% %TIME%
>> "%OUT%" echo CODEX_HOME=%CODEX_HOME%
>> "%OUT%" echo --- where codex
where codex >> "%OUT%" 2>&1
>> "%OUT%" echo --- version
call codex --version >> "%OUT%" 2>&1
>> "%OUT%" echo --- login status
call codex login status >> "%OUT%" 2>&1
>> "%OUT%" echo --- exec help
call codex exec --help >> "%OUT%" 2>&1
>> "%OUT%" echo --- features
call codex features list >> "%OUT%" 2>&1
>> "%OUT%" echo --- mcp list
call codex mcp list >> "%OUT%" 2>&1
>> "%OUT%" echo --- files in clean CODEX_HOME
dir /b /s "%CODEX_HOME%" | findstr /v /i "auth.json sessions\\ log" >> "%OUT%" 2>&1
>> "%OUT%" echo --- end
echo Xong. Ket qua ghi o %OUT%
pause
