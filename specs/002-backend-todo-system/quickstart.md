# Quickstart Guide: Backend Todo System

## Prerequisites

- Python 3.11+
- pip package manager
- Access to Neon PostgreSQL database
- Better Auth secret key

## Setup Instructions

### 1. Clone and Navigate to Backend Directory
```bash
cd backend
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment Configuration
Create a `.env` file in the backend root with the following variables:
```env
NEON_DB_URL=postgresql://neondb_owner:npg_E2INkCDtrR1L@ep-mute-violet-a7ehg3ya-pooler.ap-southeast-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require
BETTER_AUTH_SECRET=JTQ254kXCVrz6v5eP4qh1LAkPEgAmBOx
BETTER_AUTH_URL=http://localhost:3000/
FRONTEND_URL=http://localhost:3000
```

### 5. Run the Application
```bash
uvicorn app.main:app --reload --port 8000
```

## API Usage

### Authentication
All API endpoints (except health check) require a valid JWT token in the Authorization header:
```
Authorization: Bearer <your_token>
```

### Example Requests

#### Health Check
```bash
curl -X GET http://localhost:8000/health
```

#### Create a Todo
```bash
curl -X POST http://localhost:8000/api/v1/todos \
  -H "Authorization: Bearer <your_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Sample Todo",
    "description": "This is a sample todo item",
    "priority": "medium"
  }'
```

#### Get User's Todos
```bash
curl -X GET http://localhost:8000/api/v1/todos \
  -H "Authorization: Bearer <your_token>"
```

#### Get User's Todos with Filters
```bash
curl -X GET "http://localhost:8000/api/v1/todos?status=completed&priority=high" \
  -H "Authorization: Bearer <your_token>"
```

#### Get Specific Todo
```bash
curl -X GET http://localhost:8000/api/v1/todos/<todo_id> \
  -H "Authorization: Bearer <your_token>"
```

#### Update a Todo
```bash
curl -X PUT http://localhost:8000/api/v1/todos/<todo_id> \
  -H "Authorization: Bearer <your_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "completed": true
  }'
```

#### Delete a Todo
```bash
curl -X DELETE http://localhost:8000/api/v1/todos/<todo_id> \
  -H "Authorization: Bearer <your_token>"
```

## API Documentation

The API documentation is available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Development

### Running Tests
```bash
pytest
```

### Running with Debugger
```bash
python -m debugpy --listen 5678 --wait-for-client app/main.py
```

## Troubleshooting

### Common Issues

1. **Database Connection Error**: Verify NEON_DB_URL is correct in your environment
2. **Authentication Error**: Ensure JWT token is valid and properly formatted
3. **CORS Error**: Check that frontend URL is properly configured in CORS settings
4. **Validation Error**: Check that request data conforms to the expected schema
5. **Permission Error**: Verify that you can only access todos that belong to your user account