@echo off
setlocal
set "CODEX_HOME=%~dp0codex_home"
set "S=%~dp0smoke"
if not exist "%S%" mkdir "%S%"
> "%S%\hello.txt" echo hello
cd /d "%S%"
echo Smoke test: shell commands in the sandbox (cheap, effort low).
codex exec --json --skip-git-repo-check -m gpt-6.2-sol -c model_reasoning_effort="low" -s workspace-write -C "%S%" "List the files in the current folder with a shell command, then write the word OK into a new file ok.txt in this folder with a shell command. Reply only with the file list." > "%~dp0smoke_events.jsonl" 2> "%~dp0smoke_stderr.txt"
echo exit=%ERRORLEVEL%
dir /b "%S%"
pause
