# CommerceIQ — AI-Assisted E-Commerce Customer Support Platform

CommerceIQ is an AI-assisted e-commerce customer-support platform that helps customers with order tracking, return-related questions and refund policies.

Built using **React, Java Spring Boot, Python FastAPI and Docker**, the project demonstrates full-stack API integration, AI-service orchestration, policy evidence presentation, input validation, simulated refund safeguards, automated testing and containerization.

---

## Project Overview

E-commerce customers frequently need assistance with order status, returns and refund policies. CommerceIQ provides a unified chat interface where customers can ask questions and receive responses alongside relevant order information and policy evidence.

The project focuses on building a modular backend architecture while maintaining clear boundaries between AI orchestration, business logic and user-facing functionality.

## Key Features

- Interactive React-based customer-support chatbot.
- Java Spring Boot REST API for backend orchestration.
- Python FastAPI service for AI query handling and order lookup.
- Order details retrieved through backend API calls.
- Policy evidence displayed alongside AI responses.
- Request ID generation and propagation between services.
- Retry mechanism for simulated external-service failures.
- Pydantic-based structured response validation.
- Idempotent notification API.
- Separate simulated refund-management API.
- Refund eligibility checks with a seven-day return window.
- Human approval and rejection workflow in the refund API.
- Admin-role checks for refund operations.
- Structured JSON application logging.
- Audit logging for simulated refund execution.
- Automated evaluation dataset and test suite.
- Docker Compose-based local deployment.
- Nginx-based production-style React frontend.

## Tech Stack

| Layer | Technologies |
|---|---|
| Frontend | React, JavaScript, Vite, CSS |
| Frontend Web Server | Nginx |
| Core Backend | Java 25, Spring Boot 4.2 |
| HTTP Communication | Spring WebClient |
| AI Service | Python 3.14, FastAPI |
| Validation | Pydantic |
| Database | PostgreSQL 16, pgvector |
| Testing | pytest, HTTPX, FastAPI TestClient |
| Containerization | Docker, Docker Compose |

## System Architecture

CommerceIQ follows a multi-service architecture.

```mermaid
flowchart TD
    U[Customer Browser]

    U --> F[React Frontend + Nginx]

    F -->|POST /api/chat| J[Java Spring Boot]

    J -->|POST /ai/query| P[Python FastAPI]

    J -->|GET /orders/{order_id}| P

    P --> O[Simulated Order Data]

    P --> E[Policy Evidence]

    DB[(PostgreSQL + pgvector)]

    R[Separate Day 10 Refund API]

    R --> V[Refund Eligibility]

    V --> A[Proposal Approval / Rejection]

    A --> L[Audit Logs]
```

### Service Responsibilities

**1. React Frontend**

- Provides the customer-support chat interface.
- Captures customer questions.
- Displays AI responses, order details and policy evidence.
- Demonstrates refund approval state in the UI.

**2. Java Spring Boot**

- Exposes the `/api/chat` endpoint.
- Receives customer messages from React.
- Communicates with Python through Spring WebClient.
- Retrieves order details.
- Combines AI responses, order information and policy evidence.
- Propagates request IDs.

**3. Python FastAPI**

- Handles AI query requests.
- Provides order lookup functionality.
- Demonstrates retry and failure handling.
- Validates structured model output.
- Provides an idempotent notification endpoint.
- Exposes service health information.

**4. PostgreSQL + pgvector**

- Included as a Docker Compose service.
- Provides a database environment for persistence and vector-search experiments.
- The current active chat and order request path does not yet use this database.

**5. Separate Refund Management API**

- Checks refund eligibility.
- Creates simulated refund proposals.
- Supports approval and rejection.
- Restricts simulated refund execution to the admin role.
- Records simulated execution in audit logs.

The Day 10 refund API is currently separate from the four-service Docker Compose deployment.

---

## Project Structure

