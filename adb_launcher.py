import os
import urllib.request
import zipfile
import json
import time
import shutil
import sys
import subprocess

APP_DIR = os.path.join(os.getenv("APPDATA"), "ADBLauncher")
CONFIG_FILE = os.path.join(APP_DIR, "config.json")
TOOLS_DIR = os.path.join(APP_DIR, "platform-tools")
os.makedirs(APP_DIR, exist_ok=True)
PLATFORM_TOOLS_URL = "https://dl.google.com/android/repository/platform-tools-latest-windows.zip"

current_device = None

BANNER = r"""
   ___    ____  ____     __                           __             
  /   |  / __ \/ __ )   / /   ____ ___  ______  _____/ /_  ___  _____
 / /| | / / / / __  |  / /   / __ `/ / / / __ \/ ___/ __ \/ _ \/ ___/
/ ___ |/ /_/ / /_/ /  / /___/ /_/ / /_/ / / / / /__/ / / /  __/ /    
/_/  |_/_____/_____/  /_____/\__,_/\__,_/_/ /_/\___/_/ /_/\___/_/   

========================================================================
=-=-=-=-=-=-=-=-=-=-=Designed And Wrote By Kroxion=-=-=-=-=-=-=-=-=-=-=-
========================================================================  
"""

def clear_screen():
    os.system("cls")
    print(BANNER)

def load_config():
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)

def save_config(data):
    with open(CONFIG_FILE, "w") as f:
        json.dump(data, f, indent=4)

def run_adb(args):
    adb_exe = os.path.join(TOOLS_DIR, "adb.exe")
    cmd = [adb_exe]
    if current_device is not None:
        if current_device["type"] == "wifi":
            cmd.extend(["-s", f"{current_device['ip']}:5555"])
        elif current_device["type"] == "usb":
            cmd.append("-d")
    cmd.extend(args)
    subprocess.run(cmd)

def loading_dots(message, seconds):
    dots = [".  ", ".. ", "..."]
    for i in range(seconds * 2):
        current_dots = dots[i % 3]
        print(f"\r{message}{current_dots}", end="")
        time.sleep(0.5)
    print()

def ask_lock_details():
    has_lock = input("Is a lock screen enabled on this device? (y/n): ").strip().lower()
    if has_lock != "y":
        return "none", ""

    print("\nSelect lock screen security method:")
    print("1) Swipe only (no PIN/password)")
    print("2) PIN / Password")
    sec_choice = input("Select (1-2): ").strip()

    if sec_choice == "2":
        code = input("Enter the device's PIN / Password: ").strip()
        return "pin", code
    return "swipe", ""

