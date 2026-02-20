<!-- SYNC IMPACT REPORT
Version change: N/A -> 1.0.0
Modified principles: N/A (new constitution)
Added sections: Project Identity, Technology Law, Architecture Principles, Authentication & Security Law, Data Ownership & Isolation Law, API Design Law, Database Constitution, Frontend Constitution, Development Workflow Law, Quality & Testing Law, Out of Scope, Final Authority
Removed sections: N/A
Templates requiring updates: N/A (new file)
Follow-up TODOs: None
-->

# Hackathon Todo – Phase II Constitution
<!-- Example: Spec Constitution, TaskFlow Constitution, etc. -->

## Core Principles

### I. Multi-User Support
<!-- Example: I. Library-First -->
Every user must have isolated data and functionality; Users must be able to create, view, update, and delete their own tasks without affecting other users; Clear user identification and authentication required for all operations
<!-- Example: Every feature starts as a standalone library; Libraries must be self-contained, independently testable, documented; Clear purpose required - no organizational-only libraries -->

### II. Persistent Storage
<!-- Example: II. CLI Interface -->
All task data must be stored persistently in a database; Data must survive application restarts and server downtime; Proper database schema and ORM usage required
<!-- Example: Every library exposes functionality via CLI; Text in/out protocol: stdin/args → stdout, errors → stderr; Support JSON + human-readable formats -->

### III. Secure Authentication (NON-NEGOTIABLE)
<!-- Example: III. Test-First (NON-NEGOTIABLE) -->
Authentication must be implemented using Better Auth; JWT tokens must be verified on all protected endpoints; Proper authorization checks must prevent unauthorized access to data
<!-- Example: TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced -->

### IV. Frontend-Backend Separation
<!-- Example: IV. Integration Testing -->
Frontend and backend must communicate only via REST APIs; Frontend must handle UI rendering and user interactions; Backend must handle business logic and data persistence; Clear separation of concerns required
<!-- Example: Focus areas requiring integration tests: New library contract tests, Contract changes, Inter-service communication, Shared schemas -->

### V. Clean Architecture & Security
<!-- Example: V. Observability, VI. Versioning & Breaking Changes, VII. Simplicity -->
All layers must remain strictly separated; Security must be enforced at the backend level; Proper error handling and validation required; Start simple, follow YAGNI principles
<!-- Example: Text I/O ensures debuggability; Structured logging required; Or: MAJOR.MINOR.BUILD format; Or: Start simple, YAGNI principles -->

### VI. Spec-Driven Development
All development must follow the spec-driven workflow; No implementation before specs are written; Specs are the single source of truth for all functionality


All development must follow the spec-driven workflow; No implementation before specs are written; Specs are the single source of truth for all functionality

## Technology Stack Requirements
<!-- Example: Additional Constraints, Security Requirements, Performance Standards, etc. -->

Frontend: Next.js 16+ using App Router, TypeScript, Tailwind CSS
Backend: Python FastAPI
ORM: SQLModel
Database: Neon Serverless PostgreSQL
Authentication: Better Auth (Frontend) and JWT tokens for backend verification
<!-- Example: Technology stack requirements, compliance standards, deployment policies, etc. -->

## Development Workflow
<!-- Example: Development Workflow, Review Process, Quality Gates, etc. -->

Spec-Driven Workflow Order:
1. sp.constitution
2. sp.specify
3. sp.plan
4. sp.task
5. sp.implement

Rules:
- No implementation before specs
- No feature without written spec
- Specs are the single source of truth
<!-- Example: Code review requirements, testing gates, deployment approval process, etc. -->

## Governance
<!-- Example: Constitution supersedes all other practices; Amendments require documentation, approval, migration plan -->

This constitution is the supreme law of Phase II. All specs, plans, tasks, and implementations must strictly comply. If a conflict occurs between code vs spec, spec wins. If a conflict occurs between plan vs constitution, constitution wins. This constitution remains valid until Phase II is complete.
<!-- Example: All PRs/reviews must verify compliance; Complexity must be justified; Use [GUIDANCE_FILE] for runtime development guidance -->

**Version**: 1.0.0 | **Ratified**: 2026-01-23 | **Last Amended**: 2026-01-23
<!-- Example: Version: 2.1.1 | Ratified: 2025-06-13 | Last Amended: 2025-07-16 -->