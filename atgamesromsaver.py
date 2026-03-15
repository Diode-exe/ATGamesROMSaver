"""ATGames ROM Saver
This script is designed to help users extract ROMs from their ATGames devices using ADB"""

import zipfile
import io
import subprocess
import time
import requests

print("Welcome to the ATGames ROM Saver!")

print("Make sure your device is connected!")

input("Press Enter to continue...")

dl = input("Do you have ADB downloaded in this folder? This is important."
           " If you redownload ADB, it may overwrite what you have already"
            " dumped from your system. ")
if dl:
    print("Downloading ADB...")

    time.sleep(1)

    URL = "https://dl.google.com/android/repository/platform-tools-latest-windows.zip"
    r = requests.get(URL, timeout=10)
    r.raise_for_status()

    with zipfile.ZipFile(io.BytesIO(r.content)) as z:
        z.extractall("platform-tools")

    print("ADB extracted to ./platform-tools/")
else:
    print("Not downloading ADB")

input("Make sure there are no other Android devices connected, otherwise this won't work!"
      " Press Enter to continue...")

subprocess.run(r".\platform-tools\platform-tools\adb.exe pull /system", shell=True, check=True)

print("If there were no errors, the ROMs will be in system\\atgames\\Genesis")

print("Also, the APK for the game picker UI is in system\\app")

subprocess.run(r".\platform-tools\platform-tools\adb.exe shell getprop ro.build.version.release",
               shell=True, check=True)

print("That number is what Android version your device runs on. Typically, it's 4.4.4. ")

print("Thank you for using the ATGames ROM Saver!")
