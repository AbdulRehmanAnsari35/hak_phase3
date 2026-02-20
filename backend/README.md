# Todo Backend API

This is the backend service for the Todo application, built with FastAPI and SQLModel. It provides secure authentication and comprehensive todo management capabilities.

## Features

- Secure JWT-based authentication
- Full CRUD operations for todo items
- Filtering by status and priority
- Per-user data isolation
- RESTful API design
- Comprehensive error handling

## Tech Stack

- Python 3.11+
- FastAPI
- SQLModel
- Neon PostgreSQL
- Better Auth (for frontend authentication)

## Setup

1. Clone the repository
2. Navigate to the backend directory
3. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
4. Activate the virtual environment:
   ```bash
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```
5. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
6. Set up environment variables in a `.env` file (see `.env.example`)

## Environment Variables

- `NEON_DB_URL`: PostgreSQL database URL
- `BETTER_AUTH_SECRET`: Secret key for JWT verification
- `BETTER_AUTH_URL`: URL of the Better Auth service
- `FRONTEND_URL`: URL of the frontend application (for CORS)

## Running the Application

```bash
uvicorn app.main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`.

## API Documentation

API documentation is automatically generated with Swagger UI at `http://localhost:8000/docs` and ReDoc at `http://localhost:8000/redoc`.

## Running Tests

```bash
pytest
```

## Project Structure

```
backend/
├── app/
│   ├── main.py               # Application entry point
│   ├── core/
│   │   ├── config.py         # Configuration loader
│   │   ├── security.py       # JWT verification and auth utilities
│   │   └── database.py       # Database connection and session management
│   ├── models/
│   │   ├── __init__.py
│   │   ├── base.py           # SQLModel base
│   │   ├── user.py           # User model
│   │   └── todo.py           # Todo model
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── todo.py           # Request/response schemas
│   ├── api/
│   │   ├── deps.py           # Dependency injection utilities
│   │   └── routes/
│   │       └── todos.py      # Todo API routes
│   └── services/
│       ├── __init__.py
│       └── todo_service.py   # Business logic for todo operations
├── requirements.txt          # Dependencies
├── .env                      # Environment variables
└── tests/                    # Test suite
```