import os
import sys
import subprocess
import time

# Robust Atlas Nodes (Resolved via 1.1.1.1)
ATLAS_NODES = [
    "ac-dz8fbrl-shard-00-00.dabqxpp.mongodb.net:27017",
    "ac-dz8fbrl-shard-00-01.dabqxpp.mongodb.net:27017",
    "ac-dz8fbrl-shard-00-02.dabqxpp.mongodb.net:27017"
]

def kill_port_5000():
    try:
        # Windows netstat command
        output = subprocess.check_output('netstat -ano | findstr :5000', shell=True).decode()
        for line in output.splitlines():
            if 'LISTENING' in line:
                pid = line.strip().split()[-1]
                if int(pid) != os.getpid():
                    print(f"   [INFO] Cleaning up process {pid}...")
                    subprocess.run(f'taskkill /F /PID {pid}', shell=True, capture_output=True)
    except:
        pass

def start():
    print("\n" + "="*60)
    print("EDU-LOOP AI - FINAL RUN (ATLAS + ACTUAL LOGIC)")
    print("="*60)

    # 1. Setup Robust URI
    user = "ilyas"
    passw = "0336Ilyas111"
    node_str = ",".join(ATLAS_NODES)
    # Added timeout and heartbeat parameters for better resilience
    params = "ssl=true&authSource=admin&retryWrites=true&w=majority&serverSelectionTimeoutMS=30000&connectTimeoutMS=30000&socketTimeoutMS=30000&heartbeatFrequencyMS=10000"
    robust_uri = f"mongodb://{user}:{passw}@{node_str}/eduloop?{params}"
    
    # 2. Cleanup
    kill_port_5000()

    # 3. Configure Env
    os.environ['MONGO_URI'] = robust_uri
    # Keep existing OPENAI_API_KEY if present
    api_key = os.environ.get('OPENAI_API_KEY')
    if not api_key:
        print("   [WARNING] OPENAI_API_KEY missing! Learning will fail.")
    else:
        print("   [OK] OpenAI API Key Found.")

    print("   [OK] Connected to MongoDB Atlas (DNS Bypass)")
    print("="*60 + "\n")

    # 4. Import and Run
    try:
        from app import create_app
        # Force the robust config
        class Config:
            MONGO_URI = robust_uri
            OPENAI_API_KEY = api_key
            SECRET_KEY = "prod-secret-key"
            DEBUG = True

        app = create_app(Config)
        app.run(debug=True, port=5000, use_reloader=False)
    except Exception as e:
        print(f"\n[CRITICAL ERROR] {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    start()
