
# CommerceIQ Architecture

## 1. Project Overview

CommerceIQ is an AI-assisted e-commerce customer-support prototype that helps customers with order-status queries, return-related questions and refund policies.

The application uses a React frontend, Java Spring Boot backend and Python FastAPI service. It also includes a separate simulated refund-management API and a PostgreSQL + pgvector container for database and vector-search experiments.

The project demonstrates full-stack API communication, structured validation, failure handling, controlled operations, automated testing and containerization.

## 2. System Architecture

```mermaid
flowchart TD
    U[Customer Browser]
    F[React Frontend + Nginx]
    J[Java Spring Boot Backend]
    P[Python FastAPI Service]
    O[Mock Order Data]
    E[Static Policy Evidence]
    DB[(PostgreSQL + pgvector)]
    R[Separate Day 10 Refund API]
    V[Refund Eligibility Rules]
    A[Approval / Rejection]
    L[In-memory Audit Logs]

    U --> F
    F -->|POST /api/chat| J
    J -->|POST /ai/query| P
    J -->|GET /orders/order_id when needed| P
    P --> O
    P --> E

    DB -. Not connected to active chat flow .-> P

    R --> V
    V --> A
    A --> L
```

## 3. Architecture Components

### 3.1 React Frontend

**Technology:** React, JavaScript, Vite, CSS and Nginx.

Responsibilities:
- Provides the customer-support chat interface.
- Captures customer queries.
- Displays responses, order details and policy evidence.
- Demonstrates approval and rejection states in the UI.

The frontend is built into static assets and served through Nginx in the Docker deployment.

### 3.2 Java Core Backend

**Technology:** Java 25 and Spring Boot 4.2.

Responsibilities:
- Exposes the `POST /api/chat` endpoint.
- Receives customer messages from React.
- Communicates with the Python service using Spring WebClient.
- Coordinates AI query processing and order information retrieval.
- Combines the relevant response information.
- Handles request ID propagation.

The Java service currently acts as the main API orchestration layer.

### 3.3 Python AI and Order Service

**Technology:** Python 3.14 and FastAPI.

Responsibilities:
- Provides the `/ai/query` endpoint.
- Performs deterministic keyword-based intent routing in the active chat workflow.
- Provides simulated order lookup through `/orders/{order_id}`.
- Returns static policy evidence for supported return and refund queries.
- Demonstrates retry handling for temporary service failures.
- Validates structured data using Pydantic.
- Provides an idempotent notification endpoint.
- Exposes a health-check endpoint.

**Important:** The active chat endpoint currently uses deterministic routing and static evidence. It is not connected to a live LLM or the earlier RAG retrieval pipeline.

### 3.4 PostgreSQL and pgvector

**Technology:** PostgreSQL 16 and pgvector.

Responsibilities:
- Provides a containerized PostgreSQL database environment.
- Supports earlier database and vector-search experiments.

The database is included in Docker Compose but is not currently connected to the active chat or order-processing request path.

### 3.5 Separate Refund Management API

**Technology:** Python and FastAPI.

The Day 10 refund API runs separately from the main Docker Compose application.

Responsibilities:
- Validates order IDs.
- Checks deterministic refund eligibility.
- Enforces the seven-day return window.
- Prevents duplicate refund execution.
- Creates refund proposals.
- Supports approval and rejection.
- Restricts simulated execution using an admin-role check.
- Records simulated refund activity in audit logs.

The API uses in-memory data and the demonstration `X-User-Role` header. It is not integrated with the React approval buttons or Java chat workflow.

## 4. Active Chat Request Sequence

```mermaid
sequenceDiagram
    actor Customer
    participant React as React Frontend
    participant Java as Java Spring Boot
    participant Python as Python FastAPI

    Customer->>React: Submit customer query
    React->>Java: POST /api/chat
    Java->>Python: POST /ai/query
    Python->>Python: Determine query intent
    Python->>Python: Prepare response and evidence
    Python-->>Java: Return query result

    opt Order details required
        Java->>Python: GET /orders/{order_id}
        Python-->>Java: Return simulated order data
    end

    Java->>Java: Assemble API response
    Java-->>React: Return response
    React-->>Customer: Display answer and order information
```

## 5. Refund Management Workflow

The refund API is separate from the active chat workflow.

1. A refund proposal is submitted with an order ID.
2. The API validates the order and checks eligibility.
3. A proposal is created in a pending state.
4. An authorized administrator can approve or reject it.
5. Execution is permitted only after approval and the admin-role check.
6. The simulated execution is recorded in audit logs.

No actual payment or financial transaction occurs.

## 6. Important Design Decisions

- React handles the presentation layer.
- Java handles the core chat API orchestration.
- Python provides the AI-query and simulated order endpoints.
- Refund eligibility uses deterministic application logic.
- Sensitive refund execution is separated from proposal creation.
- Input validation is performed before application operations.
- Temporary service failures are handled using retries.
- PostgreSQL + pgvector is retained as an experimental database component.
- The implementation documents incomplete integrations explicitly.

## 7. Current Limitations

- Active chat routing is deterministic rather than live LLM-based.
- The active chat service does not use the RAG retrieval pipeline.
- PostgreSQL is not connected to the active chat workflow.
- Refund management is not integrated into the main frontend and Java backend.
- The React approval interface only demonstrates frontend state changes.
- Order and refund data are stored in in-memory structures.
- The admin-role header is not production-grade authentication.
- No real payment integration is implemented.

## 8. Future Improvements

- Integrate live LLM-based intent classification and response generation.
- Connect the active chat flow to the RAG pipeline.
- Integrate PostgreSQL and pgvector with policy retrieval.
- Connect the refund API to the Java backend and React interface.
- Implement verified authentication and authorization.
- Add persistent database storage.
- Introduce production monitoring and cloud deployment.
