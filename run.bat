@echo off
REM Quick launcher for MP3 Renamer
REM windows के लिए आसान launcher
REM

if "%1"=="" (
    echo.
    echo ===== MP3 Renamer =====
    echo.
    echo उपयोग:
    echo   1. करंट फोल्डर को रीनेम करने के लिए:
    echo      python mp3_renamer.py
    echo.
    echo   2. विशेष फोल्डर के लिए:
    echo      python mp3_renamer.py "C:\path\to\folder"
    echo.
    echo   3. Dry-run (देखें, बदलें नहीं):
    echo      python mp3_renamer.py --dry-run
    echo.
    echo.
    python mp3_renamer.py
) else (
    python mp3_renamer.py %*
)

pause
