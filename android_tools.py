import os
import subprocess
import platform
import re
import sys
import urllib.request
import zipfile
import shutil

def run_sdk_installation():
    def find_sdkmanager(sdk_root_path):
        possible_paths = [
            os.path.join(sdk_root_path, 'cmdline-tools', 'latest', 'bin', 'sdkmanager'),
            os.path.join(sdk_root_path, 'tools', 'bin', 'sdkmanager'),
        ]
        for path in possible_paths:
            if platform.system() == 'Windows':
                path += '.bat'
            if os.path.isfile(path):
                return path
        return None

    def download_and_install_cmdline_tools(sdk_root_path):
        print("sdkmanager not found. Downloading Command Line Tools...")

        # URLs for the latest Command Line Tools from Google (adjust if needed)
        urls = {
            'Windows': 'https://dl.google.com/android/repository/commandlinetools-win-9477386_latest.zip',
            'Darwin':  'https://dl.google.com/android/repository/commandlinetools-mac-9477386_latest.zip',
            'Linux':   'https://dl.google.com/android/repository/commandlinetools-linux-9477386_latest.zip',
        }

        system = platform.system()
        url = urls.get(system)
        if not url:
            print(f"Unsupported OS for automatic download: {system}")
            return False

        zip_path = os.path.join(sdk_root_path, 'cmdline-tools.zip')

        try:
            print(f"Downloading from {url} ...")
            urllib.request.urlretrieve(url, zip_path)
            print("Download complete.")

            # Extract zip
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                # Extract into a temp folder first (because zip content root folder is 'cmdline-tools')
                temp_extract_path = os.path.join(sdk_root_path, 'cmdline-tools-temp')
                if os.path.exists(temp_extract_path):
                    shutil.rmtree(temp_extract_path)
                zip_ref.extractall(temp_extract_path)

            # Move extracted content to cmdline-tools/latest
            final_path = os.path.join(sdk_root_path, 'cmdline-tools', 'latest')

            # Remove old 'latest' folder if exists
            if os.path.exists(final_path):
                shutil.rmtree(final_path)

            # The zip usually contains a folder named 'cmdline-tools' inside temp_extract_path, move its contents
            extracted_inner_path = os.path.join(temp_extract_path, 'cmdline-tools')
            shutil.move(extracted_inner_path, final_path)

            # Clean up temp files
            os.remove(zip_path)
            shutil.rmtree(temp_extract_path)

            print(f"Command Line Tools installed at {final_path}")
            return True

        except Exception as e:
            print(f"Failed to download or extract Command Line Tools: {e}")
            return False

    def get_latest_versions(sdk_root_path):
        sdkmanager_path = find_sdkmanager(sdk_root_path)
        if not sdkmanager_path:
            print("sdkmanager not found.")
            return None, None

        try:
            result = subprocess.run([sdkmanager_path, '--list'], capture_output=True, text=True, check=True)
            output = result.stdout
        except subprocess.CalledProcessError as e:
            print("Failed to run sdkmanager --list:", e)
            return None, None

        build_tools_versions = re.findall(r'build-tools;(\d+\.\d+\.\d+)', output)
        platforms_versions = re.findall(r'platforms;android-(\d+)', output)

        latest_build_tools = None
        latest_platform = None

        if build_tools_versions:
            build_tools_versions.sort(key=lambda s: list(map(int, s.split('.'))))
            latest_build_tools = build_tools_versions[-1]

        if platforms_versions:
            platforms_versions = list(map(int, platforms_versions))
            latest_platform = max(platforms_versions)

        return latest_build_tools, latest_platform

    def install_sdk_component(sdk_root_path, component_name):
        sdkmanager_path = find_sdkmanager(sdk_root_path)
        if not sdkmanager_path:
            print("sdkmanager not found.")
            return False

        try:
            cmd = [sdkmanager_path, component_name, '--sdk_root=' + sdk_root_path]
            print(f"Running command: {' '.join(cmd)}")
            subprocess.run(cmd, check=True)
            print(f"Successfully installed {component_name}")
            return True
        except subprocess.CalledProcessError as e:
            print(f"Failed to install {component_name}: {e}")
            return False

    # Change this to your SDK root folder
    sdk_root = r"C:\Program Files\Android\Sdk"
    def accept_licenses(sdk_root_path):
        sdkmanager_path = find_sdkmanager(sdk_root_path)
        if not sdkmanager_path:
            print("sdkmanager not found.")
            return False

        try:
            print("Accepting all SDK licenses...")
            process = subprocess.Popen(
                [sdkmanager_path, '--licenses', f'--sdk_root={sdk_root_path}'],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            stdout, stderr = process.communicate(input='y\ny\ny\ny\ny\n')
            print(stdout)
            if process.returncode == 0:
                print("All licenses accepted.")
                return True
            else:
                print("Some licenses may not have been accepted.")
                print(stderr)
                return False
        except Exception as e:
            print(f"Error accepting licenses: {e}")
            return False

    # Check if sdkmanager exists, if not, download & install command line tools
    if not find_sdkmanager(sdk_root):
        success = download_and_install_cmdline_tools(sdk_root)
        if not success:
            print("Could not install Command Line Tools. Exiting.")
            return

    accept_licenses(sdk_root)
    latest_build_tools, latest_platform = get_latest_versions(sdk_root)

    if latest_build_tools and latest_platform:
        print(f"Latest build-tools: {latest_build_tools}")
        print(f"Latest platform: android-{latest_platform}")

        components_to_install = [
            'platform-tools',
            f'build-tools;{latest_build_tools}',
            f'platforms;android-{latest_platform}',
        ]

        for comp in components_to_install:
            install_sdk_component(sdk_root, comp)
            
    else:
        print("Could not find latest build-tools or platform versions.")


