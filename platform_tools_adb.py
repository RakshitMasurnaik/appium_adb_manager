import os, requests, zipfile, shutil, subprocess
from utils import print_status, is_port_open, kill_process_on_port, add_to_system_path,add_to_user_path

ANDROID_BASE_PATH = r"C:\Program Files\Android\sdk"
ADB_INSTALL_PATH = os.path.join(ANDROID_BASE_PATH, "platform-tools")
ADB_PORT = 5037

def install_adb():
    adb_exe = os.path.join(ADB_INSTALL_PATH, "adb.exe")
    if os.path.exists(adb_exe):
        print_status("ADB already installed.")
        return adb_exe

    print_status("Downloading ADB...")
    url = "https://dl.google.com/android/repository/platform-tools-latest-windows.zip"
    zip_path = os.path.join(os.environ["TEMP"], "platform-tools.zip")

    r = requests.get(url, stream=True)
    with open(zip_path, 'wb') as f:
        for chunk in r.iter_content(8192):
            if chunk:
                f.write(chunk)

    temp_extract_dir = os.path.join(os.environ["TEMP"], "platform-tools-temp")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(temp_extract_dir)

    os.makedirs(ANDROID_BASE_PATH, exist_ok=True)
    if os.path.exists(ADB_INSTALL_PATH):
        shutil.rmtree(ADB_INSTALL_PATH)

    shutil.move(os.path.join(temp_extract_dir, "platform-tools"), ADB_INSTALL_PATH)
    shutil.rmtree(temp_extract_dir)
    os.remove(zip_path)

    add_to_system_path(ADB_INSTALL_PATH)
    print_status("ADB installed.")
    return adb_exe

def start_adb(adb_path):
    if is_port_open(ADB_PORT):
        kill_process_on_port(ADB_PORT)
    print_status("Starting ADB server...")
    subprocess.run([adb_path, "start-server"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
def setup_adb_env(adb_path):
    adb_dir = os.path.dirname(adb_path)
    add_to_system_path(adb_dir)
    add_to_user_path(adb_dir)
    print_status("adb added to env \n"+adb_dir)