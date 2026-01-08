import mongomock
from unittest.mock import patch
from flask_pymongo import PyMongo

# 1. Patch PyMongo to use mongomock
# This ensures that when the app calls mongo.init_app(app), it gets a mock connection
original_init = PyMongo.init_app

def patched_init(self, app, uri=None, *args, **kwargs):
    print("   [INFO] Using Local Mock Database (High Fidelity)")
    # Initialize with a fake client
    self.cx = mongomock.MongoClient()
    self.db = self.cx.get_database('eduloop')
    return None # flask_pymongo init_app returns None

with patch('flask_pymongo.PyMongo.init_app', patched_init):
    from app import create_app
    
    class LocalConfig:
        OPENAI_API_KEY = "sk-..." # Will prompt or use env
        import os
        OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
        MONGO_URI = "mongodb://localhost:27017/eduloop" # Fake URI
        SECRET_KEY = "local-secret"
        DEBUG = True

    app = create_app(LocalConfig)

if __name__ == "__main__":
    print("\n" + "="*50)
    print("EduLoop AI - Local Actual Mode")
    print("="*50)
    print(" - Database: Local RAM (No connection required)")
    print(" - App Logic: ACTUAL (Auth + Learning enabled)")
    print(" - API Key: " + ("FOUND" if LocalConfig.OPENAI_API_KEY else "MISSING"))
    print("="*50 + "\n")
    app.run(debug=True, port=5000)