```text
commerceiq/
│
├── backend/
│   ├── src/
│   │   ├── main/
│   │   └── test/
│   ├── .mvn/
│   ├── pom.xml
│   ├── Dockerfile
│   └── .dockerignore
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── App.jsx
│   │   └── App.css
│   ├── Dockerfile
│   ├── nginx.conf
│   └── package.json
│
├── day10/
│   └── main.py
│
├── day12/
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── day15/
│   ├── evaluation_dataset.json
│   ├── evaluate.py
│   ├── results.json
│   ├── results.csv
│   ├── baseline_metrics.json
│   └── evaluation_notes.md
│
├── day16/
│   └── test_day10.py
│
├── day17/
│   └── security_checklist.md
│
├── docs/
│   ├── LOCAL_DEMO.md
│   ├── architecture.md
│   └── screenshots/
│
├── docker-compose.yml
├── .dockerignore
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Docker Desktop
- Docker Compose
- Git

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd commerceiq
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual repository URL.

### 2. Build and Start the Application

From the CommerceIQ root directory:

```bash
docker compose up --build -d
```

### 3. Verify Running Containers

```bash
docker compose ps
```

The Compose setup contains four services:

| Service | Host Port | Purpose |
|---|---:|---|
| Frontend | 5173 | React application served through Nginx |
| Java Backend | 8080 | Core REST API |
| Python AI Service | 8000 | AI query and order APIs |
| PostgreSQL | 5433 | Database service |

### 4. Access the Application

| Component | URL |
|---|---|
| CommerceIQ Frontend | http://localhost:5173 |
| Java Backend | http://localhost:8080 |
| Python FastAPI Swagger | http://localhost:8000/docs |
| Python Health Check | http://localhost:8000/health |

### 5. View Application Logs

```bash
docker compose logs -f
```

View logs for a specific service:

```bash
docker compose logs -f java-backend
```

### 6. Stop the Application

```bash
docker compose down
```

This stops the containers while preserving the named PostgreSQL volume.

---

## API Documentation and Examples

### 1. Java Chat API

**Endpoint**

```http
POST /api/chat
```

**URL**

```text
http://localhost:8080/api/chat
```

**Request**

```json
{
  "message": "Can I return order A1042?"
}
```

**Example Response**

```json
{
  "requestId": "generated-request-id",
  "intent": "return",
  "answer": "I found the relevant return policy. Your request can be reviewed for eligibility.",
  "order": {
    "id": "A1042",
    "product": "Wireless Mouse",
    "status": "Delivered"
  },
  "evidence": {
    "source": "Return Policy",
    "section": "Section 2",
    "text": "Eligible products can be returned within 7 days of delivery, subject to the applicable return conditions."
  },
  "approvalStatus": "pending"
}
```

### 2. Python Order Lookup API

**Endpoint**

```http
GET /orders/{order_id}
```

**Example**

```bash
curl http://localhost:8000/orders/A1042
```

### 3. Python AI Query API

**Endpoint**

```http
POST /ai/query
```

**Example**

```bash
curl -X POST http://localhost:8000/ai/query \
-H "Content-Type: application/json" \
-d '{"message":"Can I return order A1042?"}'
```

### 4. Python LLM Validation API

**Endpoint**

```http
POST /llm/validate
```

Accepts a JSON-encoded model response and validates it against the expected Pydantic schema.

### 5. Python Notification API

**Endpoint**

```http
POST /tools/notify
```

Uses an `Idempotency-Key` request header to prevent duplicate notification execution for the same key.

### 6. Separate Refund Management API

The Day 10 refund API can be started locally from the CommerceIQ root:

```bash
python day10/main.py
```

It runs on:

```text
http://127.0.0.1:8001
```

Available endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/refund-proposals` | Create refund proposal |
| POST | `/refund-proposals/{proposal_id}/approve` | Approve proposal |
| POST | `/refund-proposals/{proposal_id}/reject` | Reject proposal |
| POST | `/refund-proposals/{proposal_id}/execute` | Execute simulated refund |
| GET | `/audit-logs` | Retrieve audit logs |

The approval, rejection and execution operations require the demonstration `X-User-Role: admin` header.

This is a separate API and is not currently wired into the React approval buttons or Java chat workflow.

---

## Testing

CommerceIQ includes an automated Python test suite for refund business rules and API behavior.

### Install Testing Dependencies

```bash
pip install fastapi uvicorn pydantic pytest httpx
```

### Run Tests

```bash
python -m pytest day16 -v
```

### Verified Test Results

**34 tests passed, 0 failed.**

The test coverage includes:

- Valid and invalid order IDs.
- Refund eligibility checks.
- Seven-day return-window boundary.
- Already-refunded order prevention.
- Refund proposal creation.
- Approval and rejection.
- Prevention of unauthorized refund execution.
- Prevention of execution without approval.
- API integration tests.
- Audit-log verification.
- Structured logging verification.

