@echo off
cd /d "%~dp0"
py -3 -m venv .venv
if errorlevel 1 goto fail
.venv\Scripts\python.exe -m pip install vgamepad
if errorlevel 1 goto fail
echo Kurulum tamamlandi. Baslat.bat dosyasini acin.
pause
exit /b 0
:fail
echo Kurulum basarisiz. Python ve surucu kurulumunu kontrol edin.
pause
exit /b 1
