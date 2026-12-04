
# CommerceIQ API Design

This document describes the currently implemented API endpoints.

## 1. Java Core Backend

**Base URL:** `http://localhost:8080`

### Chat API

- Method: POST
- Endpoint: `/api/chat`
- Purpose: Receive a customer query and coordinate processing through the Python service.

Example request:

```json
{
  "message": "Can I return order A1042?"
}
```

## 2. Python AI and Order Service

**Base URL:** `http://localhost:8000`

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check service health |
| POST | `/ai/query` | Process a customer-support query |
| GET | `/orders/{order_id}` | Retrieve simulated order details |
| POST | `/llm/validate` | Validate structured model output |
| POST | `/tools/notify` | Execute an idempotent notification operation |

### Idempotency

The notification endpoint uses the `Idempotency-Key` request header to prevent duplicate execution for the same key.

## 3. Separate Refund Management API

**Base URL:** `http://127.0.0.1:8001`

The Day 10 refund API runs independently and is not included in the main four-service Docker Compose deployment.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/refund-proposals` | Create a refund proposal |
| POST | `/refund-proposals/{proposal_id}/approve` | Approve a proposal |
| POST | `/refund-proposals/{proposal_id}/reject` | Reject a proposal |
| POST | `/refund-proposals/{proposal_id}/execute` | Execute a simulated refund |
| GET | `/audit-logs` | Retrieve audit records |

Approval, rejection and execution operations use the demonstration `X-User-Role: admin` header.

This header is not a secure authentication mechanism.

## 4. Security Considerations

- Validate incoming request data.
- Validate order identifiers.
- Apply deterministic refund eligibility checks.
- Separate proposal creation from refund execution.
- Require approval before simulated execution.
- Restrict sensitive operations to the demonstration admin role.
- Record simulated refund operations in audit logs.
- Avoid exposing API keys and sensitive data in application logs.

## 5. API Limitations

- The active chat flow uses deterministic intent routing.
- The AI query endpoint is not currently connected to a live LLM or active RAG pipeline.
- The refund API is separate from the Java chat API.
- The current APIs use simulated data and do not perform real financial transactions.
- JWT authentication and production-grade authorization are not implemented.

## 6. Future API Improvements

Potential future endpoints include:

- Customer order history.
- Persistent refund proposal retrieval.
- Integrated refund approval from the frontend.
- Verified authentication and role-based authorization.
- Live LLM and RAG-based support responses.

These are proposed improvements, not currently implemented endpoints.
