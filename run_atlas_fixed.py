import os
import sys
import subprocess
import time

def kill_port_5000():
    try:
        output = subprocess.check_output('netstat -ano | findstr :5000', shell=True).decode()
        for line in output.splitlines():
            if 'LISTENING' in line:
                pid = line.strip().split()[-1]
                if int(pid) != os.getpid():
                    print(f"   Killing process {pid} on port 5000...")
                    subprocess.run(f'taskkill /F /PID {pid}', shell=True, capture_output=True)
    except:
        pass

def run():
    nodes = [
        "ac-dz8fbrl-shard-00-00.dabqxpp.mongodb.net:27017",
        "ac-dz8fbrl-shard-00-01.dabqxpp.mongodb.net:27017",
        "ac-dz8fbrl-shard-00-02.dabqxpp.mongodb.net:27017"
    ]
    
    user = "ilyas"
    passw = "0336Ilyas111"
    node_str = ",".join(nodes)
    robust_uri = f"mongodb://{user}:{passw}@{node_str}/eduloop?ssl=true&authSource=admin&retryWrites=true&w=majority"
    
    print("\n" + "="*60)
    print("STARTING EDU-LOOP AI (DNS BYPASS MODE)")
    print("="*60)

    kill_port_5000()

    env = os.environ.copy()
    env['MONGO_URI'] = robust_uri
    
    # We'll import and run directly to avoid subprocess issues
    from app import create_app
    
    class Config:
        MONGO_URI = robust_uri
        OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
        SECRET_KEY = "dev-secret"
        DEBUG = True

    try:
        app = create_app(Config)
        app.run(debug=True, port=5000, use_reloader=False)
    except Exception as e:
        print(f"ERROR: {e}")

if __name__ == "__main__":
    run()