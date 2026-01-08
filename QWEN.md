# EduLoop AI - Adaptive Learning Platform

## Project Overview

EduLoop AI is an AI-powered educational platform that provides adaptive learning experiences using OpenAI's GPT models. The system implements a complete learning loop that includes teaching, testing, analysis, and remedial re-teaching based on user performance.

### Core Architecture
- **Backend**: Flask web application with MongoDB for data persistence
- **AI Integration**: OpenAI GPT-4o model for generating explanations, quizzes, and remedial content
- **Authentication**: Flask-Login for user management and session handling
- **Database**: MongoDB for storing learning sessions, quizzes, user submissions, and curriculum data
- **Validation**: Pydantic for data validation and type safety

### Key Features
1. **Adaptive Teaching**: AI generates topic explanations with different teaching styles (Analogy, Simplified, Socratic, Direct)
2. **Intelligent Quizzing**: Creates 3-question quizzes with configurable difficulty levels
3. **Performance Analysis**: Evaluates user responses and determines pass/fail based on 70% threshold
4. **Remedial Loop**: Provides targeted re-teaching for concepts users struggled with
5. **Progression Planning**: Suggests next topics and difficulty levels for continued learning
6. **Curriculum Management**: Organizes learning content into structured curricula with module tracking
7. **Analytics Dashboard**: Provides insights into user performance and learning progress
8. **User Authentication**: Secure user registration, login, and session management
9. **Progress Tracking**: Tracks user progress across modules and curricula

## Building and Running

### Prerequisites
- Python 3.8+
- MongoDB (or use mock mode for development)
- OpenAI API key

### Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set environment variables:
   ```bash
   export OPENAI_API_KEY="your-openai-api-key"
   export MONGO_URI="mongodb://localhost:27017/eduloop"  # Optional, defaults to local
   export SECRET_KEY="your-secret-key"  # Optional, defaults to dev key
   ```

### Running the Application
- **Production Mode** (with real OpenAI and MongoDB):
  ```bash
  python run.py
  ```

- **Mock/Demo Mode** (no API costs, no DB required):
  ```bash
  python mock_run.py
  ```

- **Production Mode with Atlas** (real OpenAI and MongoDB Atlas):
  ```bash
  python run_final.py
  ```

### Troubleshooting
If you encounter issues running the application, ensure that:
1. All required packages are installed: `pip install -r requirements.txt`
2. The `OPENAI_API_KEY` environment variable is set
3. MongoDB is running if using the production mode
4. If you're getting import errors, try installing Flask-Login specifically: `pip install Flask-Login`
5. If experiencing timeouts with OpenAI API, check your network connection or try the mock mode: `python mock_run.py`
6. For token usage tracking and cost optimization, monitor the analytics endpoint: `/api/analytics/tokens`

### Verification
Run the verification script to test the complete learning loop:
```bash
python verify_loop.py
```

## API Endpoints

### Web Routes
- `/` (GET): Main application page
- `/static/<path:filename>` (GET): Serve static files (CSS, JS, images)

### Learning Routes
- `/api/learn` (POST): Start a new learning session
  - **Request**: `{"topic": "string", "curriculum_id": "string", "module_id": "string"}`
  - **Response**: Session ID, explanation, and quiz data

- `/api/submit` (POST): Submit quiz answers for analysis
  - **Request**: `{"session_id": "string", "answers": [{"question_id": int, "selected_option_index": int}]}`
  - **Response**: Analysis results, remedial plan (if needed), and progression suggestions

### Analytics Routes
- `/api/analytics/tokens` (GET): Get token usage statistics from OpenAI API
  - **Response**: Token usage metrics and cost estimates

- `/api/analytics/cache` (GET): Get cache statistics
  - **Response**: Cache performance metrics

### Curriculum Routes
- `/api/curriculum/generate` (POST): Generate a new curriculum with modules using AI
  - **Request**: `{"topic": "string", "difficulty": "string"}`
  - **Response**: Generated curriculum with modules and status

- `/api/curriculum/<id>` (GET): Get a specific curriculum by ID
  - **Response**: Curriculum details with module status and progress

- `/api/curriculum/latest` (GET): Get the most recently created curriculum for the user
  - **Response**: Latest curriculum or null if none exists

### Authentication Routes
- `/api/auth/register` (POST): User registration
  - **Request**: `{"email": "string", "password": "string"}`
  - **Response**: Registration confirmation and user ID

- `/api/auth/login` (POST): User authentication
  - **Request**: `{"email": "string", "password": "string"}`
  - **Response**: Login status

- `/api/auth/logout` (POST): User logout
  - **Response**: Logout confirmation

- `/api/auth/status` (GET): Get authentication status
  - **Response**: Current authentication status and user info

### Health Check
- `/health` (GET): Health check endpoint
  - **Response**: `{"status": "healthy"}`

## Development Conventions

### Application Entry Points
- `run.py` - Standard production mode with local MongoDB
- `mock_run.py` - Mock mode for development/testing (no API costs, no DB required)
- `run_final.py` - Production mode with MongoDB Atlas and actual OpenAI integration

### Code Structure
- `app/agents/` - AI agent implementations (Teacher, Examiner, Analyst, Designer)
- `app/schemas/` - Pydantic data models for validation
- `app/routes/` - Flask API endpoints
- `app/models/` - Database models and connections
- `app/prompts/` - System prompts for AI agents
- `app/utils/` - Utility functions and helpers
- `app/utils/token_tracker.py` - Token usage monitoring for cost optimization
- `app/static/` - Static assets (CSS, JS, images)

### Testing
- Unit tests in `tests/` directory
- Integration verification with `verify_loop.py`
- Mock testing capabilities in `mock_run.py`

### Error Handling
- Proper HTTP status codes (400 for validation errors, 404 for invalid sessions)
- Pydantic validation for all request/response data
- Environment variable validation in `check_prereqs.py`

## Key Components

### AI Agents
- **TeacherAgent**: Generates topic explanations with configurable teaching styles
- **ExaminerAgent**: Creates quizzes with questions, options, and correct answers
- **AnalystAgent**: Analyzes user performance and generates remedial plans
- **DesignerAgent**: Generates structured curricula with sequential learning modules tailored to difficulty level

### Data Models
- **Quiz**: Contains topic, difficulty, and 3 questions with options
- **Question**: Multiple-choice question with 4 options and correct answer index
- **TopicExplanation**: Teaching content with style information
- **AnalysisResult**: Performance score, pass/fail status, and remedial/progression plans
- **Curriculum**: Structured learning path with modules and progress tracking
- **CurriculumOutline**: AI-generated curriculum structure with modules and descriptions
- **ModuleOutline**: Individual learning module with title and description

### Database Collections
- `sessions`: Stores learning session data (explanations, quizzes)
- `submissions`: Stores user quiz submissions and analysis results
- `quizzes`: Not currently used (placeholder function exists)
- `curriculums`: Stores curriculum structures and module status
- `users`: Stores user account information (email, hashed passwords)

## Environment Variables
- `OPENAI_API_KEY`: Required for AI functionality
- `MONGO_URI`: Database connection string (defaults to local MongoDB)
- `SECRET_KEY`: Flask secret key (defaults to development key)