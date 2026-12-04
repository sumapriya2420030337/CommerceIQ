# CommerceIQ API Design

Base URL:
http://localhost:8080/api/v1

## 1. Order Management

### Get Order

Method: GET

Endpoint:
/orders/{order_id}

Purpose:
Retrieve order details.

### Get Customer Orders

Method: GET

Endpoint:
/customers/{customer_id}/orders

Purpose:
Retrieve all orders belonging to a customer.

## 2. Customer Support

### Create Support Query

Method: POST

Endpoint:
/support/queries

Purpose:
Submit a customer support question.

## 3. AI Service

Base URL:
http://localhost:8000/api/v1

### Classify Query

Method: POST

Endpoint:
/ai/classify

Purpose:
Classify customer messages.

### Generate Answer

Method: POST

Endpoint:
/ai/answer

Purpose:
Generate an AI-assisted response.

## 4. Refund Management

### Create Refund Proposal

Method: POST

Endpoint:
/refunds/proposals

Purpose:
Create a refund proposal after eligibility checks.

### Get Refund Proposal

Method: GET

Endpoint:
/refunds/{refund_id}

Purpose:
Retrieve proposal details.

### Update Approval

Method: PATCH

Endpoint:
/refunds/{refund_id}/approval

Purpose:
Approve or reject a refund proposal.

## Security

- Validate incoming requests.
- Authenticate users.
- Enforce authorization.
- Validate order ownership.
- Never execute refunds without approval.