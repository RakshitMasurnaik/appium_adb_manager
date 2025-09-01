import os
import winreg
import ctypes

def set_android_sdk_env_permanently(user=True):
    scope = "User" if user else "System"
    try:
        key = winreg.HKEY_CURRENT_USER if user else winreg.HKEY_LOCAL_MACHINE
        subkey = r'Environment'
        with winreg.OpenKey(key, subkey, 0, winreg.KEY_SET_VALUE) as env_key:
            winreg.SetValueEx(env_key, 'ANDROID_SDK_ROOT', 0, winreg.REG_SZ, sdk_path)
        print(f"ANDROID_SDK_ROOT set permanently in {scope} environment variables: {sdk_path}")

        # Notify the system about the environment variable change
        HWND_BROADCAST = 0xFFFF
        WM_SETTINGCHANGE = 0x001A
        SMTO_ABORTIFHUNG = 0x0002
        result = ctypes.windll.user32.SendMessageTimeoutW(
            HWND_BROADCAST,
            WM_SETTINGCHANGE,
            0,
            "Environment",
            SMTO_ABORTIFHUNG,
            5000,
            None
        )
        return True
    except Exception as e:
        print(f"Failed to set environment variable: {e}")
        return False

# Example usage:
sdk_path = r"C:\Program Files\Android\Sdk"
set_android_sdk_env_permanently()
