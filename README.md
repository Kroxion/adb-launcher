# ADB Launcher

A lightweight, menu-driven Windows CLI tool designed and written by **Kroxion** to manage Android Debug Bridge (ADB) devices, automate screen wake/unlock routines, and run quick device commands without memorizing terminal syntax.

### [⬇️ Download Latest Windows Installer (`ADB_Launcher_Setup.exe`)](https://github.com/Kroxion/adb-launcher/releases/download/Latest/ADB_Launcher_Setup.exe)

---

## Features

* **Automatic First-Time Setup:** Automatically downloads and extracts the official Android SDK Platform-Tools into `%APPDATA%\ADBLauncher` on first launch.
* **Multi-Device Management:** Save multiple Wi-Fi devices (Name + Local IP) alongside a dedicated Wired (USB) preset in `config.json`.
* **Active Device Targeting:** Select a current device from the Main Menu to automatically route all ADB commands (`-s` for Wi-Fi or `-d` for USB) to the right target.
* **Smart Wake & Unlock:** Stores optional lock screen preferences (`None`, `Swipe`, or `PIN/Password`) per device to wake the screen, swipe up, and enter your PIN automatically.
* **Quick Actions Menu:**
  * Launch an interactive `adb shell` session
  * Wake & unlock device
  * Sleep / lock screen (`keyevent 223`)
  * Reboot or shut down (`reboot -p`)
* **Built-In Maintenance:** View your current configuration paths, manage saved devices, or wipe and re-download Platform-Tools directly from the Settings menu.

---

## Installation

1. Download **`ADB_Launcher_Setup.exe`** using the link above.
2. Run the installer to set up ADB Launcher in `%APPDATA%\ADBLauncher` and add a shortcut to your Windows Start Menu.
3. Launch **ADB Launcher** from your Start Menu—on its first run, it will automatically fetch the latest Android Platform-Tools.

> **Note:** Requires **Python 3** installed on Windows (with `Add python.exe to PATH` enabled). Because the installer is not code-signed, Windows SmartScreen may show a warning on first run—click **More info -> Run anyway** to proceed.

---

## Device Prerequisites

Before connecting a device:
1. Open **Settings > About phone / device** and tap **Build number** 7 times to enable **Developer options**.
2. Enable **USB debugging** (and **Wireless debugging** if connecting over Wi-Fi).
3. Approve the **"Allow USB debugging?"** prompt on your device's screen when connecting for the first time.

---

## Credits

Designed and written by **Kroxion**.

## Credit To Pre-Requisites

[Google's Platform Tools](https://developer.android.com/tools/releases/platform-tools)
[Genymobile's Scrcpy](https://github.com/genymobile/scrcpy)
