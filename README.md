# EduLoop AI - Adaptive Learning Platform

EduLoop AI is an AI-powered educational platform that provides adaptive learning experiences using OpenAI's GPT models. The system implements a complete learning loop that includes teaching, testing, analysis, and remedial re-teaching based on user performance.

## Project Overview

### Core Architecture
- **Backend**: Flask web application with MongoDB for data persistence
- **AI Integration**: OpenAI GPT-4o model for generating explanations, quizzes, and remedial content
- **Database**: MongoDB for storing learning sessions, quizzes, and user submissions
- **Validation**: Pydantic for data validation and type safety

### Key Features
1. **Adaptive Teaching**: AI generates topic explanations with different teaching styles (Analogy, Simplified, Socratic, Direct)
2. **Intelligent Quizzing**: Creates 3-question quizzes with configurable difficulty levels
3. **Performance Analysis**: Evaluates user responses and determines pass/fail based on 70% threshold
4. **Remedial Loop**: Provides targeted re-teaching for concepts users struggled with
5. **Progression Planning**: Suggests next topics and difficulty levels for continued learning

## Prerequisites

- Python 3.8+
- MongoDB (local installation or MongoDB Atlas)
- OpenAI API key

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd eduloop-ai
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

### Environment Variables

Create a `.env` file in the project root with the following variables:

```bash
OPENAI_API_KEY=your_openai_api_key_here
MONGO_URI=mongodb://localhost:27017/eduloop  # Or your MongoDB Atlas URI
SECRET_KEY=your_secret_key_here  # Optional, defaults to dev key
```

### MongoDB Setup

You have two options for MongoDB:

#### Option 1: Local MongoDB
1. Download and install MongoDB Community Server from [mongodb.com](https://www.mongodb.com/try/download/community)
2. Start the MongoDB service
3. Use the default connection string: `mongodb://localhost:27017/eduloop`

#### Option 2: MongoDB Atlas (Cloud)
1. Create an account at [MongoDB Atlas](https://www.mongodb.com/atlas/database)
2. Create a new cluster
3. Get your connection string from the Atlas dashboard
4. Update your `MONGO_URI` environment variable

## Running the Application

### Production Mode (with real OpenAI and MongoDB)

```bash
python run.py
```

The application will start on `http://127.0.0.1:5000`

### Mock/Demo Mode (no API costs, no DB required)

```bash
python mock_run.py
```

This mode simulates the AI functionality without requiring actual API calls or database connections.

## API Endpoints

### `/api/learn` (POST)
- **Purpose**: Start a new learning session
- **Request**: `{"topic": "string"}`
- **Response**: Session ID, explanation, and quiz data

### `/api/submit` (POST)
- **Purpose**: Submit quiz answers for analysis
- **Request**: `{"session_id": "string", "answers": [{"question_id": int, "selected_option_index": int}]}`  
- **Response**: Analysis results, remedial plan (if needed), and progression suggestions

### `/health` (GET)
- **Purpose**: Health check endpoint
- **Response**: `{"status": "healthy"}`

### Authentication Endpoints
- `/api/auth/register` - User registration
- `/api/auth/login` - User login
- `/api/auth/logout` - User logout
- `/api/auth/status` - Check authentication status

### Analytics Endpoints
- `/api/tokens` - Get token usage statistics
- `/api/cache` - Get cache information

## Development

### Running Tests

```bash
python -m pytest tests/
```

### Verification Script

Run the complete learning loop verification:

```bash
python verify_loop.py
```

### Code Structure

- `app/agents/` - AI agent implementations (Teacher, Examiner, Analyst)
- `app/schemas/` - Pydantic data models for validation
- `app/routes/` - Flask API endpoints
- `app/models/` - Database models and connections
- `app/prompts/` - System prompts for AI agents
- `app/static/` - Frontend assets (HTML, CSS, JS)
- `app/utils/` - Utility functions (caching, token tracking)

## Troubleshooting

### Common Issues

1. **ModuleNotFoundError: No module named 'flask_login'**
   - Solution: `pip install -r requirements.txt`

2. **OPENAI_API_KEY not found**
   - Solution: Set the `OPENAI_API_KEY` environment variable

3. **Cannot connect to MongoDB**
   - Solution: Ensure MongoDB is running and the connection string is correct

4. **Port already in use**
   - Solution: Kill the process using the port or use a different port

### Debugging Tips

- Check that all environment variables are properly set
- Verify MongoDB connection with `mongo --eval "db.runCommand({connectionStatus: 1})"`
- Use the mock version (`python mock_run.py`) for development without API costs
- Monitor token usage via the `/api/tokens` endpoint

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.