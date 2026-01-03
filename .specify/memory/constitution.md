<!-- SYNC IMPACT REPORT
Version change: N/A → 1.0.0 (Initial version)
Modified principles: N/A
Added sections: Core Principles (Spec-Driven Development, No Manual Coding, Claude Code as Agent, Spec-Kit Plus Authority, Sequential Phase Completion)
Removed sections: N/A
Templates requiring updates:
- .specify/templates/plan-template.md ✅ updated
- .specify/templates/spec-template.md ✅ updated
- .specify/templates/tasks-template.md ✅ updated
- .specify/templates/commands/*.md ⚠ pending
Follow-up TODOs: None
-->

# Hackathon Todo System Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
All development must follow spec-driven methodology. No code implementation is allowed without first creating proper specifications. Every feature starts with a clear, testable specification before any implementation work begins.

### II. No Manual Coding (NON-NEGOTIABLE)
Manual coding by humans is strictly prohibited. Claude Code is the sole implementation agent for all development work. All code must be generated through the Spec-Kit Plus system and Claude Code agent.

### III. Claude Code as Sole Implementation Agent
Claude Code is the only authorized implementation tool. All code generation, refactoring, and maintenance must be performed by Claude Code following the agentic development workflow.

### IV. Spec-Kit Plus Authority
Spec-Kit Plus is the authoritative specification system. All specifications, plans, and tasks must be created and maintained using Spec-Kit Plus templates and workflows.

### V. Sequential Phase Completion
All phases must be completed in strict sequential order. No phase can be skipped or worked on simultaneously. Each phase must be completed and reviewed before moving to the next phase.

### VI. Agentic Development Workflow
The development workflow must follow the 5-step process: (1) Write Specification, (2) Generate Implementation Plan, (3) Break Plan into Tasks, (4) Implement using Claude Code, (5) Review & iterate via specs.

## Phase Progression

### Phase I — In-Memory Console App
- Python CLI application
- In-memory task storage
- Single user
- Basic CRUD functionality
- No persistence

### Phase II — Full-Stack Web Application
- Multi-user system
- FastAPI backend
- Next.js frontend
- Neon PostgreSQL
- JWT-based authentication (Better Auth)

### Phase III — AI Chatbot with MCP
- Natural language task management
- OpenAI Agents SDK
- MCP server exposing task tools
- Stateless backend with DB-backed conversations

### Phase IV — Local Kubernetes Deployment
- Dockerized services
- Helm charts
- Minikube deployment
- AI-assisted DevOps (kubectl-ai, kagent, Gordon)

### Phase V — Advanced Cloud & Event-Driven System
- Kafka-based architecture
- Dapr integration
- Recurring tasks, reminders
- Cloud deployment (AKS / GKE / OKE)
- CI/CD, monitoring, audit logs

## Quality Standards and Evaluation Focus

### Quality Standards
- Clean, readable, modular code
- Proper folder structure
- Meaningful specs history
- Clear documentation
- Reproducible setup

### Evaluation Focus
- Correct use of spec-driven development
- Quality of agent prompts
- Phase-by-phase discipline
- Architectural clarity
- Evolution across phases

## Governance

The constitution represents the highest authority for development practices. All development work must comply with these principles. Amendments require explicit documentation and approval process. All implementation must follow the defined agentic development workflow. This project demonstrates modern AI-native software engineering, not just a Todo application.

**Version**: 1.0.0 | **Ratified**: 2025-01-01 | **Last Amended**: 2025-12-27