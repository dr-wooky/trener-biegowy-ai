@echo off
rem Wizard trenera biegowego — serwer lokalny (tylko 127.0.0.1, nic do internetu).
cd /d "%~dp0"
where py >nul 2>nul && (py -3 serwer.py %* & goto :eof)
where python >nul 2>nul && (python serwer.py %* & goto :eof)
echo.
echo Nie znaleziono Pythona. Zainstaluj go z https://www.python.org
echo albo otworz sam plik index.html w tym folderze (zapisz potem pobrany profil.md).
pause
