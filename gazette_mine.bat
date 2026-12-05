@echo off
rem De Rock: Gazette miner. Reads old Royal Gazettes printed on a calendar day and lists passages for checking.
rem Part of De Rock (Bermuda Hub) | github.com/mkatzsch/bermuda-hub
rem Version: 1.0
rem Last Updated: 2026-12-04
rem Change Log
rem   1.0 2026-12-04  First release.
rem Depends on: gazette_mine.py in this folder, Anaconda Python, the internet (bnl.contentdm.oclc.org).
rem Result: events\data\gazette_candidates.json. What it said while running: gazette_mine_output.log
rem Double click for today and the next six days. Or from a terminal: gazette_mine.bat 12-25 3
cd /d "%~dp0"
set PY=%USERPROFILE%\anaconda3\python.exe
if not exist "%PY%" set PY=python
"%PY%" gazette_mine.py %* > gazette_mine_output.log 2>&1
