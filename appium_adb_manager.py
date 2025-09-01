from python_installer import check_and_install_python
from appium_client import install_appium_client
from platform_tools_adb import install_adb, start_adb,setup_adb_env
from nodejs_installer import check_and_install_nodejs
from utils import print_status
from install_appium_sever import install_appium_server
def main():
    check_and_install_python()
    check_and_install_nodejs()
    print_status("Starting setup...\n")
    install_appium_client()
    # start_appium()
    install_appium_server()
    adb_exe = install_adb()
    setup_adb_env(adb_exe)  # where adb_exe = full path like C:\platform-tools\adb.exe

    start_adb(adb_exe)
    print_status("\n✅ Appium and ADB are installed and running.")
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
