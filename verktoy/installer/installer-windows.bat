@echo off
rem UrticaOpenMoire: kopierer programmet til din egen brukermappe og lager et ikon
rem pa skrivebordet og i Start-menyen. Krever ikke administrator.
set "DEST=%LOCALAPPDATA%\UrticaOpenMoire"
if not exist "%DEST%" mkdir "%DEST%"
copy /Y "%~dp0urticaopenmoire.html" "%DEST%\" >nul
copy /Y "%~dp0urticaopenmoire.ico" "%DEST%\" >nul
powershell -NoProfile -Command "$w=New-Object -ComObject WScript.Shell; $t=Join-Path $env:LOCALAPPDATA 'UrticaOpenMoire\urticaopenmoire.html'; $i=Join-Path $env:LOCALAPPDATA 'UrticaOpenMoire\urticaopenmoire.ico'; foreach($f in @([Environment]::GetFolderPath('Desktop'),[Environment]::GetFolderPath('Programs'))){ $s=$w.CreateShortcut((Join-Path $f 'UrticaOpenMoire.lnk')); $s.TargetPath=$t; $s.IconLocation=$i; $s.Description='UrticaOpenMoire (uten nett)'; $s.Save() }"
echo.
echo Ferdig: UrticaOpenMoire ligger pa skrivebordet og i Start-menyen.
echo Faerdig: UrticaOpenMoire ligger pa skrivebordet og i Start-menuen.
echo Done: UrticaOpenMoire is on the desktop and in the Start menu.
pause
