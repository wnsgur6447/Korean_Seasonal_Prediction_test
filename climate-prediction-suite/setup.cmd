@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
  py -3 -m venv .venv || python -m venv .venv || goto fail
)
.venv\Scripts\python.exe -X utf8 install.py || goto fail
call start.cmd
exit /b
:fail
echo Check Git, Python 3.11+ and your network connection.
pause
exit /b 1
