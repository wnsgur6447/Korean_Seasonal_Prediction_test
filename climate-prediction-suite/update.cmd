@echo off
cd /d "%~dp0"
.venv\Scripts\python.exe -X utf8 install.py --latest
if errorlevel 1 (echo Update failed.) else (echo Updated. Refresh your browser.)
pause
