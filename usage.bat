@echo off
rem Bermuda Hub: usage report. Reads this week's visit counts from GoatCounter and writes usage_report.txt.
rem Part of Bermuda Hub | github.com/mkatzsch/bermuda-hub
rem Version: 1.0
rem Last Updated: 2026-12-06
rem Change Log
rem   1.0 2026-12-06  First release.
rem Depends on: usage.py in this folder, Anaconda Python, the internet, and a GOATCOUNTER_TOKEN line in .env.
rem Result: usage_report.txt opens in Notepad when it is done. A copy goes to OneDrive (BermudaHub-backup).
cd /d "%~dp0"
set PY=%USERPROFILE%\anaconda3\python.exe
if not exist "%PY%" set PY=python
"%PY%" usage.py > usage_output.log 2>&1
if exist usage_report.txt start notepad usage_report.txt
