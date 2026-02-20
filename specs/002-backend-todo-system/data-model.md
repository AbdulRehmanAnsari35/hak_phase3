# Data Model: Backend Todo System

## Overview
This document defines the data models for the backend todo system, including entities, relationships, and validation rules.

## Entity: User

### Fields
- **id** (string/UUID, required)
  - Description: Unique identifier from Better Auth
  - Validation: Must be a valid UUID format
  - Primary identifier for user records

- **email** (string, required)
  - Description: User's email address
  - Validation: Must be a valid email format
  - Used for user identification and communication

- **created_at** (datetime, required)
  - Description: Timestamp when user account was created
  - Validation: Automatically set on creation
  - Format: ISO 8601 datetime string

### Relationships
- One-to-many relationship with Todo entity (one user can have many todos)

## Entity: Todo

### Fields
- **id** (UUID, required)
  - Description: Unique identifier for the todo item
  - Validation: Must be a valid UUID format
  - Primary key for the Todo entity

- **user_id** (string/UUID, required)
  - Description: Foreign key referencing the owning user
  - Validation: Must correspond to an existing user ID
  - Indexed for efficient filtering by user

- **title** (string, required)
  - Description: Title or subject of the todo
  - Validation: Must be 1-255 characters long
  - Cannot be empty or null

- **description** (string, optional)
  - Description: Detailed description of the todo
  - Validation: Max 1000 characters if provided
  - Can be null or empty

- **completed** (boolean, required)
  - Description: Whether the todo is completed
  - Validation: Must be true or false
  - Default value: false

- **priority** (enum, required)
  - Description: Priority level of the todo
  - Values: "low", "medium", "high"
  - Validation: Must be one of the allowed values
  - Default value: "medium"

- **due_date** (datetime, optional)
  - Description: Deadline for completing the todo
  - Validation: Must be a valid datetime if provided
  - Can be null if no deadline is set

- **created_at** (datetime, required)
  - Description: Timestamp when todo was created
  - Validation: Automatically set on creation
  - Format: ISO 8601 datetime string

- **updated_at** (datetime, required)
  - Description: Timestamp when todo was last updated
  - Validation: Automatically updated on modification
  - Format: ISO 8601 datetime string

### Relationships
- Many-to-one relationship with User entity (many todos belong to one user)

### Validation Rules
- All required fields must be present
- user_id must reference an existing user
- title must be between 1-255 characters
- priority must be one of "low", "medium", "high"
- completed must be boolean
- created_at and updated_at are automatically managed

### Indexes
- Index on user_id for efficient querying of todos by user
- Composite index on (user_id, completed) for efficient filtering
- Composite index on (user_id, priority) for efficient priority-based queries