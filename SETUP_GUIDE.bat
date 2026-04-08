@echo off
REM MP3 Renamer - Advanced Setup Guide

echo.
echo =====================================================
echo  🎵 MP3 RENAMER - COMPLETE SETUP
echo =====================================================
echo.
echo 📦 AVAILABLE FILES:
echo.
echo  1. MP3 Renamer.exe (GUI Version - RECOMMENDED)
echo     - सबसे आसान और user-friendly
echo     - बस click करके चलाएं
echo     - सभी options graphically उपलब्ध
echo.
echo  2. Command Line Scripts:
echo     - mp3_renamer.py (Python script)
echo     - mp3_renamer_gui.py (Python GUI script)
echo.
echo =====================================================
echo.
echo 🚀 कैसे चलाएं:
echo.
echo Option 1: GUI (सबसे आसान)
echo -----------
echo सीधे डबल-क्लिक करें:
echo   • MP3 Renamer.exe
echo.
echo OR Run:
echo   "Launch GUI.bat"
echo.

echo Option 2: Command Line
echo -----------
echo PowerShell में निम्न कमांड चलाएं:
echo   uv run python mp3_renamer.py "path\to\music\folder"
echo.
echo Example:
echo   uv run python mp3_renamer.py "C:\Users\SANDEEP\Music"
echo.
echo Dry-run (सिर्फ देखें):
echo   uv run python mp3_renamer.py "path" --dry-run
echo.

echo =====================================================
echo.
echo 💡 USAGE EXAMPLES:
echo.
echo 1. करंट फोल्डर को रीनेम करें:
echo    uv run python mp3_renamer.py
echo.
echo 2. विशेष फोल्डर:
echo    uv run python mp3_renamer.py "D:\Music\Downloads"
echo.
echo 3. पहले देखें (DRY RUN):
echo    uv run python mp3_renamer.py "D:\Music" --dry-run
echo.

echo =====================================================
echo.
echo ⚙️ REQUIREMENTS:
echo.
echo Python 3.6+ (पहले से installed है)
echo Packages:
echo   - mutagen (audio metadata reading)
echo   - tkinter (GUI - Python में built-in)
echo.
echo Installed status: ✓ सभी ready हैं
echo.

echo =====================================================
echo.
echo 📝 FEATURES:
echo.
echo ✅ सभी audio formats सपोर्ट:
echo    MP3, FLAC, OGG, WAV, M4A
echo.
echo ✅ Metadata से title निकालता है
echo.
echo ✅ Invalid characters को हटाता है
echo.
echo ✅ Dry-run mode (safe)
echo.
echo ✅ हिंदी और अंग्रेजी दोनों
echo.

echo =====================================================
echo.
pause
