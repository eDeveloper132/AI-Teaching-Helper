@echo off
REM Script to run the EduLoop AI project

echo EduLoop AI - Adaptive Learning Platform
echo =======================================

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed. Please install Python 3.8+.
    pause
    exit /b 1
)

REM Check if required packages are installed
echo Checking required packages...
python -c "import flask, openai, pymongo, pydantic" >nul 2>&1
if errorlevel 1 (
    echo Installing required packages...
    pip install -r requirements.txt
)

REM Check if environment variables are set
if "%OPENAI_API_KEY%"=="" (
    echo ERROR: OPENAI_API_KEY environment variable is not set.
    echo Please set your OpenAI API key:
    echo set OPENAI_API_KEY=your-api-key-here
    echo.
    echo Or create a .env file with your API key.
    pause
    exit /b 1
)

REM Check MongoDB connection
echo Checking MongoDB connection...
python -c "
import os
from pymongo import MongoClient
try:
    uri = os.environ.get('MONGO_URI', 'mongodb://localhost:27017/eduloop')
    client = MongoClient(uri, serverSelectionTimeoutMS=2000)
    client.admin.command('ismaster')
    print('MongoDB connection successful')
except Exception as e:
    print(f'MongoDB connection failed: {e}')
    exit(1)
" >nul 2>&1

if errorlevel 1 (
    echo ERROR: Cannot connect to MongoDB.
    echo Please ensure MongoDB is running and MONGO_URI is correctly set.
    pause
    exit /b 1
)

echo.
echo All requirements satisfied!
echo Starting EduLoop AI application...
echo.

REM Start the application
python run.py
pause