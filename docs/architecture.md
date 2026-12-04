# CommerceIQ Architecture

## Project Overview

CommerceIQ is an AI-assisted e-commerce
customer support and operations application.

It helps customers retrieve order information,
understand return policies and create refund
proposals requiring human approval.

## Architecture Components

### 1. Frontend
Technology: React

Responsibilities:
- Customer chat interface
- Order information display
- Policy evidence display
- Approval interface

### 2. Core Backend
Technology: Java + Spring Boot

Responsibilities:
- Order management
- Customer management
- Business rules
- Refund proposals
- Approval management

### 3. AI Service
Technology: Python + FastAPI

Responsibilities:
- LLM communication
- Query classification
- RAG orchestration
- Tool selection
- Response generation

### 4. Database
Technology: PostgreSQL + pgvector

Responsibilities:
- Store orders
- Store conversations
- Store policy documents
- Store embeddings

## Important Design Decisions

- Java backend owns order data.
- Java backend enforces refund eligibility.
- AI service handles LLM orchestration.
- Sensitive actions require human approval.
- Model output is treated as untrusted input.