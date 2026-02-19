# 🚀 Quick Start Guide - Todo AI Chatbot

## ✅ Current Status

```
✓ Backend Server: Running on http://localhost:8000
✓ Frontend Server: Running on http://localhost:3000
✓ Database: SQLite (todo_app.db) - Created and Ready
✓ API Keys: Configured in .env files
✓ Modules: AI Chat & Todo App Ready
```

## 🌐 Access the Application

### Application URL
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs (Swagger UI)

### Key Pages
- **Home/Dashboard**: http://localhost:3000 (Tasks & Todo Management)
- **Chat Interface**: http://localhost:3000/chat (AI Assistant)
- **Login**: http://localhost:3000/auth/login
- **API Health**: http://localhost:8000/health

## 💻 Terminal Commands

### Start Backend (if stopped)
```bash
cd backend
python -m uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

### Start Frontend (if stopped)
```bash
cd frontend
npm run dev
```

### Install Dependencies (if needed)
```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend
cd frontend
npm install
```

### Run Tests (when available)
```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## 🎯 Features Available

### Todo App Module
- ✅ View all tasks (dashboard)
- ✅ Create new tasks
- ✅ Edit existing tasks
- ✅ Mark tasks as complete/incomplete
- ✅ Delete tasks
- ✅ Filter by status/priority
- ✅ User-specific task management

### AI Chat Module
- ✅ Real-time chat interface
- ✅ Natural language commands
- ✅ Task creation via chat: "Create a task called..."
- ✅ Task listing via chat: "Show my tasks"
- ✅ Task completion via chat: "Mark task as done"
- ✅ AI-powered suggestions
- ✅ Conversation history

### Authentication
- ✅ User registration
- ✅ Secure login
- ✅ JWT token management
- ✅ Automatic logout on token expiration

## 🔑 API Key Configuration

### OpenAI API Key
Currently configured with a valid key in:
- `frontend/.env` → `NEXT_PUBLIC_OPENAI_API_KEY`
- `backend/.env` → `OPENAI_API_KEY`

### JWT Secret
- `backend/.env` → `SECRET_KEY` = "your-super-secret-key-change-this-in-production"

### Database
- `backend/.env` → `DATABASE_URL` = "sqlite:///./todo_app.db"

## 📋 Environment Variables

### Frontend (.env)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXT_PUBLIC_CHAT_ENDPOINT=/api
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:8000
NEXT_PUBLIC_OPENAI_API_KEY=sk-proj-[YOUR_KEY]
```

### Backend (.env)
```
DATABASE_URL=sqlite:///./todo_app.db
OPENAI_API_KEY=sk-proj-[YOUR_KEY]
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
APP_ENV=development
LOG_LEVEL=info
PORT=8000
MCP_SERVER_PORT=8001
```

## 🐛 Troubleshooting

### Backend Issues
1. **Database Error**: Database will auto-create on startup
2. **Port 8000 in use**: Change PORT in .env or stop other services
3. **Module not found**: Run `pip install -r requirements.txt`
4. **API Key issues**: Verify OPENAI_API_KEY in .env

### Frontend Issues
1. **Port 3000 in use**: Change port in npm script or stop other services
2. **Module not found**: Run `npm install`
3. **API connection error**: Verify NEXT_PUBLIC_API_URL in .env
4. **Build errors**: Run `npm run build` to check for compilation issues

### Connection Issues
1. **Cannot reach API**: Check both servers are running
2. **CORS errors**: Backend CORS is configured to allow all origins in dev
3. **Token expired**: Login again (30 min expiry)

## 🔄 Logs & Debugging

### Backend Logs
Check the backend terminal for:
- Database operations
- API requests
- Authentication events
- Chat processing

### Frontend Logs
Check browser console (F12) for:
- API calls
- Component errors
- Auth state changes
- Chat messages

## 📦 Dependencies

### Backend
- FastAPI (latest)
- SQLModel (database ORM)
- OpenAI Python client
- PyJWT (authentication)
- Uvicorn (ASGI server)

### Frontend
- Next.js 14.2
- React 18
- TypeScript
- Tailwind CSS
- Radix UI
- Axios

## 🎓 Testing the Application

### Test Registration & Login
1. Go to http://localhost:3000/auth/login
2. Click "Sign up" or similar link
3. Create account with email and password
4. Login with credentials

### Test Todo Management
1. Dashboard shows all tasks
2. Add new task via form
3. Edit/Delete tasks
4. Mark tasks complete/incomplete

### Test AI Chat
1. Navigate to /chat
2. Type natural language command
3. Examples:
   - "Create a task called buy groceries"
   - "Show me all my tasks"
   - "Mark the first task as done"
   - "Delete completed tasks"

## 🚀 Deployment Ready

For production deployment:
1. Update SECRET_KEY to a secure random value
2. Set DATABASE_URL to production database
3. Set APP_ENV=production
4. Update CORS origins to specific domains
5. Ensure API keys are securely stored
6. Set up HTTPS/SSL certificates

## 📞 Commands Summary

```bash
# Start everything
# Terminal 1 - Backend
cd backend && python -m uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload

# Terminal 2 - Frontend
cd frontend && npm run dev

# Access
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

## 🎉 You're All Set!

The application is fully configured and running. Both the Todo App and AI Chat modules are operational and ready for use.

Enjoy managing your tasks with AI assistance! 🤖✨
