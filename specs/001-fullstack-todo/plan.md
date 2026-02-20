# Implementation Plan: Full-Stack Todo Application with Authentication

**Branch**: `001-fullstack-todo` | **Date**: 2026-01-23 | **Spec**: [link to spec.md]
**Input**: Feature specification from `/specs/001-fullstack-todo/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan outlines the implementation of a full-stack todo application with authentication, transforming the Phase I CLI Todo App into a secure, scalable, multi-user web application. The implementation will follow a frontend-first approach using Next.js for the UI layer, with a Python FastAPI backend providing REST APIs and data persistence through Neon Serverless PostgreSQL. Better Auth will handle user authentication with JWT tokens for secure communication between frontend and backend.

## Technical Context

**Language/Version**: Next.js 16+ (React 19), TypeScript 5+, Python 3.11+, FastAPI 0.104+
**Primary Dependencies**: Next.js (App Router), TypeScript, Tailwind CSS, FastAPI, SQLModel, Neon Serverless PostgreSQL, Better Auth
**Storage**: Neon Serverless PostgreSQL database with SQLModel ORM
**Testing**: Jest/React Testing Library for frontend, pytest for backend
**Target Platform**: Web application (responsive design for desktop and mobile)
**Project Type**: Web application (separate frontend and backend services)
**Performance Goals**: <2s dashboard load time, <30s task creation, <2s API response times
**Constraints**: JWT token expiration (7 days), user data isolation, secure credential storage
**Scale/Scope**: Multi-user support with individual task ownership, persistent storage

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Multi-User Support: Plan includes user isolation with individual task ownership
- ✅ Persistent Storage: Using Neon Serverless PostgreSQL with SQLModel ORM
- ✅ Secure Authentication: Using Better Auth with JWT tokens as required
- ✅ Frontend-Backend Separation: Clear separation with REST API communication
- ✅ Clean Architecture: Layered architecture with clear responsibilities
- ✅ Spec-Driven Development: Following the spec-driven workflow as required
- ✅ Technology Stack: Using locked stack (Next.js, TypeScript, Tailwind, FastAPI, SQLModel, Neon PostgreSQL, Better Auth)
- ✅ Data Isolation: Backend will enforce user_id filtering on all queries
- ✅ API Design: Following REST principles with /api prefix as required

## Project Structure

### Documentation (this feature)

```text
specs/001-fullstack-todo/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   └── task.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   └── task_service.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   └── tasks.py
│   ├── database/
│   │   ├── __init__.py
│   │   └── database.py
│   ├── main.py
│   └── config.py
├── requirements.txt
├── alembic/
│   └── versions/
└── tests/
    ├── unit/
    ├── integration/
    └── contract/

frontend/
├── src/
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx
│   │   ├── login/
│   │   │   └── page.tsx
│   │   ├── signup/
│   │   │   └── page.tsx
│   │   ├── dashboard/
│   │   │   └── page.tsx
│   │   └── tasks/
│   │       └── page.tsx
│   ├── components/
│   │   ├── auth/
│   │   │   ├── LoginForm.tsx
│   │   │   └── SignupForm.tsx
│   │   ├── layout/
│   │   │   ├── AppHeader.tsx
│   │   │   └── UserMenu.tsx
│   │   ├── tasks/
│   │   │   ├── TaskList.tsx
│   │   │   ├── TaskItem.tsx
│   │   │   ├── TaskForm.tsx
│   │   │   └── TaskFilter.tsx
│   │   └── ui/
│   │       ├── LoadingSpinner.tsx
│   │       ├── ErrorAlert.tsx
│   │       └── EmptyState.tsx
│   ├── lib/
│   │   ├── api.ts
│   │   ├── auth.ts
│   │   └── types.ts
│   └── hooks/
│       └── useAuth.ts
├── public/
├── package.json
├── tailwind.config.js
├── tsconfig.json
└── next.config.js
```

**Structure Decision**: Web application structure with separate frontend and backend services as required by the constitution. The frontend uses Next.js App Router with TypeScript and Tailwind CSS, while the backend uses Python FastAPI with SQLModel ORM connecting to Neon Serverless PostgreSQL.

## High-Level Architecture Plan

### System Architecture Diagram (Conceptual)
```
┌─────────────────┐    HTTP/HTTPS     ┌──────────────────┐
│   Frontend      │ ◄──────────────►  │    Backend       │
│  (Next.js)      │                   │   (FastAPI)      │
│                 │                   │                  │
│ - UI Rendering  │                   │ - Business Logic │
│ - Auth UI       │                   │ - Auth Verify    │
│ - API Requests  │                   │ - Task Ownership │
│ - Token Mgmt    │                   │ - DB Interaction │
└─────────────────┘                   └──────────────────┘
                                               │
                                               ▼
                                      ┌──────────────────┐
                                      │   Database       │
                                      │ (Neon PostgreSQL)│
                                      │                  │
                                      │ - User storage   │
                                      │ - Task storage   │
                                      └──────────────────┘
```

### Service Boundaries
- **Frontend**: Responsible for UI rendering, authentication UI, API request handling, and token management
- **Backend**: Responsible for business logic, authentication verification, task ownership enforcement, and database interaction
- **Database**: Persistent storage only, no business logic

### Authentication Flow
1. User registers/logins via Better Auth on frontend
2. Better Auth issues JWT token to frontend
3. Frontend stores token and attaches to all API requests
4. Backend verifies JWT token on all protected endpoints
5. Backend extracts user_id from token and enforces ownership

### API Interaction Flow
1. Frontend makes API requests to backend with JWT in Authorization header
2. Backend validates JWT and extracts user_id
3. Backend filters all queries by authenticated user_id
4. Backend responds with JSON data

### Token Lifecycle
1. User authenticates via Better Auth
2. JWT token issued with 7-day expiration
3. Token attached to all API requests as "Authorization: Bearer <token>"
4. Backend verifies token validity and expiration
5. Expired tokens require re-authentication

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| N/A | N/A | N/A |
