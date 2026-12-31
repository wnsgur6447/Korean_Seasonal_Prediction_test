@echo off
cd /d "%~dp0"
call .venv\Scripts\activate.bat
set "CA_DATA=%CD%\analysis_work\data"
set "CA_OUT=%CD%\analysis_work\output"
set "PYTHONUTF8=1"
cd climate_index_attribution\code
cmd /k