---

## Evaluation Results

A representative evaluation dataset containing 12 customer queries was used to assess the integrated chat API.

The dataset includes:

- 3 return-related questions.
- 3 refund-related questions.
- 3 order-status questions.
- 3 unsupported questions.

### Recorded Local Baseline

| Metric | Result |
|---|---:|
| Total Test Cases | 12 |
| API Success Rate | 100% |
| Task Completion Rate | 100% |
| Evidence Match Rate | 100% |
| Order Lookup Success Rate | 100% |
| Average Latency | 124.90 ms |

The evidence-match calculation covers the six return/refund cases for which policy evidence is expected. Order-status and unsupported queries are not required to return policy evidence.

These figures represent one local evaluation run on a small, manually created dataset. They are not production accuracy, retrieval-quality or performance guarantees.

---

## Observability and Security

The project includes:

- Structured JSON application logs.
- Request ID propagation between backend services.
- Input validation for order IDs and API requests.
- Refund eligibility checks.
- Admin-role checks in the separate refund API.
- Audit records for simulated refund execution.
- `.gitignore` rules for sensitive and generated files.

Security limitations:

- The `X-User-Role` header is a demonstration mechanism and is not verified authentication.
- JWT-based authentication is not implemented.
- Rate limiting is not implemented.
- Production-grade secret management and log retention are not configured.
- The local PostgreSQL credentials are demonstration-only.

---

## Engineering Trade-offs

**Separation of responsibilities**

Java acts as the core backend and coordinates requests, while Python handles AI-service and order-service endpoints.

**Simulated data**

Mock order records and deterministic policy responses make the project reproducible without requiring an external e-commerce platform.

**Separate refund service**

The refund API demonstrates eligibility rules and safe approval boundaries independently from the integrated chat flow.

**Docker Compose**

Docker Compose provides a repeatable local environment containing the frontend, Java backend, Python service and PostgreSQL.

**Production-style frontend**

React is built into static assets and served using Nginx rather than running the Vite development server in the final frontend container.

---

## Known Limitations

The following are important boundaries of the current implementation:

1. The active `/ai/query` endpoint uses deterministic keyword-based routing and static policy evidence. It is not currently connected to a live LLM and RAG retrieval pipeline.
2. PostgreSQL + pgvector is available in Docker Compose but is not connected to the active chat/order request path.
3. The current React approval and rejection buttons update frontend state only. They do not call the separate Day 10 refund API.
4. The Day 10 refund API runs separately and is not included in the four-service Compose deployment.
5. The `X-User-Role` header is a simulated authorization mechanism, not production authentication.
6. Order records, refund proposals and audit data are stored in in-memory Python data structures and are not persistent across application restarts.
7. Refund execution is simulated. No actual payment provider or financial transaction is involved.
8. The project is intended as a local portfolio prototype, not a production-ready e-commerce support system.

---

## Future Improvements

- Integrate live LLM-based intent classification and RAG retrieval into the active chat workflow.
- Connect PostgreSQL and pgvector to the retrieval pipeline.
- Connect Java and React to the actual refund proposal, approval and rejection APIs.
- Implement verified JWT authentication and role-based authorization.
- Add persistent storage for orders, proposals and audit records.
- Introduce rate limiting and production-grade security.
- Expand evaluation with a larger dataset and semantic retrieval metrics.
- Add cloud deployment and production monitoring.

---

## Screenshots

### Customer Support Dashboard
![CommerceIQ Dashboard](docs/screenshots/dashboard.png)

### Docker Compose Services
![Docker Services](docs/screenshots/docker-services.png)

### Automated Test Results
![Test Results](docs/screenshots/test-results.png)

### Evaluation Results
![Evaluation Results](docs/screenshots/evaluation.png)

Project screenshots will be maintained in `docs/screenshots/`.

Recommended screenshots:

1. CommerceIQ customer-support dashboard.
2. Docker Compose showing all four running services.
3. Automated test results showing 38 passed.
4. Day 15 evaluation report.

---

## Project Status

CommerceIQ is a working local portfolio prototype demonstrating full-stack integration, API orchestration, simulated refund safeguards, automated testing, structured logging, evaluation and Docker-based containerization.

The repository documents both implemented functionality and remaining integration work so that its capabilities and limitations are clear.

**Built as part of a 21-Day AI-Native Software Engineering learning and development project.**