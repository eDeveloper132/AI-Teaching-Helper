import os
import sys
import subprocess
import time
import socket

def kill_port_5000():
    print("Cleaning up old processes on port 5000...")
    try:
        # Windows command to find and kill process on port 5000
        output = subprocess.check_output('netstat -ano | findstr :5000', shell=True).decode()
        for line in output.splitlines():
            if 'LISTENING' in line:
                pid = line.strip().split()[-1]
                print(f"   Stopping process {pid}...")
                subprocess.run(f'taskkill /F /PID {pid}', shell=True, capture_output=True)
    except Exception:
        print("   Port 5000 is already clear.")

def check_env():
    print("\nChecking environment...")
    api_key = os.environ.get('OPENAI_API_KEY')
    if not api_key:
        print("   [WARNING] OPENAI_API_KEY is not set. AI features will fail.")
    else:
        print("   [OK] OPENAI_API_KEY found.")

def run_actual():
    print("\nStarting EDU-LOOP AI (Actual Mode)...")
    
    # We will use the provided Atlas URI
    atlas_uri = "mongodb+srv://ilyas:0336Ilyas111@clusterbidm.dabqxpp.mongodb.net/eduloop?appName=ClusterBidm"
    
    # Set environment variables for this process
    env = os.environ.copy()
    env['MONGO_URI'] = atlas_uri
    
    print("="*50)
    print("RUNNING WITH ACTUAL MONGODB ATLAS")
    print("="*50)
    
    # Start the actual run.py
    try:
        subprocess.run([sys.executable, "run.py"], env=env)
    except KeyboardInterrupt:
        print("\nShutting down...")

if __name__ == "__main__":
    kill_port_5000()
    check_env()
    run_actual()
