# API Contract: Full-Stack Todo Application

## Base Path
All APIs under `/api`

## Authentication Requirement
ALL endpoints REQUIRE valid JWT token in Authorization header:
```
Authorization: Bearer <token>
```

## Endpoints

### Task Management

#### GET /api/tasks
**Description**: Retrieve all tasks for the authenticated user
**Headers**: 
- Authorization: Bearer `<token>`
**Response**: 
- 200: Array of task objects
- 401: Unauthorized if token invalid/expired
```json
[
  {
    "id": 1,
    "user_id": "user-uuid",
    "title": "Sample task",
    "description": "Task description",
    "completed": false,
    "created_at": "2026-01-23T00:00:00Z",
    "updated_at": "2026-01-23T00:00:00Z"
  }
]
```

#### POST /api/tasks
**Description**: Create a new task for the authenticated user
**Headers**: 
- Authorization: Bearer `<token>`
**Request Body**:
```json
{
  "title": "New task",
  "description": "Task description",
  "completed": false
}
```
**Response**:
- 201: Created task object
- 400: Bad request if validation fails
- 401: Unauthorized if token invalid/expired
```json
{
  "id": 1,
  "user_id": "user-uuid",
  "title": "New task",
  "description": "Task description",
  "completed": false,
  "created_at": "2026-01-23T00:00:00Z",
  "updated_at": "2026-01-23T00:00:00Z"
}
```

#### GET /api/tasks/{id}
**Description**: Retrieve a specific task by ID for the authenticated user
**Headers**: 
- Authorization: Bearer `<token>`
**Parameters**:
- id: Task ID (path parameter)
**Response**:
- 200: Task object
- 401: Unauthorized if token invalid/expired
- 403: Forbidden if task doesn't belong to user
- 404: Task not found
```json
{
  "id": 1,
  "user_id": "user-uuid",
  "title": "Sample task",
  "description": "Task description",
  "completed": false,
  "created_at": "2026-01-23T00:00:00Z",
  "updated_at": "2026-01-23T00:00:00Z"
}
```

#### PUT /api/tasks/{id}
**Description**: Update a specific task by ID for the authenticated user
**Headers**: 
- Authorization: Bearer `<token>`
**Parameters**:
- id: Task ID (path parameter)
**Request Body**:
```json
{
  "title": "Updated task",
  "description": "Updated description",
  "completed": true
}
```
**Response**:
- 200: Updated task object
- 400: Bad request if validation fails
- 401: Unauthorized if token invalid/expired
- 403: Forbidden if task doesn't belong to user
- 404: Task not found
```json
{
  "id": 1,
  "user_id": "user-uuid",
  "title": "Updated task",
  "description": "Updated description",
  "completed": true,
  "created_at": "2026-01-23T00:00:00Z",
  "updated_at": "2026-01-23T00:00:00Z"
}
```

#### DELETE /api/tasks/{id}
**Description**: Delete a specific task by ID for the authenticated user
**Headers**: 
- Authorization: Bearer `<token>`
**Parameters**:
- id: Task ID (path parameter)
**Response**:
- 204: No content (successfully deleted)
- 401: Unauthorized if token invalid/expired
- 403: Forbidden if task doesn't belong to user
- 404: Task not found

#### PATCH /api/tasks/{id}/complete
**Description**: Toggle completion status of a specific task
**Headers**: 
- Authorization: Bearer `<token>`
**Parameters**:
- id: Task ID (path parameter)
**Request Body**:
```json
{
  "completed": true
}
```
**Response**:
- 200: Updated task object
- 400: Bad request if validation fails
- 401: Unauthorized if token invalid/expired
- 403: Forbidden if task doesn't belong to user
- 404: Task not found
```json
{
  "id": 1,
  "user_id": "user-uuid",
  "title": "Sample task",
  "description": "Task description",
  "completed": true,
  "created_at": "2026-01-23T00:00:00Z",
  "updated_at": "2026-01-23T00:00:00Z"
}
```

## Error Responses

### 401 Unauthorized
```json
{
  "detail": "Not authenticated"
}
```

### 403 Forbidden
```json
{
  "detail": "Access denied"
}
```

### 404 Not Found
```json
{
  "detail": "Resource not found"
}
```

### 400 Bad Request
```json
{
  "detail": "Invalid request parameters"
}
```

## Filtering
Backend MUST automatically filter tasks by authenticated user_id. No user may access another user's tasks.