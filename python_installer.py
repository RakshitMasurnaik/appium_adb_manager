import os, sys, subprocess, shutil, requests
from utils import print_status, add_to_system_path


# Only use this on Windows to suppress terminal windows
CREATE_NO_WINDOW = subprocess.CREATE_NO_WINDOW

PYTHON_VERSION_REQUIRED = "3.11.5"
PYTHON_INSTALLER_URL = f"https://www.python.org/ftp/python/{PYTHON_VERSION_REQUIRED}/python-{PYTHON_VERSION_REQUIRED}-amd64.exe"
PYTHON_INSTALL_PATH = rf"C:\Program Files\Python{PYTHON_VERSION_REQUIRED.replace('.', '')}"

def check_and_install_python():
    def get_python_version(path):
        try:
            output = subprocess.check_output([path, '--version'], stderr=subprocess.STDOUT, text=True,creationflags=CREATE_NO_WINDOW).strip()
            return output.replace("Python ", "")
        except Exception:
            return None

    target_python = os.path.join(PYTHON_INSTALL_PATH, "python.exe")

    if os.path.exists(target_python) and get_python_version(target_python) == PYTHON_VERSION_REQUIRED:
        print_status(f"Python {PYTHON_VERSION_REQUIRED} already installed.")
        # Removed relaunch block
        return

    print_status(f"Downloading Python {PYTHON_VERSION_REQUIRED} installer...")
    installer_path = os.path.join(os.environ["TEMP"], "python_installer.exe")
    with requests.get(PYTHON_INSTALLER_URL, stream=True) as r:
        with open(installer_path, 'wb') as f:
            shutil.copyfileobj(r.raw, f)

    print_status("Installing Python silently...")
    result = subprocess.run([
        installer_path, "/quiet", "InstallAllUsers=0",
        f"TargetDir={PYTHON_INSTALL_PATH}", "PrependPath=0"
    ], capture_output=True, text=True,creationflags=CREATE_NO_WINDOW)

    os.remove(installer_path)

    if not os.path.exists(target_python):
        print(f"[ERROR] Python not found at {target_python}")
        sys.exit(1)

    add_to_system_path(PYTHON_INSTALL_PATH)

    print_status(f"Python {PYTHON_VERSION_REQUIRED} installed at {PYTHON_INSTALL_PATH}. Please restart the script manually using the new Python if needed.")
    # Removed automatic relaunch
    return