import os
import urllib.request
import zipfile
import shutil
import subprocess

def install_java(jdk_install_path=r"C:\Java\OpenJDK"):
    # Define the URL for OpenJDK 17 (Adoptium)
    jdk_url = "https://github.com/adoptium/temurin17-binaries/releases/download/jdk-17.0.10+7/OpenJDK17U-jdk_x64_windows_hotspot_17.0.10_7.zip"
    zip_path = os.path.join(jdk_install_path, "jdk.zip")

    # Create install directory if needed
    os.makedirs(jdk_install_path, exist_ok=True)

    print("Downloading OpenJDK...")
    urllib.request.urlretrieve(jdk_url, zip_path)
    print("Extracting JDK...")

    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(jdk_install_path)

    os.remove(zip_path)

    # Find the JDK folder (it contains 'bin', 'lib', etc.)
    extracted_folders = [f for f in os.listdir(jdk_install_path) if f.lower().startswith("jdk")]
    if not extracted_folders:
        raise Exception("JDK extraction failed.")

    jdk_path = os.path.join(jdk_install_path, extracted_folders[0])

    # Set JAVA_HOME and update PATH for current process
    os.environ["JAVA_HOME"] = jdk_path
    os.environ["PATH"] = os.path.join(jdk_path, "bin") + os.pathsep + os.environ["PATH"]

    print(f"JAVA_HOME set to: {jdk_path}")
    print("Java installation and configuration complete.")

    # Verify Java installation
    try:
        output = subprocess.check_output(["java", "-version"], stderr=subprocess.STDOUT, text=True)
        print("Java version:")
        print(output)
    except subprocess.CalledProcessError as e:
        print("Java test failed:", e.output)



