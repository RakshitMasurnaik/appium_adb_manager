import ctypes
import psutil
import socket
import winreg
import sys
import os
from tkinter import messagebox
def print_status(msg):
    print(f"[INFO] {msg}")

def kill_process_on_port(port):
    for proc in psutil.process_iter(['pid', 'name']):
        try:
            for conn in proc.connections(kind='inet'):
                if conn.laddr.port == port:
                    print(f"[INFO] Killing process {proc.info['name']} (PID {proc.info['pid']}) on port {port}")
                    proc.kill()
                    break
        except (psutil.AccessDenied, psutil.NoSuchProcess):
            continue
def is_port_open(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(('localhost', port)) == 0

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def run_as_admin():
    if is_admin():
        return True  # Already admin
    # Relaunch the script with admin rights
    params = " ".join([f'"{arg}"' for arg in sys.argv])
    try:
        ctypes.windll.shell32.ShellExecuteW(
            None, "runas", sys.executable, params, None, 1
        )
        sys.exit(0)
    except Exception as e:
        print(f"[ERROR] Failed to elevate to admin: {e}")
        sys.exit(1)

def add_to_system_path(path_to_add):
    if not is_admin():
        print_status("Elevation required to modify system PATH. Relaunching as admin...")
        run_as_admin()

    try:
        with winreg.ConnectRegistry(None, winreg.HKEY_LOCAL_MACHINE) as hkey:
            with winreg.OpenKey(hkey, r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment", 0, winreg.KEY_ALL_ACCESS) as env_key:
                value, regtype = winreg.QueryValueEx(env_key, "Path")
                paths = value.split(";")
                if path_to_add not in paths:
                    paths.append(path_to_add)
                    new_path = ";".join(paths)
                    winreg.SetValueEx(env_key, "Path", 0, regtype, new_path)
                    print_status(f"✅ Added to system PATH: {path_to_add}")
    except Exception as e:
        print(f"[ERROR] Failed to add to system PATH: {e}")
        sys.exit(1)

def add_to_user_path(path):
    import winreg

    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Environment', 0, winreg.KEY_READ | winreg.KEY_WRITE) as key:
            current_path, _ = winreg.QueryValueEx(key, "Path")
            paths = current_path.split(';') if current_path else []
            if path in paths:
                paths.remove(path)  # remove if already exists to avoid duplicates
            paths.insert(0, path)  # <== Prepend new path
            winreg.SetValueEx(key, "Path", 0, winreg.REG_EXPAND_SZ, ';'.join(paths))
            print_status(f"Prepended to user PATH: {path}")
    except Exception as e:
        print(f"[ERROR] Failed to update user PATH: {e}")

def request_admin_rights():
    script = os.path.abspath(sys.argv[0])
    params = " ".join([f'"{arg}"' for arg in sys.argv[1:]])
    try:
        ctypes.windll.shell32.ShellExecuteW(
            None, "runas", sys.executable, f'"{script}" {params}', None, 1
        )
    except Exception as e:
        messagebox.showerror("Admin Access Required", f"Failed to gain admin rights: {e}")
    sys.exit(0)