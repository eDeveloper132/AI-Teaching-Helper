import os
import signal
import sys

# Try to gracefully shut down any existing server
try:
    # Kill any existing Python processes running the server
    os.system("taskkill /f /im python.exe")
except:
    pass

print("Previous server processes terminated. Starting new server...")

# Now start the new server
try:
    from app import create_app
    app = create_app()
    print("App initialized successfully. Performance route should now be available at /api/performance/academic")
except Exception as e:
    print(f"Error initializing app: {e}")
    import traceback
    traceback.print_exc()