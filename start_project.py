import sys
import subprocess
import os

REQUIRED_PACKAGES = [
    "flask",
    "flask-login",
    "flask-pymongo",
    "pymongo",
    "openai",
    "pydantic",
    "mongomock",
    "requests",
    "dnspython"
]

def install_missing():
    print("Checking/Installing dependencies...")
    for package in REQUIRED_PACKAGES:
        try:
            # Check if package is available
            # Some packages have different import names (e.g., flask-login -> flask_login)
            import_name = package.replace("-", "_")
            __import__(import_name)
            print(f"   [OK] {package}")
        except ImportError:
            print(f"   [INSTALLING] {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])

def run_app():
    print("\nStarting EduLoop AI in Local Mode...")
    # Set the command to run the local server
    # We use run_local.py which uses mongomock
    cmd = [sys.executable, "run_local.py"]
    
    # Pass through environment variables (Atlas URI if set, but run_local uses mock)
    env = os.environ.copy()
    
    subprocess.run(cmd, env=env)

if __name__ == "__main__":
    try:
        install_missing()
        run_app()
    except Exception as e:
        print(f"\n[ERROR] Failed to start project: {e}")
        input("Press Enter to exit...")
