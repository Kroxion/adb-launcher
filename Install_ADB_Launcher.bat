@echo off
echo Checking for Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo Python not found! Installing Python via winget...
    winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
)
set "APP_DIR=%APPDATA%\ADBLauncher"
if not exist "%APP_DIR%" mkdir "%APP_DIR%"

echo Downloading ADB Launcher...
curl -L "https://raw.githubusercontent.com/Kroxion/adb-launcher/main/adb_launcher.py" -o "%APP_DIR%\adb_launcher.py"
curl -L "https://raw.githubusercontent.com/Kroxion/adb-launcher/main/icon.ico" -o "%APP_DIR%\icon.ico"
set "SHORTCUT=%APPDATA%\Microsoft\Windows\Start Menu\Programs\ADB Launcher.lnk"

powershell -NoProfile -Command "$ws = New-Object -ComObject WScript.Shell; $s = $ws.CreateShortcut('%SHORTCUT%'); $s.TargetPath = 'py.exe'; $s.Arguments = '\"%APP_DIR%\adb_launcher.py\"'; $s.WorkingDirectory = '%APP_DIR%'; $s.IconLocation = '%APP_DIR%\icon.ico'; $s.Save()"
echo Installation complete! Launching ADB Launcher...
timeout /t 2 /nobreak >nul
start "" "%SHORTCUT%"
exit
