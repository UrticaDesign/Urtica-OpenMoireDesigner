@echo off
rem Urtica OpenMoireDesigner: kopierer programmet til din egen brukermappe og lager et ikon
rem pa skrivebordet og i Start-menyen. Krever ikke administrator.
set "DEST=%LOCALAPPDATA%\Urtica OpenMoireDesigner"
if not exist "%DEST%" mkdir "%DEST%"
copy /Y "%~dp0urtica-openmoiredesigner.html" "%DEST%\" >nul
copy /Y "%~dp0urtica-openmoiredesigner.ico" "%DEST%\" >nul
powershell -NoProfile -Command "$w=New-Object -ComObject WScript.Shell; $t=Join-Path $env:LOCALAPPDATA 'Urtica OpenMoireDesigner\urtica-openmoiredesigner.html'; $i=Join-Path $env:LOCALAPPDATA 'Urtica OpenMoireDesigner\urtica-openmoiredesigner.ico'; foreach($f in @([Environment]::GetFolderPath('Desktop'),[Environment]::GetFolderPath('Programs'))){ $s=$w.CreateShortcut((Join-Path $f 'Urtica OpenMoireDesigner.lnk')); $s.TargetPath=$t; $s.IconLocation=$i; $s.Description='Urtica OpenMoireDesigner (uten nett)'; $s.Save() }"
echo.
echo Ferdig: Urtica OpenMoireDesigner ligger pa skrivebordet og i Start-menyen.
echo Faerdig: Urtica OpenMoireDesigner ligger pa skrivebordet og i Start-menuen.
echo Done: Urtica OpenMoireDesigner is on the desktop and in the Start menu.
pause
