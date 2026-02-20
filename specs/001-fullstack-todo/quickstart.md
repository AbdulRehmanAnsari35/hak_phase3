# Quickstart Guide: Full-Stack Todo Application

## Prerequisites
- Node.js 18+ for frontend
- Python 3.11+ for backend
- PostgreSQL-compatible database (Neon Serverless PostgreSQL)
- Better Auth account/config

## Environment Setup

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
   cp .env.example .env
   # Edit .env with your database connection and auth settings
   ```

4. Run database migrations:
   ```bash
   python -m alembic upgrade head
   ```

5. Start the backend server:
   ```bash
   uvicorn src.main:app --reload
   ```

### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env.local
   # Edit .env.local with your backend API URL and auth settings
   ```

4. Start the development server:
   ```bash
   npm run dev
   ```

## Running the Application
1. Start the backend server (port 8000 by default)
2. Start the frontend server (port 3000 by default)
3. Visit `http://localhost:3000` in your browser

## Key Features
- User registration and login via Better Auth
- Create, read, update, and delete tasks
- View task statistics on the dashboard
- Secure JWT-based authentication
- User data isolation

## API Endpoints
- Base URL: `http://localhost:8000/api`
- Available endpoints in `/contracts/tasks-api.md`

## Troubleshooting
- Ensure the backend is running before accessing frontend features
- Check that JWT tokens are properly set in frontend requests
- Verify database connection settings in backend environment