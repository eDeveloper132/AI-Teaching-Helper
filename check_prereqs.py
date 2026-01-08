import os
import sys
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

def check_requirements():
    missing = []

    # Check OpenAI Key
    api_key = os.environ.get('OPENAI_API_KEY')
    if not api_key:
        print("[MISSING] OPENAI_API_KEY environment variable is not set.")
        missing.append("OPENAI_API_KEY")
    else:
        print("[OK] OPENAI_API_KEY is set.")

    # Check MongoDB
    mongo_uri = os.environ.get('MONGO_URI', 'mongodb://localhost:27017/eduloop')
    print(f"Checking MongoDB connection at: {mongo_uri}")
    try:
        client = MongoClient(mongo_uri, serverSelectionTimeoutMS=2000)
        # The ismaster command is cheap and does not require auth.
        client.admin.command('ismaster')
        print("[OK] MongoDB connection successful.")
    except ConnectionFailure:
        print("[FAIL] Could not connect to MongoDB.")
        missing.append("MongoDB Connection")
    except Exception as e:
        print(f"[FAIL] MongoDB Error: {e}")
        missing.append("MongoDB Connection")

    if missing:
        print(f"Missing requirements: {missing}")
        sys.exit(1)
    else:
        print("All requirements satisfied.")

    sys.exit(0)

if __name__ == "__main__":
    check_requirements()
