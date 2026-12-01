@echo off
chcp 65001 >nul
cd /d "%~dp0"
if exist "CalmStep_CBT_Diary.exe" (start "" "CalmStep_CBT_Diary.exe" & exit /b 0)
python main.py
