import subprocess
import time
from utils import print_status, is_port_open, kill_process_on_port
import os
# APPIUM_PORT = 4723
PYTHON_VERSION_REQUIRED = "3.11.5"
PYTHON_INSTALL_PATH = rf"C:\Program Files\Python{PYTHON_VERSION_REQUIRED.replace('.', '')}"

def install_allure_pytest():
    target_python = os.path.join(PYTHON_INSTALL_PATH, "python.exe")
    target_pip = os.path.join(PYTHON_INSTALL_PATH, "Scripts", "pip.exe")

    if not os.path.exists(target_pip):
        print_status("pip not found for Python 3.11.5. Trying to ensure pip is available...")
        subprocess.check_call([target_python, "-m", "ensurepip"])
        subprocess.check_call([target_python, "-m", "pip", "install", "--upgrade", "pip"])

    try:
        print_status("Installing Appium in Python 3.11.5 environment...")
        subprocess.check_call([target_pip, "install", "--upgrade", "allure-pytest"])
        print_status("Appium installed for Python 3.11.5.")
    except Exception as e:
        print(f"[ERROR] Failed to install allure pytest: {e}")
        exit(1)

# def start_appium():
#     if is_port_open(APPIUM_PORT):
#         kill_process_on_port(APPIUM_PORT)
#     print_status("Starting Appium server...")
#     try:
#         subprocess.Popen(["cmd", "/c", f"start appium -p {APPIUM_PORT}"], shell=True)
#     except Exception as e:
#         print("\n",e)

#     time.sleep(3)
