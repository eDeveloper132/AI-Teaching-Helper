# Setup script for EduLoop AI

import os
import sys
import subprocess

def check_mongodb():
    """Check if MongoDB is running"""
    try:
        # Try to connect to MongoDB
        from pymongo import MongoClient
        client = MongoClient('localhost', 27017, serverSelectionTimeoutMS=2000)
        client.admin.command('ismaster')
        print("✓ MongoDB is running")
        return True
    except Exception as e:
        print(f"✗ MongoDB is not running: {e}")
        return False

def check_openai_key():
    """Check if OpenAI API key is set"""
    api_key = os.environ.get('OPENAI_API_KEY')
    if api_key:
        print("✓ OpenAI API key is set")
        return True
    else:
        print("✗ OpenAI API key is not set")
        return False

def install_requirements():
    """Install required packages"""
    print("Installing required packages...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    print("✓ Required packages installed")

def setup_environment():
    """Setup the environment for running the actual project"""
    print("Setting up EduLoop AI environment...", flush=True)

    # Install requirements
    install_requirements()

    # Check MongoDB
    mongodb_ok = check_mongodb()

    # Check OpenAI key
    openai_ok = check_openai_key()

    print("\nSetup Summary:", flush=True)
    print(f"- MongoDB: {'✓' if mongodb_ok else '✗ (Required)'}", flush=True)
    print(f"- OpenAI API Key: {'✓' if openai_ok else '✗ (Required)'}", flush=True)

    if not mongodb_ok:
        print("\nTo run the actual project, you need to:", flush=True)
        print("1. Install MongoDB Community Server or use MongoDB Atlas", flush=True)
        print("2. Start the MongoDB service", flush=True)

    if not openai_ok:
        print("\nTo run the actual project, you need to:", flush=True)
        print("1. Get an OpenAI API key from https://platform.openai.com/", flush=True)
        print("2. Set the OPENAI_API_KEY environment variable", flush=True)

    if mongodb_ok and openai_ok:
        print("\n✓ Environment is ready to run the actual project!", flush=True)
        print("Run: python run.py", flush=True)
    else:
        print("\n⚠️  Environment is not fully configured for the actual project.", flush=True)
        print("Consider using the mock version: python mock_run.py", flush=True)

if __name__ == "__main__":
    setup_environment()