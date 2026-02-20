# API Contract: Todo Management Backend

## Base URL
All API endpoints are under: `/api/v1/`

## Authentication
All endpoints (except health check) require JWT token in Authorization header:
```
Authorization: Bearer <jwt_token>
```

## Common Response Format

### Success Response
```json
{
  "success": true,
  "data": { /* response data */ },
  "message": "Operation completed successfully"
}
```

### Error Response
```json
{
  "success": false,
  "error": "ERROR_CODE",
  "message": "Human-readable error message"
}
```

## Endpoints

### Health Check
```
GET /health
```
**Description**: Check if the API is operational  
**Auth Required**: No  
**Response**:
```json
{
  "success": true,
  "data": {
    "status": "healthy",
    "timestamp": "2026-01-25T10:30:00Z"
  },
  "message": "Service is healthy"
}
```

### Create Todo
```
POST /todos
```
**Description**: Create a new todo item  
**Auth Required**: Yes  
**Request Body**:
```json
{
  "title": "string (1-255 chars)",
  "description": "string (optional, max 1000 chars)",
  "priority": "enum (low|medium|high, default: medium)",
  "due_date": "ISO 8601 datetime string (optional)"
}
```
**Response**:
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "user_id": "string",
    "title": "string",
    "description": "string or null",
    "completed": false,
    "priority": "string",
    "due_date": "datetime or null",
    "created_at": "ISO 8601 datetime",
    "updated_at": "ISO 8601 datetime"
  },
  "message": "Todo created successfully"
}
```

### List User's Todos
```
GET /todos
```
**Description**: Get all todos for the authenticated user  
**Auth Required**: Yes  
**Query Parameters**:
- `status`: Filter by completion status ("completed", "pending")
- `priority`: Filter by priority ("low", "medium", "high")
- `limit`: Number of results to return (default: 50, max: 100)
- `offset`: Number of results to skip (default: 0)

**Response**:
```json
{
  "success": true,
  "data": [
    {
      "id": "uuid",
      "user_id": "string",
      "title": "string",
      "description": "string or null",
      "completed": "boolean",
      "priority": "string",
      "due_date": "datetime or null",
      "created_at": "ISO 8601 datetime",
      "updated_at": "ISO 8601 datetime"
    }
  ],
  "message": "Todos retrieved successfully"
}
```

### Get Single Todo
```
GET /todos/{id}
```
**Description**: Get a specific todo by ID  
**Auth Required**: Yes  
**Path Parameter**: `id` - UUID of the todo to retrieve  
**Response**:
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "user_id": "string",
    "title": "string",
    "description": "string or null",
    "completed": "boolean",
    "priority": "string",
    "due_date": "datetime or null",
    "created_at": "ISO 8601 datetime",
    "updated_at": "ISO 8601 datetime"
  },
  "message": "Todo retrieved successfully"
}
```

### Update Todo
```
PUT /todos/{id}
```
**Description**: Update an existing todo  
**Auth Required**: Yes  
**Path Parameter**: `id` - UUID of the todo to update  
**Request Body** (all fields optional):
```json
{
  "title": "string (1-255 chars)",
  "description": "string (optional, max 1000 chars)",
  "completed": "boolean",
  "priority": "enum (low|medium|high)",
  "due_date": "ISO 8601 datetime string (optional)"
}
```
**Response**:
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "user_id": "string",
    "title": "string",
    "description": "string or null",
    "completed": "boolean",
    "priority": "string",
    "due_date": "datetime or null",
    "created_at": "ISO 8601 datetime",
    "updated_at": "ISO 8601 datetime"
  },
  "message": "Todo updated successfully"
}
```

### Delete Todo
```
DELETE /todos/{id}
```
**Description**: Delete a todo by ID  
**Auth Required**: Yes  
**Path Parameter**: `id` - UUID of the todo to delete  
**Response**:
```json
{
  "success": true,
  "data": null,
  "message": "Todo deleted successfully"
}
```

## Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| UNAUTHORIZED | 401 | Missing or invalid authentication token |
| FORBIDDEN | 403 | User does not have permission to access the resource |
| NOT_FOUND | 404 | Requested resource does not exist |
| VALIDATION_ERROR | 422 | Request data failed validation |
| INTERNAL_ERROR | 500 | Internal server error |