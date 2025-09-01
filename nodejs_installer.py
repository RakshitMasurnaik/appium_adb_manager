import os, sys, subprocess, shutil, requests, tempfile, zipfile
from utils import print_status, add_to_user_path, add_to_system_path

NODEJS_BASE_URL = "https://nodejs.org/dist"
NODEJS_INSTALL_ROOT = os.path.join(os.environ["LOCALAPPDATA"], "Programs")

def get_latest_node_version():
    try:
        response = requests.get(f"{NODEJS_BASE_URL}/index.json")
        response.raise_for_status()
        latest_version = response.json()[0]["version"].lstrip('v')  # example: "20.11.1"
        return latest_version
    except Exception as e:
        print(f"[ERROR] Failed to get latest Node.js version: {e}")
        sys.exit(1)

def get_node_version():
    try:
        output = subprocess.check_output(["node", "--version"], stderr=subprocess.STDOUT, text=True).strip()
        return output.lstrip('v')
    except Exception:
        return None

import os
import subprocess

def get_npm_version():
    try:
        # Manually add Node.js path in case it's not yet in the PATH
        nodejs_dir = os.path.join(os.environ["LOCALAPPDATA"], "Programs", "node-v24.0.1-win-x64")
        npm_path = os.path.join(nodejs_dir, "npm.cmd")  # npm.cmd is what Windows uses
        if os.path.exists(npm_path):
            os.environ["PATH"] = nodejs_dir + os.pathsep + os.environ["PATH"]
        print(npm_path)
        output = subprocess.check_output(["npm", "--version"], stderr=subprocess.STDOUT, text=True).strip()
        return output
    except Exception:
        return None


def check_and_install_nodejs():
    current_version = get_node_version()
    latest_version = get_latest_node_version()
    install_dir = os.path.join(NODEJS_INSTALL_ROOT, f"node-v{latest_version}-win-x64")
    

    if current_version == latest_version:
        print_status(f"Node.js {latest_version} already installed.")
        return

    zip_url = f"{NODEJS_BASE_URL}/v{latest_version}/node-v{latest_version}-win-x64.zip"
    zip_path = os.path.join(tempfile.gettempdir(), "nodejs.zip")

    print_status(f"Downloading Node.js v{latest_version} ZIP archive...")
    try:
        with requests.get(zip_url, stream=True) as r:
            r.raise_for_status()
            with open(zip_path, 'wb') as f:
                shutil.copyfileobj(r.raw, f)
    except Exception as e:
        print(f"[ERROR] Failed to download Node.js ZIP: {e}")
        sys.exit(1)

    print_status(f"Extracting Node.js to {install_dir}...")
    if os.path.exists(install_dir):
        shutil.rmtree(install_dir)

    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(os.path.dirname(install_dir))

    os.remove(zip_path)

    node_exe = os.path.join(install_dir, "node.exe")
    npm_cmd = os.path.join(install_dir, "npm.cmd")

    if not os.path.exists(node_exe) or not os.path.exists(npm_cmd):
        print(f"[ERROR] Node.js or npm not found in extracted folder: {install_dir}")
        sys.exit(1)

    # Add node and npm directory to PATH
    add_to_user_path(install_dir)
    add_to_system_path(install_dir)

    print_status(f"Node.js {latest_version} installed successfully.")
