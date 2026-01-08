import os

class Config:
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
    MONGO_URI = os.environ.get('MONGO_URI') or 'mongodb://localhost:27017/eduloop'
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-for-eduloop-ai'