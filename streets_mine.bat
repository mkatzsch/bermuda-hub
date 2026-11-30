@echo off
rem Bermuda Hub: street miner. Reads the roads, parish lines and coastline from OpenStreetMap for the street game.
rem Part of Bermuda Hub | github.com/mkatzsch/bermuda-hub
rem Version: 1.0
rem Last Updated: 2026-11-29
rem Change Log
rem   1.0 2026-11-29  First release.
rem Depends on: streets.py in this folder, Anaconda Python, the internet. Result: events\data\streets.json
cd /d "%~dp0"
set PY=%USERPROFILE%\anaconda3\python.exe
if not exist "%PY%" set PY=python
"%PY%" streets.py > streets_mine_output.log 2>&1
