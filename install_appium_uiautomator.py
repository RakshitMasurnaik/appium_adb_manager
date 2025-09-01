
import os
import subprocess
from nodejs_installer import get_npm_version
from utils import print_status


def install_appium_uiautomator():
    try:
        nodejs_dir = os.path.join(os.environ["LOCALAPPDATA"], "programs", "node-v24.1.0-win-x64")
        npm_cmd = os.path.join(nodejs_dir, "npm.cmd")

        if os.path.exists(npm_cmd):
            print(npm_cmd)  # optional debug
            print_status("Installing Appium uiautomator globally via npm...")
            subprocess.check_call(['cmd.exe', '/c',"appium", "driver", "install", "uiautomator2"])
            print_status("Appium uiautomator installed globally.")
        else:
            print(f"[ERROR] npm not found at expected path: {npm_cmd}")
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Failed to install Appium uiautomator via npm: {e}")
        exit(1)