import os
import platform
import zipfile
import requests
from io import BytesIO
import winreg

def install_allure_cli():
    system = platform.system()
    allure_version = "2.27.0"

    if system != "Windows":
        print("❌ This version of the script is only for Windows.")
        return

    download_url = f"https://github.com/allure-framework/allure2/releases/download/{allure_version}/allure-{allure_version}.zip"
    print(f"📦 Downloading Allure CLI for Windows...")

    response = requests.get(download_url)
    if response.status_code != 200:
        print("❌ Failed to download Allure CLI.")
        return

    # Target path in AppData\Local
    local_appdata = os.environ.get("LOCALAPPDATA")  # Usually C:\Users\<user>\AppData\Local
    target_root = os.path.join(local_appdata, "Allure")
    target_path = os.path.join(target_root, f"allure-{allure_version}")
    bin_path = os.path.join(target_path, "bin")

    # Clean if already exists
    if os.path.exists(target_path):
        import shutil
        shutil.rmtree(target_path)

    with zipfile.ZipFile(BytesIO(response.content)) as zip_ref:
        zip_ref.extractall(target_root)

    # Add to current session PATH
    os.environ["PATH"] += os.pathsep + bin_path

    # Add to permanent PATH
    print("🛠 Adding Allure to system PATH...")
    add_to_windows_path(bin_path)

    print(f"\n✅ Allure CLI installed in:\n   {bin_path}")
    print(f"🧪 You can test it in a new terminal: allure --version")

def add_to_windows_path(new_path):
    try:
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Environment",
            0,
            winreg.KEY_ALL_ACCESS
        )
        try:
            current_path, _ = winreg.QueryValueEx(key, "Path")
        except FileNotFoundError:
            current_path = ""

        if new_path not in current_path:
            new_path_value = current_path + ";" + new_path if current_path else new_path
            winreg.SetValueEx(key, "Path", 0, winreg.REG_EXPAND_SZ, new_path_value)
            print("✅ PATH updated in Windows registry.")
            print("🔁 Please restart your terminal or sign out and sign back in for changes to take effect.")
        else:
            print("ℹ️ Allure path is already in PATH.")

        winreg.CloseKey(key)
    except Exception as e:
        print("❌ Failed to update Windows PATH:", e)

# Run it
install_allure_cli()
