import os
print("Checking environment...")

# Check if OpenAI API key is set
api_key = os.environ.get('OPENAI_API_KEY')
if api_key:
    print("OpenAI API key is set")
else:
    print("OpenAI API key is NOT set")

# Try to import required packages
try:
    import flask
    print("Flask is installed")
except ImportError:
    print("Flask is NOT installed")

try:
    import openai
    print("OpenAI is installed")
except ImportError:
    print("OpenAI is NOT installed")

try:
    import pymongo
    print("PyMongo is installed")
except ImportError:
    print("PyMongo is NOT installed")

# Try to connect to MongoDB
try:
    from pymongo import MongoClient
    client = MongoClient('localhost', 27017, serverSelectionTimeoutMS=2000)
    client.admin.command('ismaster')
    print("MongoDB is running")
except Exception as e:
    print(f"MongoDB is NOT running: {e}")