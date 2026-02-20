# Data Model: Full-Stack Todo Application

## Entity: User
**Description**: Represents a registered user in the system

**Fields**:
- id: string (primary key) - Unique identifier for the user
- email: string (unique) - User's email address
- name: string - User's display name
- created_at: timestamp - When the user account was created

**Relationships**:
- One-to-many with Task (one user can have many tasks)

## Entity: Task
**Description**: Represents a todo item owned by a user

**Fields**:
- id: integer (primary key) - Unique identifier for the task
- user_id: string (foreign key → users.id) - Reference to the owning user
- title: string (not null, 1-200 chars) - Title of the task
- description: text (nullable) - Optional detailed description
- completed: boolean (default false) - Completion status
- created_at: timestamp - When the task was created
- updated_at: timestamp - When the task was last updated

**Validation Rules**:
- Title must be between 1 and 200 characters
- Title cannot be empty
- user_id must reference an existing user
- completed defaults to false

**State Transitions**:
- New task: completed = false
- Task completed: completed = true
- Task reopened: completed = false

## Database Constraints
- Foreign key constraint: tasks.user_id references users.id
- Index on tasks.user_id for efficient querying
- Index on tasks.completed for filtering
- Cascade delete is optional but recommended for user deletion