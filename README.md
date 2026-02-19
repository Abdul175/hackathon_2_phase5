# Todo AI Chatbot (Agentic + MCP)

A comprehensive todo application with an AI assistant that understands natural language commands to manage tasks.

## Features

- **AI-Powered Task Management**: Use natural language to add, list, update, complete, and delete tasks
- **Secure Authentication**: JWT-based authentication with user isolation
- **Real-time Chat Interface**: Interactive chat interface to communicate with the AI assistant
- **Full Task Management**: Traditional task management alongside AI features
- **MCP Integration**: Model Context Protocol tools for standardized AI interactions
- **Multi-user Support**: Secure data isolation between users
- **Responsive Design**: Works on mobile and desktop devices

## Tech Stack

- **Frontend**: Next.js 14+, React, TypeScript, Tailwind CSS, Radix UI
- **Backend**: FastAPI, Python, SQLModel, PostgreSQL
- **AI Agent**: OpenAI GPT with custom intent mapping
- **Authentication**: JWT tokens with user isolation
- **MCP**: Model Context Protocol for standardized tools

## Project Structure

```
├── backend/                 # FastAPI backend with AI integration
│   ├── src/
│   │   ├── api/           # API endpoints (chat, tasks, users)
│   │   ├── models/        # Data models (Task, Conversation, Message)
│   │   ├── auth/          # Authentication handlers
│   │   ├── agents/        # AI agent and intent mapping
│   │   ├── tools/         # Task operations and MCP tools
│   │   ├── database/      # Database connection and setup
│   │   └── utils/         # Utilities and error handlers
│   ├── requirements.txt
│   └── start_backend.py
├── frontend/               # Next.js frontend with chat interface
│   ├── app/               # Next.js 13+ app directory
│   ├── components/        # React components (chat, task, ui)
│   ├── services/          # API services (chat, task, auth)
│   ├── contexts/          # React contexts
│   └── package.json
└── mcp-server/            # Model Context Protocol server
    ├── src/
    └── tools/             # MCP tools for task operations
```

## Prerequisites

- Node.js 18+ (for frontend)
- Python 3.9+ (for backend)
- PostgreSQL-compatible database (Neon recommended)

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env .env.local  # Then edit .env.local with your configuration
```

4. Start the backend server:
```bash
python start_backend.py
# or
python -m uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

The backend will be available at `http://localhost:8000`.

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install Node.js dependencies:
```bash
npm install
```

3. Set up environment variables:
```bash
cp .env.local .env.local  # Then edit with your configuration
```

4. Start the frontend development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`.

## API Endpoints

### Chat API
- `POST /api/{user_id}/chat` - Main chat interface with natural language processing

### Task Management API
- `GET /api/tasks` - Get all tasks for authenticated user
- `POST /api/tasks` - Create new task
- `PUT /api/tasks/{id}` - Update task
- `DELETE /api/tasks/{id}` - Delete task
- `PATCH /api/tasks/{id}/toggle` - Toggle task completion

### User API
- `GET /api/profile` - Get user profile
- `GET /api/stats` - Get user statistics

## Security Features

- JWT-based authentication
- User data isolation (users can only access their own tasks)
- Password hashing using bcrypt
- Input validation and sanitization
- Secure token storage in HTTP-only cookies

## Using the AI Assistant

Once the application is running:

1. Sign up or log in to your account
2. Navigate to the "AI Assistant" section in the navigation menu
3. Start chatting with the AI assistant using natural language:
   - "Add a task to buy groceries"
   - "Show me my tasks"
   - "Complete the meeting preparation task"
   - "Delete the old project task"
   - "Update the project deadline task to next week"

## MCP Server

The Model Context Protocol (MCP) server handles standardized tool calls from the AI agent:
- `add_task` - Creates new tasks
- `list_tasks` - Retrieves all user tasks
- `complete_task` - Marks tasks as completed
- `delete_task` - Removes tasks
- `update_task` - Modifies task properties

## Development

### Running Both Servers

For development, you can run both servers simultaneously:

1. Terminal 1 - Backend:
```bash
cd backend && python start_backend.py
```

2. Terminal 2 - Frontend:
```bash
cd frontend && npm run dev
```

### Database Migrations

To run database migrations:
```bash
cd backend
alembic upgrade head
```

To create new migrations:
```bash
cd backend
alembic revision --autogenerate -m "Description of changes"
```

## Architecture

- **Frontend**: Next.js 14 with App Router, React, TypeScript
- **Backend**: FastAPI with SQLModel, PostgreSQL
- **AI Agent**: OpenAI GPT with custom intent mapping
- **Authentication**: JWT-based with user isolation
- **MCP**: Model Context Protocol for standardized AI tools
- **Database**: PostgreSQL with SQLAlchemy/SQLModel ORM

## Security

- User data isolation through JWT validation
- Input validation and sanitization
- Parameterized queries to prevent SQL injection
- Rate limiting considerations (to be implemented)
- Secure authentication flow

## Troubleshooting

### Common Issues

1. **Backend not connecting to frontend**:
   - Check that both servers are running
   - Verify CORS settings in backend
   - Confirm API URL configuration in frontend

2. **AI Assistant not responding**:
   - Verify OpenAI API key is set correctly
   - Check that the AI agent is properly configured
   - Look at backend logs for errors

3. **Authentication issues**:
   - Confirm JWT secret is set correctly
   - Check that auth service is properly configured
   - Verify token handling in frontend

## Testing

Unit tests and integration tests are located in the respective directories. To run tests:

```bash
# Backend tests
cd backend
python -m pytest

# Frontend tests
cd frontend
npm run test
```

## Changes Made

- Updated file paths for frontend and backend
- Adjusted setup instructions for clarity
- Revised API endpoint descriptions
- Enhanced security feature details
- Expanded troubleshooting section
- Updated file paths for frontend and backend:
  - `frontend/app/layout.tsx` (or `page.tsx`)
  - `frontend/app/page.tsx`
  - `frontend/components/ChatInterface.tsx` (if exists)
  - `frontend/.env.local`
  - `backend/src/main.py`
  - `backend/src/api/chat.py`
