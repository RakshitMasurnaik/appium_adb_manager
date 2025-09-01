import sys 
import os
if hasattr(sys, '_MEIPASS'):
    sys.path.append(sys._MEIPASS)
import tkinter as tk
from tkinter import messagebox
from ttkbootstrap.dialogs import MessageDialog
import ttkbootstrap as tb
import threading
from ttkbootstrap.constants import *
# Import your setup functions
from install_appium_uiautomator import install_appium_uiautomator
from python_installer import check_and_install_python
from appium_client import install_appium_client
from platform_tools_adb import install_adb, start_adb, setup_adb_env
from nodejs_installer import check_and_install_nodejs
from utils import print_status
from install_appium_sever import install_appium_server
from allure_install import install_allure_pytest
from utils import is_admin,request_admin_rights
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import sys
from websocket_client import WebSocketClient
from pathlib import Path
import importlib.util
from install_pandas import install_pandas
import subprocess
from android_tools import run_sdk_installation
from set_android_sdk_home_root import set_android_sdk_env
PYTHON_EXECUTABLE = r"C:\Program Files\Python3115\python.exe"
from install_java_set_jdk_home import install_java

def run_mobile_test_from_downloads():
    try:
        # 0. Ensure Python 3.11.5 is used
        # required_version = (3, 11, 5)
        # if sys.version_info[:3] != required_version:
        #     print(f"❌ Python 3.11.5 is required. You are running: {'.'.join(map(str, sys.version_info[:3]))}")
        #     return

        # 1. Locate test script in Downloads
        downloads_dir = os.path.join(Path.home(), "Downloads")
        test_script = os.path.join(downloads_dir, "test_P11_P360_TC_Mobile_testing_101.py")

        if not os.path.exists(test_script):
            print(f"❌ Test script not found: {test_script}")
            return

        # 2. If running as PyInstaller bundle, add _MEIPASS to sys.path
        if hasattr(sys, '_MEIPASS'):
            sys.path.append(sys._MEIPASS)

        # ✅ 3. Dynamically load the test script inside this environment
        spec = importlib.util.spec_from_file_location("test_module", test_script)
        test_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(test_module)

        # 4. Run the test
        test_class = getattr(test_module, "Test_P11_P360_TC_Mobile_testing_101")()
        test_class.test_P11_P360_TC_Mobile_testing_101()

        print("✅ Test executed successfully.")

    except Exception as e:
        print(f"❌ Error running test: {e}")

class TextRedirector:
    def __init__(self, text_widget, tag="stdout"):
        self.text_widget = text_widget
        self.tag = tag

    def write(self, message):
        self.text_widget.configure(state='normal')
        self.text_widget.insert(tk.END, message, (self.tag,))
        self.text_widget.see(tk.END)
        self.text_widget.configure(state='disabled')

    def flush(self):
        pass  # Needed for compatibility with sys.stdout

class InstallerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Appium Installer")
        self.root.geometry("600x400")

        self.label = tk.Label(root, text="Installation Progress", font=("Arial", 14))
        self.label.pack(pady=10)

        self.progress = ttk.Progressbar(root, length=500, mode="determinate")
        self.progress.pack(pady=10)

        self.log_text = scrolledtext.ScrolledText(root, height=10, state='disabled', wrap='word')
        self.log_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        sys.stdout = TextRedirector(self.log_text, "stdout")
        sys.stderr = TextRedirector(self.log_text, "stderr")

        self.start_button = tk.Button(root, text="Start Installation", command=self.start_installation)
        self.start_button.pack(pady=10)

    def update_status(self, message, step):
        print(f"[INFO] {message}")
        self.progress["value"] = step
        self.root.update_idletasks()

    def run_installation(self):
        try:
            # self.update_status("🔍 Checking Python...", 10)
            # check_and_install_python()

            # self.update_status("🔍 Checking Node.js...", 20)
            # check_and_install_nodejs()

            # self.update_status("📦 Installing Appium client...", 30)
            # install_appium_client()
            
            # self.update_status("📦 Installing Allure Pytest...",50)
            # install_allure_pytest()
            
            # self.update_status("📦 Installing Allure Pytest...",55)
            # install_pandas()

            # self.update_status("📡 Installing Appium server...", 60)
            # install_appium_server()

            # self.update_status("🔌 Installing ADB...", 80)
            # adb_exe = install_adb()
            # setup_adb_env(adb_exe)

            # self.update_status("🚀 Starting ADB...", 90)
            # start_adb(adb_exe)
            
            # self.update_status("Appium Uiautomator installing",92)
            # install_appium_uiautomator()
            
            self.update_status("Install java and set java home",91)
            install_java()

            # self.update_status("Install sdkmanager and sdk tools",93)
            # run_sdk_installation()
            # self.update_status(" Setting Android Home and sdk path",94)
            # set_android_sdk_env()

            # self.update_status("Script execution...",95)
            # run_mobile_test_from_downloads()

            self.update_status("✅ Installation complete!", 100)
            self.root.after(100, self.add_websocket_button)
        except Exception as e:
            print(f"[ERROR] {e}")
            self.update_status(f"❌ Error: {e}", self.progress["value"])
        finally:
            self.start_button.pack_forget()

    def start_installation(self):
        self.start_button.config(state=tk.DISABLED)
        threading.Thread(target=self.run_installation).start()
    
    def add_websocket_button(self):
        self.ws_button = tk.Button(self.root, text="Start WebSocket Connection", command=self.start_websocket)
        self.ws_button.pack(pady=5)

    def start_websocket(self):
        uri = "ws://localhost:8000/ws"  # Change to your FastAPI WebSocket URL
        self.ws_client = WebSocketClient(uri, logger=lambda msg: print(f"{msg}"))
        self.ws_client.start()


def show_admin_dialog(root):
    root.withdraw()
    response = messagebox.askokcancel(
        title="Administrator Privileges Required",
        message="This installer requires administrative privileges.\n\nClick OK to restart with admin rights."
    )
    # response = dialog.show()
    print(response)
    if response :
        # app.destroy()
        request_admin_rights()
    else:
        # app.destroy()
        sys.exit(0)

# Launch the GUI
if __name__ == "__main__":
    
    
    print("going into if conditio")
    
    if not is_admin():
        app=tb.Window(themename="superhero")
        
        app.after(100, lambda: show_admin_dialog(app))
        print("after dialog")
        app.mainloop()
        #app.destroy()
    
    root = tk.Tk() 
    root.deiconify() 
    app2 = InstallerGUI(root)
    root.mainloop()