def select_current_device():
    global current_device
    clear_screen()
    config = load_config()

    if len(config["devices"]) == 0:
        print("No saved devices found! Add one in Settings -> Manage Devices first.")
        time.sleep(2)
        return

    print("=== Select Current Device ===")
    for i, dev in enumerate(config["devices"], start=1):
        print(f"{i}) {dev['name']} [{dev['type'].upper()}] - {dev['ip']}")

    choice = input("\nSelect device number (or Enter to cancel): ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(config["devices"]):
        current_device = config["devices"][int(choice) - 1]
        print(f"\nSelected: {current_device['name']}")
        if current_device["type"] == "wifi":
            adb_exe = os.path.join(TOOLS_DIR, "adb.exe")
            subprocess.run([adb_exe, "connect", f"{current_device['ip']}:5555"])
        time.sleep(1.5)

def quick_actions_menu():
    if current_device is None:
        clear_screen()
        print("No device selected! Please select a Current Device on the Main Menu first.")
        time.sleep(2)
        return

    while True:
        clear_screen()
        print(f"=== Quick Actions ({current_device['name']}) ===")
        print("1) Open Interactive ADB Shell")
        print("2) Wake & Unlock Device")
        print("3) Sleep / Lock Screen (Keyevent 223)")
        print("4) Reboot Device")
        print("5) Shutdown Device")
        print("6) Back to Main Menu")

        qa_choice = input("\nSelect an action (1-6): ").strip()

        if qa_choice == "1":
            clear_screen()
            print(f"Opening shell on {current_device['name']} (type 'exit' to return)...")
            run_adb(["shell"])
        elif qa_choice == "2":
            clear_screen()
            print(f"Waking {current_device['name']}...")
            run_adb(["shell", "input", "keyevent", "224"])
            time.sleep(0.5)

            lock_type = current_device.get("lock_type", "none")
            if lock_type in ["swipe", "pin"]:
                run_adb(["shell", "input", "swipe", "500", "1500", "500", "500", "300"])
                time.sleep(0.5)
            if lock_type == "pin":
                run_adb(["shell", "input", "text", current_device.get("lock_code", "")])
                run_adb(["shell", "input", "keyevent", "66"])
            print("Done!")
            time.sleep(1)
        elif qa_choice == "3":
            run_adb(["shell", "input", "keyevent", "223"])
            print("Sent sleep command!")
            time.sleep(1)
        elif qa_choice == "4":
            print("Rebooting device...")
            run_adb(["reboot"])
            time.sleep(1.5)
        elif qa_choice == "5":
            print("Shutting down device...")
            run_adb(["shell", "reboot", "-p"])
            time.sleep(1.5)
        elif qa_choice == "6":
            break
        else:
            print("Invalid choice!")
            time.sleep(1)

def run_setup():
    clear_screen()
    os.makedirs(TOOLS_DIR, exist_ok=True)
    zip_path = os.path.join(APP_DIR, "platform-tools.zip")

    loading_dots("Downloading Pre-requisites", 2)
    urllib.request.urlretrieve(PLATFORM_TOOLS_URL, zip_path)

    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(APP_DIR)

    os.remove(zip_path)
    print("Pre-requisites successfully downloaded!")

    config_data = {
        "tools_dir": TOOLS_DIR,
        "devices": []
    }
    save_config(config_data)
    time.sleep(1.5)

def manage_devices_menu():
    global current_device
    while True:
        clear_screen()
        print("=== Manage Devices ===")
        print("1) View Saved Devices")
        print("2) Add a Wi-Fi Device")
        print("3) Add a Wired Preset")
        print("4) Remove a Device")
        print("5) Exit to Settings")

        dev_choice = input("\nSelect an option (1-5): ").strip()

        if dev_choice == "1":
            clear_screen()
            config = load_config()
            if len(config["devices"]) == 0:
                print("No devices saved yet!")
            else:
                print("=== Saved Devices ===")
                for i, dev in enumerate(config["devices"], start=1):
                    lock_info = dev.get("lock_type", "none").upper()
                    print(f"{i}) {dev['name']} [{dev['type'].upper()}] - {dev['ip']} (Lock: {lock_info})")
            input("\nPress Enter to continue...")

        elif dev_choice == "2":
            clear_screen()
            name = input("Enter a name for this device: ").strip()
            ip = input("Enter the device's Local IP Address: ").strip()
            lock_type, lock_code = ask_lock_details()

            config = load_config()
            config["devices"].append({
                "name": name,
                "type": "wifi",
                "ip": ip,
                "lock_type": lock_type,
                "lock_code": lock_code
            })
            save_config(config)
            print(f"\nSaved '{name}' ({ip})!")
            time.sleep(1.5)

        elif dev_choice == "3":
            clear_screen()
            config = load_config()
            if any(dev["type"] == "usb" for dev in config["devices"]):
                print("A Wired (USB) preset is already saved! Only one is allowed.")
            else:
                lock_type, lock_code = ask_lock_details()
                config["devices"].append({
                    "name": "Wired (USB)",
                    "type": "usb",
                    "ip": "USB",
                    "lock_type": lock_type,
                    "lock_code": lock_code
                })
                save_config(config)
                print("Added Wired (USB) preset!")
            time.sleep(1.5)

        elif dev_choice == "4":
            clear_screen()
            config = load_config()
            if len(config["devices"]) == 0:
                print("No devices to remove!")
                time.sleep(1.5)
            else:
                for i, dev in enumerate(config["devices"], start=1):
                    print(f"{i}) {dev['name']} ({dev['ip']})")
                rem = input("\nEnter device number to remove (or Enter to cancel): ").strip()
                if rem.isdigit() and 1 <= int(rem) <= len(config["devices"]):
                    removed = config["devices"].pop(int(rem) - 1)
                    if current_device == removed:
                        current_device = None
                    save_config(config)
                    print(f"Removed '{removed['name']}'!")
                    time.sleep(1.5)
        elif dev_choice == "5":
            break
        else:
            print("Invalid choice!")
            time.sleep(1)

def settings_menu():
    global current_device
    while True:
        clear_screen()
        print("=== Settings ===")
        print("1) Re-run Setup / Re-download ADB")
        print("2) View Current Config")
        print("3) Manage Devices")
        print("4) Back to Main Menu")

        sub_choice = input("\nSelect an option (1-4): ").strip()

        if sub_choice == "1":
            clear_screen()
            current_device = None
            if os.path.exists(CONFIG_FILE):
                loading_dots("Deleting config file for setup", 3)
                os.remove(CONFIG_FILE)
            if os.path.exists(TOOLS_DIR):
                loading_dots("Deleting Platform Tools", 3)
                shutil.rmtree(TOOLS_DIR)
            run_setup()
        elif sub_choice == "2":
            clear_screen()
            config = load_config()
            print("=== Current Config ===")
            print(f"App Folder: {APP_DIR}")
            print(f"Tools Folder: {config.get('tools_dir', TOOLS_DIR)}")
            print(f"Saved Devices: {len(config['devices'])}")
            input("\nPress Enter to continue...")
        elif sub_choice == "3":
            manage_devices_menu()
        elif sub_choice == "4":
            break
        else:
            print("Invalid choice!")
            time.sleep(1)

clear_screen()

if not os.path.exists(CONFIG_FILE):
    loading_dots("No config found! Starting setup", 5)
    run_setup()

while True:
    clear_screen()
    active_label = f"{current_device['name']} ({current_device['ip']})" if current_device else "None Selected"
    print(f"Current Device: {active_label}\n")
    print("=== Main Menu ===")
    print("1) Select Current Device")
    print("2) Quick Actions")
    print("3) Settings")
    print("4) Exit")

    choice = input("\nSelect an option (1-4): ").strip()

    if choice == "1":
        select_current_device()
    elif choice == "2":
        quick_actions_menu()
    elif choice == "3":
        settings_menu()
    elif choice == "4":
        clear_screen()
        print("Thank you for using ADB Launcher!")
        print("Bye!")
        time.sleep(0.75)
        sys.exit()
    else:
        print("Invalid choice! Please enter 1, 2, 3, or 4.")
        time.sleep(1.5)
