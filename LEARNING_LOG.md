# AI Engineering Learning Journal

# Day 1 – LLM Foundations

## Concepts Learned
- Large Language Models (LLMs).
- API communication and integration.
- Messages and roles (system, user, assistant, tool).
- Tokens and token usage.
- Temperature and response randomness.
- Latency and API response time.
- Hosted LLMs and their role in software applications.

## Practical Implementation
- Integrated Groq API using Python.
- Used environment variables to securely store the API key.
- Generated customer-support responses using an LLM.
- Inspected API responses and token usage.
- Experimented with prompts and observed how different inputs influenced model responses.

## Problems Encountered
- Understanding different message roles and their responsibilities.
- Initial model ID error (404 Model Not Found), resolved by switching to an available model.
- Understanding how API requests and responses are structured.

## What I Understood
- How LLMs are useful in software applications.
- How to integrate a hosted LLM into a Python project using an API.
- How system and user messages influence model behaviour.
- How prompts and model responses can influence application behaviour and decision-making.
- How tokens affect API usage and why latency matters.
- Why LLM-generated information needs to be verified before being used for business decisions.

## Interview Takeaway

An LLM API allows an application to send structured messages to a hosted language model and receive generated responses, which can then be processed and used within the application.

---

# Day 2 – Structured Outputs & Data Validation

## Concepts Learned
- JSON and its structure (objects, keys, values, arrays, data types).
- JSON Schema and defining expected data structures.
- Enum and Literal types for restricting values to predefined options.
- Structured Outputs and schema-constrained LLM responses.
- Pydantic models and data validation.
- JSON parsing using `json.loads()`.
- Strict validation using `ConfigDict` (`extra="forbid"`, `strict=True`).
- Difference between syntactically valid JSON and semantically correct data.

## Practical Implementation
- Created a Pydantic `CustomerQuery` model with intent, sentiment, priority, and human approval fields.
- Defined a JSON Schema with required properties, enums, data types, and `additionalProperties: false`.
- Integrated Groq Structured Outputs using the GPT-OSS-20B model.
- Extracted and parsed LLM responses into Python dictionaries.
- Validated the generated data using Pydantic.
- Tested the classifier with different customer-support queries, including refund requests and order-status enquiries.
- Generated structured JSON responses without changing the schema for different customer inputs.

## Problems Encountered
- Initial JSON Schema error (400 Bad Request) because `additionalProperties: false` and all required fields were missing.
- Incomplete JSON Schema definition, which was resolved by defining all four fields.
- Missing `data` variable during Pydantic validation, resolved by parsing the response using `json.loads()`.
- Duplicate environment loading, cleaned up to use the existing parent-folder `.env` file.

## What I Understood
- How JSON Schema defines the expected structure and constraints of data.
- How Structured Outputs constrain LLM responses to a predefined schema.
- How Enum and Literal types restrict values to predefined choices.
- How Pydantic validates AI-generated data before it is used by an application.
- How to extract, parse, and validate LLM responses in Python.
- Why structured output does not necessarily guarantee correct classification or business decisions.
- How the same classification pipeline can process different customer queries without modifying the schema.

## Interview Takeaway

Structured Outputs allow an LLM to generate responses that follow a predefined JSON Schema. JSON parsing converts the generated response into Python objects, while Pydantic validates the data types, required fields, and permitted values before the application uses the result. This makes LLM integration more predictable and reliable in backend applications.

---

# Day 3 – Function Calling

## Concepts Learned
- Function Calling.
- Tool Schemas.
- Function parameters and arguments.
- Tool execution.
- Tool results.
- Argument validation.
- Error handling.
- Difference between an LLM requesting a tool and the application executing it.
- Tool-calling workflow and multi-step LLM interactions.

## Practical Implementation
- Created a mock order database.
- Implemented `get_order(order_id)` to retrieve order information.
- Defined a tool schema describing the function name, purpose, parameters, and expected argument types.
- Integrated Groq Function Calling.
- Sent customer queries to the LLM and allowed it to determine when the order retrieval function was required.
- Extracted the tool call and its arguments from the model response.
- Parsed and validated tool arguments before execution.
- Executed the corresponding Python function using the extracted arguments.
- Returned tool execution results to the LLM using the appropriate tool message.
- Tested valid and invalid order IDs.
- Observed how the LLM used the returned tool results to generate customer-facing responses.

## Problems Encountered
- Understanding that defining a tool schema does not automatically execute the corresponding Python function.
- Understanding the separation between the LLM requesting a function and the application executing it.
- Handling the extraction and parsing of function arguments from the model response.
- Understanding how tool execution results must be sent back to the LLM for generating the final response.
- Handling invalid order IDs and ensuring the application responds appropriately.

## What I Understood
- Function Calling allows an LLM to request predefined application functions when external information or actions are required.
- Tool schemas describe the available functions and their expected parameters.
- The LLM decides when a tool is relevant and generates structured arguments for the requested function.
- The application is responsible for validating arguments and executing the actual Python function.
- The function result is returned to the LLM, which can use that information to generate a final response.
- The LLM does not directly execute Python code or access the database simply because a tool is defined.
- Error handling is important when functions receive invalid arguments or return unsuccessful results.
- Function Calling connects LLM reasoning with real application functionality.

## Interview Takeaway

Function Calling allows an LLM to request predefined application functions using structured arguments. The application validates the arguments, executes the function and returns its result to the LLM. This enables LLM-powered applications to interact with databases, APIs and other external systems instead of relying only on generated text.

---

# Day 4 – Project Setup and API Design

## Concepts Learned
- Software architecture.
- Separation of concerns.
- APIs and REST architecture.
- HTTP methods (GET, POST, PUT, PATCH, DELETE).
- API endpoints.
- Request and response bodies.
- Path and query parameters.
- HTTP status codes.
- API contracts.
- API versioning.
- Idempotency.
- Monolithic vs microservices architecture.
- Layered architecture.
- Data Transfer Objects (DTOs).
- Data ownership.
- Communication between frontend, backend, AI services and databases.

## Practical Implementation
- Created the CommerceIQ project structure.
- Created sample order data.
- Documented the system architecture.
- Designed initial API endpoints.
- Documented API contracts, including request parameters, expected responses and HTTP methods.
- Organized the project to maintain separation between different application responsibilities.
- Created the project README.
- Established the initial structure for integrating AI capabilities into the commerce application.

## Problems Encountered
- Understanding how to divide the application into independent components with clearly defined responsibilities.
- Distinguishing between API endpoints, HTTP methods, request bodies and response bodies.
- Understanding how frontend, backend, AI services and databases communicate.
- Understanding where business logic and data validation should be placed within a layered architecture.
- Identifying which component should own and manage specific application data.
- Understanding the importance of defining API contracts before implementing the complete application.

## What I Understood
- Software architecture defines how different components of an application are organized and communicate.
- Separation of concerns ensures that each component has a clearly defined responsibility.
- REST APIs provide standardized communication between different application components.
- HTTP methods define the type of operation performed on a resource.
- API contracts establish consistent expectations between service consumers and providers.
- Path parameters identify specific resources, whereas query parameters are commonly used for filtering, sorting and pagination.
- HTTP status codes communicate the outcome of API requests.
- API versioning helps introduce changes without unnecessarily breaking existing clients.
- Idempotency ensures that repeating certain requests does not produce additional unintended effects.
- Layered architecture separates responsibilities such as API handling, business logic and data access.
- DTOs define the structure of data exchanged between application layers or services.
- Clear data ownership helps prevent inconsistent updates and conflicting responsibilities.

## Interview Takeaway

Software architecture defines how application components are organized and communicate. API contracts establish consistent communication between services, while separation of concerns makes applications easier to maintain, test and scale.

---

# Day 5 – Embeddings and Semantic Search

## Concepts Learned
- Text embeddings.
- Vector representations of text.
- Vector dimensions.
- Embedding models.
- Semantic similarity.
- Cosine similarity.
- Semantic search vs keyword search.
- Top-K retrieval.
- Sentence Transformers.
- Numerical operations using NumPy.
- Vector-based information retrieval.

## Practical Implementation
- Created a policy knowledge base using JSON.
- Used Sentence Transformers for embedding generation.
- Integrated a pre-trained embedding model to convert text into numerical vectors.
- Generated 384-dimensional embeddings for the policy documents.
- Used NumPy to store and process embedding vectors.
- Implemented cosine similarity to calculate the similarity between customer queries and stored policies.
- Built a `semantic_search()` function.
- Converted incoming customer queries into embeddings using the same embedding model.
- Compared query embeddings against stored policy embeddings.
- Implemented Top-K retrieval to return the most relevant policies.
- Tested multiple customer queries to observe how semantic search retrieves relevant information even when the wording differs.

## Problems Encountered
- Understanding how text is converted into numerical vectors while preserving semantic meaning.
- Differentiating embedding generation from similarity calculation.
- Understanding why the same embedding model must be used for both stored documents and incoming queries.
- Understanding how cosine similarity identifies semantically related text.
- Understanding how similarity scores are used to rank search results.
- Understanding how Top-K retrieval limits the number of results returned.

## What I Understood
- Embeddings convert text into numerical vectors that represent semantic information.
- Similar sentences or documents generally have embeddings that are closer in vector space.
- Embedding models allow applications to search based on meaning rather than exact keyword matches.
- Cosine similarity measures the similarity between two vectors by comparing their directions.
- A higher cosine similarity score generally indicates greater semantic similarity.
- Semantic search involves converting both stored documents and incoming queries into embeddings and comparing their vectors.
- The same embedding model should be used to maintain compatible vector representations.
- Top-K retrieval returns the most relevant results instead of returning the entire knowledge base.
- Embeddings and semantic search are useful for retrieving relevant information from large collections of documents.
- Semantic search can be used as a foundation for Retrieval-Augmented Generation (RAG), where relevant documents are retrieved and supplied to an LLM as context.

## What I Need to Revise
- How embedding models learn meaningful vector representations.
- How cosine similarity is mathematically calculated.
- Difference between cosine similarity, Euclidean distance and dot product.
- How vector dimensions affect embedding representations.
- Difference between semantic search and traditional keyword search.
- How Top-K retrieval ranks and selects relevant documents.
- How vector databases store and retrieve embeddings.
- How semantic search fits into a complete RAG pipeline.

## Interview Takeaway

Embeddings convert text into numerical vector representations that capture semantic meaning. Semantic search uses these vectors and similarity measures such as cosine similarity to retrieve relevant information based on meaning rather than exact keyword matches. Top-K retrieval selects the most relevant results, making embeddings an important foundation for semantic search and RAG-based applications.
# Day 6 – Retrieval-Augmented Generation (RAG)

## Concepts Learned
- Retrieval-Augmented Generation (RAG).
- RAG architecture and workflow.
- Document loading and preprocessing.
- Text chunking and overlapping chunks.
- Metadata associated with document chunks.
- Embedding generation.
- Vector similarity search.
- Top-K retrieval.
- Context construction.
- Source attribution.
- Difference between retrieval and generation.

## Practical Implementation
- Created a RAG retrieval pipeline for CommerceIQ.
- Loaded and cleaned policy documents from JSON.
- Implemented text chunking with 80-character chunks and 15-character overlap.
- Added metadata to individual document chunks.
- Used Sentence Transformers (`all-MiniLM-L6-v2`) for embedding generation.
- Generated 384-dimensional embeddings.
- Used NumPy for vector processing.
- Implemented cosine similarity for semantic retrieval.
- Created a Top-K retrieval mechanism to retrieve relevant policy chunks.
- Implemented context construction using retrieved documents.
- Added source attribution to identify the original policy documents.
- Tested the retrieval pipeline with 10 customer-support questions.

## Problems Encountered
- Understanding the complete RAG pipeline and the relationship between retrieval and generation.
- Understanding why documents need to be divided into smaller chunks.
- Understanding how overlapping chunks help preserve contextual information.
- Understanding the relationship between embeddings and vector similarity.
- Understanding how retrieved documents are converted into context for an LLM.
- Differentiating between retrieving relevant information and generating an answer.

## What I Understood
- RAG combines information retrieval with LLM-based response generation.
- Document chunking makes large documents easier to retrieve efficiently.
- Overlapping chunks help preserve information across chunk boundaries.
- Embeddings represent document chunks as numerical vectors.
- Semantic retrieval identifies relevant information based on meaning.
- Top-K retrieval selects the most relevant chunks for a query.
- Retrieved information is supplied to an LLM as context.
- Source attribution helps identify where retrieved information originated.
- RAG helps reduce unsupported responses by grounding generation in retrieved information.

## Interview Takeaway

Retrieval-Augmented Generation combines semantic retrieval and LLM generation. Documents are divided into chunks, converted into embeddings and stored for similarity search. Relevant chunks are retrieved for a customer query and supplied as context to an LLM to generate grounded responses.

---

# Day 7 – Vector Databases with PostgreSQL and pgvector

## Concepts Learned
- Vector databases.
- PostgreSQL.
- pgvector extension.
- Persistent vector storage.
- Vector dimensions.
- Database tables and schemas.
- SQL queries for vector similarity search.
- Cosine distance.
- Database connections.
- Environment variables.
- Docker containers.
- Difference between in-memory vector storage and persistent vector storage.

## Practical Implementation
- Set up PostgreSQL with pgvector using Docker.
- Created a Docker container named `commerceiq-pgvector`.
- Configured PostgreSQL to run on port 5433.
- Enabled the pgvector extension.
- Created a database table for storing policy chunks and their embeddings.
- Defined a 384-dimensional vector column using `VECTOR(384)`.
- Generated embeddings using the existing Sentence Transformers model.
- Stored policy text, metadata and embeddings in PostgreSQL.
- Connected Python to PostgreSQL using `psycopg`.
- Used the pgvector integration for vector operations.
- Implemented database-based similarity retrieval using SQL cosine distance.
- Integrated persistent vector retrieval into the CommerceIQ project.
- Verified that stored vectors remained available across application restarts.
- Added optional reindexing functionality.

## Problems Encountered
- Understanding how Docker containers run database services.
- Understanding the purpose of port mapping between the host and container.
- Understanding how PostgreSQL stores vector embeddings.
- Understanding the difference between storing vectors in NumPy and storing them in a database.
- Understanding SQL-based vector similarity retrieval.
- Configuring Python database connections and environment variables.

## What I Understood
- Vector databases store numerical embeddings along with their associated documents.
- PostgreSQL can support vector operations through the pgvector extension.
- Docker provides an isolated environment for running PostgreSQL.
- `VECTOR(384)` specifies a vector containing 384 dimensions.
- Cosine distance can be used to retrieve semantically similar vectors.
- SQL allows applications to retrieve relevant document chunks directly from the database.
- Persistent storage prevents embeddings from being lost when the Python application restarts.
- Database-backed retrieval is more suitable for larger applications than temporary in-memory storage.

## Interview Takeaway

pgvector extends PostgreSQL with vector storage and similarity search capabilities. It allows applications to store embeddings alongside structured data and retrieve semantically similar documents using SQL queries, making it useful for building persistent RAG systems.

---

# Day 8 – RAG Quality and LLM Integration

## Concepts Learned
- End-to-end RAG pipeline.
- LLM integration with retrieved context.
- Grounded response generation.
- Prompt engineering.
- Context grounding.
- Retrieval quality.
- Top-K retrieval.
- Source attribution.
- Hallucination reduction.
- Temperature and response consistency.
- RAG testing and evaluation.

## Practical Implementation
- Created the Day 8 RAG application.
- Reused the PostgreSQL connection and pgvector retrieval functionality from Day 7.
- Integrated `get_connection()`, `retrieve_chunks()` and `build_context()` functions.
- Implemented Top-3 document retrieval for customer queries.
- Connected the retrieval pipeline to the Groq API.
- Integrated the `openai/gpt-oss-20b` model.
- Configured the model temperature to 0.2.
- Designed prompts instructing the LLM to answer using only the retrieved policy information.
- Passed retrieved policy chunks as context to the LLM.
- Generated customer-support responses using retrieved information.
- Displayed retrieved sources alongside generated answers.
- Tested different customer-support scenarios, including:
  - Return policy questions.
  - Damaged product complaints.
  - Electronics-related queries.
  - Refund questions.
  - Unknown or unsupported queries.
- Observed how retrieved context influenced generated responses.

## Problems Encountered
- Understanding how retrieval and generation work together.
- Understanding how to pass retrieved documents into an LLM prompt.
- Understanding why the LLM should be restricted to retrieved policy information.
- Differentiating between retrieval quality and response quality.
- Understanding how temperature influences response generation.
- Handling questions for which relevant policy information may not be available.

## What I Understood
- Retrieval alone does not generate a customer-facing answer.
- An LLM uses retrieved documents as context to generate natural-language responses.
- Top-K retrieval determines how many relevant document chunks are supplied to the model.
- Grounded prompts help reduce unsupported answers.
- Source attribution improves the traceability of generated responses.
- Lower temperature generally makes responses more consistent.
- RAG quality depends on both retrieving relevant information and generating accurate responses.
- Unsupported questions require careful handling rather than fabricated policy information.

## What I Need to Revise
- Difference between retrieval accuracy and generation quality.
- How to evaluate a complete RAG pipeline.
- Precision and Recall in information retrieval.
- How chunk size and Top-K values influence retrieval.
- How to identify hallucinations in generated responses.
- How to implement systematic RAG evaluation using test datasets.

## Interview Takeaway

A complete RAG system retrieves relevant documents from a vector database and supplies them to an LLM as context. The model generates responses grounded in the retrieved information. Retrieval quality, prompt design, context relevance and source attribution all contribute to the reliability of the system.

---

# Day 9 – Bounded Agent Workflow

## Concepts Learned
- AI agent architecture.
- Bounded agent workflows.
- Intent classification.
- Deterministic workflows.
- Tool selection and execution.
- Order retrieval.
- Policy retrieval.
- Explicit application state.
- Separation of LLM reasoning and backend execution.
- Workflow validation.
- Unit testing of agent workflows.

## Practical Implementation
- Created a bounded agent workflow for CommerceIQ.
- Implemented the workflow: Classify → Retrieve → Call Tool → Respond.
- Created a mock order database.
- Added sample orders A1042 and A1043.
- Implemented `get_order()` for retrieving order information.
- Reused policy retrieval functionality from the RAG pipeline.
- Implemented intent classification for customer queries.
- Added order-status handling.
- Connected order retrieval and policy retrieval to the agent workflow.
- Implemented explicit state management for workflow execution.
- Generated customer-facing responses using retrieved order and policy information.
- Tested different customer-support queries.
- Created 8 unit tests to validate workflow functionality.
- Corrected intent classification to recognize the phrase "status of order".

## Problems Encountered
- Understanding how to combine classification, retrieval and tool execution into one workflow.
- Understanding how to decide which tool should be called for a customer query.
- Handling different customer intents.
- Handling unsupported or invalid order requests.
- Identifying why certain order-status phrases were not recognized by the classifier.
- Updating the intent classification keywords to support additional customer query patterns.

## What I Understood
- An AI agent combines reasoning with application functionality to complete tasks.
- A bounded workflow restricts the agent to predefined steps and supported actions.
- Intent classification identifies the type of customer request.
- Retrieval provides relevant policy information.
- Tools allow the agent to interact with application data and backend functionality.
- Explicit state helps maintain control over workflow execution.
- Deterministic backend logic is important for reliable business operations.
- Unit tests help verify that different workflow paths behave as expected.
- Bounded workflows provide more predictable behavior than unrestricted agent execution.

## Interview Takeaway

A bounded AI agent follows a predefined workflow to complete customer tasks. It classifies user intent, retrieves relevant information, executes appropriate tools and generates a response. Explicit state management and deterministic backend logic make the workflow more predictable, testable and reliable.

---

# Day 10 – Safe Tool Execution and Human Approval

## Concepts Learned
- Safe tool execution.
- Read tools vs write tools.
- Input validation.
- Authentication and authorization.
- Role-based access control.
- Human-in-the-loop approval.
- Refund eligibility validation.
- Refund proposals.
- Controlled action execution.
- Audit logging.
- Duplicate action prevention.
- Idempotency.
- HTTP status codes (200, 400 and 403).

## Practical Implementation
- Created a safe refund management module for CommerceIQ.
- Implemented order ID validation.
- Created deterministic refund eligibility checks.
- Added checks for invalid orders, expired return windows and already-refunded orders.
- Implemented refund proposal generation.
- Created proposal approval and rejection endpoints.
- Implemented controlled refund execution.
- Added an approval requirement before executing refunds.
- Implemented an admin-role check using the `X-User-Role` request header.
- Prevented customers from directly executing refunds.
- Added duplicate refund prevention.
- Implemented audit logging for refund-related actions.
- Created FastAPI REST endpoints:
  - `POST /refund-proposals`
  - `POST /refund-proposals/{proposal_id}/approve`
  - `POST /refund-proposals/{proposal_id}/reject`
  - `POST /refund-proposals/{proposal_id}/execute`
  - `GET /audit-logs`
- Tested valid and invalid refund scenarios using Swagger UI.
- Created 7 unit tests covering refund proposal creation, invalid orders, approval requirements, unauthorized execution, successful execution, expired return windows and already-refunded orders.

## Problems Encountered
- Understanding the difference between proposing an action and executing it.
- Understanding why sensitive operations require explicit approval.
- Handling unauthorized refund execution.
- Understanding the purpose of HTTP 403 Forbidden.
- Correctly entering proposal IDs in Swagger path parameters.
- Understanding why the order request JSON must be entered in the proposal endpoint rather than the execution endpoint.
- Verifying that refund execution cannot happen without prior approval.

## What I Understood
- Read tools retrieve information, whereas write tools modify application state.
- LLM-generated arguments should be validated before backend execution.
- Authentication verifies identity, whereas authorization determines permissions.
- Human-in-the-loop approval introduces human control over sensitive operations.
- Refund eligibility should be determined using deterministic business rules.
- A refund proposal is different from an executed refund.
- Only authorized users should be allowed to execute sensitive actions.
- Audit logs provide a record of important application operations.
- Duplicate action prevention helps avoid unintended repeated transactions.
- AI agents should not autonomously execute sensitive business operations without appropriate safeguards.

## Interview Takeaway

Safe tool execution ensures that AI agents interact with backend systems through validated and controlled operations. Sensitive actions such as refunds should require eligibility checks, explicit approval, authorization and audit logging before execution.

---

# Day 11 – Conversation State Management

## Concepts Learned
- Conversation state management.
- Conversation history.
- Conversation IDs.
- Multi-turn conversations.
- State persistence.
- Context management.
- Pending intent management.
- Order ID extraction.
- Intent classification.
- Tool outcome storage.
- Handling missing information.
- Handling ambiguous requests.
- JSON-based persistence.

## Practical Implementation
- Created a multi-turn conversation management system for CommerceIQ.
- Created a separate Day 11 application using FastAPI.
- Implemented unique conversation ID generation using UUID.
- Created a conversation history structure with user and assistant messages.
- Implemented conversation state containing intent, order ID, pending information and tool results.
- Created JSON-based persistent storage for conversations.
- Implemented conversation loading and saving functionality.
- Added order ID extraction using regular expressions.
- Implemented rule-based intent classification.
- Created an order lookup function using mock order data.
- Implemented pending intent management when an order ID is missing.
- Added follow-up question handling using previously stored tool results.
- Implemented conversation isolation using conversation IDs.
- Created REST API endpoints:
  - `POST /chat`
  - `GET /conversations/{conversation_id}`
  - `GET /conversations`
- Tested multi-turn order tracking scenarios.
- Implemented persistence so conversation history can be restored after restarting the application.
- Fixed a JSON decoding error caused by an initially empty `conversations.json` file by initializing it with an empty JSON object and adding safer loading logic.
- Added direct application execution using Uvicorn.

## Problems Encountered
- Understanding how conversation history and conversation state differ.
- Maintaining context across multiple customer messages.
- Handling follow-up messages containing only an order ID.
- Understanding how pending intents preserve the original customer request.
- Implementing conversation persistence using JSON.
- Encountered `JSONDecodeError: Expecting value: line 1 column 1 (char 0)` because the conversation storage file was empty.
- Resolved the startup issue by initializing the JSON file with `{}` and handling invalid or empty JSON safely.
- Configured the application to run directly using `python day11/main.py`.

## What I Understood
- Conversation history stores the messages exchanged between a customer and an assistant.
- Conversation state stores important information about the current interaction.
- Conversation IDs help maintain separate histories for different conversations.
- Multi-turn conversations allow the agent to understand follow-up messages using previous context.
- Pending intent management helps the agent remember what information it is waiting for.
- Tool outcomes can be stored and reused when answering relevant follow-up questions.
- Persistent storage allows conversation history to survive application restarts.
- JSON provides a simple way to store structured conversation data.
- Context management helps an AI application use relevant previous information when processing new messages.
- Conversation isolation is important to prevent different customers' information from getting mixed.

## Interview Takeaway

Conversation state management allows AI agents to maintain context across multiple messages. Conversation IDs identify individual conversations, history stores previous messages, and persistent storage preserves information across application restarts. This enables reliable multi-turn interactions and contextual follow-up handling.


---

# Day 12 – Failure Handling and Reliable API Behavior

## Concepts Learned
- Handling external-service timeouts and connection failures.
- Retry mechanisms.
- Exponential backoff.
- Service-unavailable responses.
- Structured response validation using Pydantic.
- Idempotency keys and duplicate-request prevention.
- Health-check endpoints.
- Graceful API error handling.

## Practical Implementation
- Created a FastAPI service in `day12/main.py`.
- Implemented simulated order lookup for orders A1042 and A1043.
- Added simulated failure cases:
  - A5000 raises a timeout.
  - A9000 raises a connection error.
- Implemented `get_order_with_retry()` with a maximum of three attempts.
- Added exponential backoff delays between retry attempts.
- Returned HTTP 503 when the simulated order service remained unavailable.
- Returned HTTP 404 when an order was not found.
- Created a Pydantic `LLMOutput` model with restricted intent values and confidence between 0 and 1.
- Added `/llm/validate` to parse and validate model-generated JSON.
- Implemented `/tools/notify` with an `Idempotency-Key` header.
- Stored notification outcomes so repeated requests with the same key do not execute the notification again.
- Added `/health` to report service health.
- Ran the service using Uvicorn and inspected its endpoints through Swagger UI.

## Problems Encountered
- Understanding when retries are useful and when they should stop.
- Handling timeouts and connection errors without crashing the API.
- Choosing a retry delay instead of repeatedly calling an unavailable service immediately.
- Distinguishing malformed JSON from valid JSON that does not match the expected schema.
- Understanding how idempotency prevents duplicate side effects.
- Fixing missing request-model and storage definitions during implementation.

## What I Understood
- External services can fail temporarily, so backend applications need controlled retry behavior.
- Exponential backoff increases the delay between repeated attempts.
- A service should return a clear failure response when retries are exhausted.
- Pydantic validation checks whether model output has the expected structure and constraints.
- Idempotency keys help prevent repeated requests from causing duplicate operations.
- Health endpoints provide a basic way to check whether a service is responding.
- Error handling should make failures understandable without exposing sensitive information.

## Interview Takeaway

Reliable API design requires more than a successful response path. Timeouts, connection failures, malformed data and duplicate requests must be handled deliberately. Retries with exponential backoff, schema validation, idempotency and health checks help make service behavior more predictable.

---

# Day 13 – Frontend Vertical Slice

## Concepts Learned
- React component-based architecture.
- Component composition.
- React state management with `useState`.
- Passing data and callbacks through props.
- Asynchronous UI operations.
- Loading and error states.
- Separating presentation components.
- Displaying backend-provided data.

## Practical Implementation
- Created the CommerceIQ React frontend using Vite.
- Implemented the main application dashboard.
- Created reusable components:
  - `ChatWindow`
  - `OrderCard`
  - `EvidencePanel`
  - `ApprovalCard`
- Built the chat interface for customer-support questions.
- Added state for messages, input text, order details, policy evidence, approval status, loading state and errors.
- Added the order-details panel.
- Added a policy-evidence panel showing the source, section and retrieved text.
- Added an approval-status component for the frontend demonstration.
- Implemented chat message rendering and input handling.
- Verified that the dashboard could display a customer conversation and associated order and policy information.

## Problems Encountered
- Deciding how to split the dashboard into reusable components.
- Passing state and event handlers between the main component and child components.
- Keeping the chat area and order/evidence panel synchronized.
- Handling the loading state while waiting for a backend response.
- Avoiding stale order information when a new question is submitted.
- Distinguishing frontend-only interaction from backend-persisted actions.

## What I Understood
- React components make interfaces easier to organize and maintain.
- `useState` stores values that affect what the UI displays.
- Props allow parent components to pass information and callbacks to child components.
- Loading and error states make asynchronous interactions clearer.
- A frontend can display an approval state without actually executing an approval in the backend; these must not be confused.
- A vertical slice demonstrates one complete user-facing workflow across the interface and its supporting data.

## Interview Takeaway

A React vertical slice brings together the components required to demonstrate a user workflow. Component composition, state management, props and explicit loading/error states help keep the UI organized while it communicates with backend services.

---

# Day 14 – Backend Integration with Java and Python

## Concepts Learned
- Multi-service application architecture.
- React-to-Java and Java-to-Python communication.
- Spring Boot REST controllers.
- Spring WebClient.
- HTTP request and response handling.
- DTOs and record classes.
- JSON serialization and deserialization.
- Request ID propagation.
- Cross-Origin Resource Sharing (CORS).
- Error mapping between services.
- Service URLs and environment-based configuration.

## Practical Implementation
- Created the CommerceIQ Java backend as a Spring Boot project in Spring Tools for Eclipse.
- Configured Maven, Java 25, Spring Web MVC, Spring WebFlux and validation dependencies.
- Organized Java code into controller, service, client and DTO packages.
- Created request and response DTOs for the chat workflow.
- Configured a `WebClient` for communicating with Python FastAPI.
- Implemented `ChatService` to call Python's `/ai/query` endpoint.
- Extracted order IDs from customer messages using a regular expression.
- Called Python's `/orders/{order_id}` endpoint when an order ID was present.
- Mapped AI responses, order information and evidence into a frontend-friendly `ChatResponse`.
- Added request ID propagation using the `X-Request-ID` header.
- Added error mapping for Python service HTTP errors and connection failures.
- Configured CORS for the local React frontend.
- Added the `python.service.base-url` property so the Python service address could later be configured for Docker.
- Replaced the frontend's sample response behavior with a real request to Java's `/api/chat`.
- Verified the React → Java → Python flow locally.

## Problems Encountered
- Resolving a missing `WebClient.Builder` bean.
- Correcting Maven dependency declarations.
- Configuring the Spring application to use the required Java version.
- Understanding how Java DTO records map Python JSON responses.
- Handling Python service failures through Java.
- Resolving CORS configuration mismatches.
- Understanding that container networking requires service names instead of using `localhost` from another container.

## What I Understood
- React sends requests to the Java backend through an HTTP API.
- Java uses WebClient to communicate with Python.
- DTOs provide explicit contracts for data exchanged between services.
- JSON serialization and deserialization allow services written in different languages to communicate.
- Request IDs help trace one request across multiple services.
- CORS controls which browser origins may access an API.
- Environment-based service URLs allow the same application to use different addresses in local and container environments.
- A successful end-to-end flow requires all participating services to be available and their API contracts to match.

## Interview Takeaway

In a multi-service application, each service communicates through explicit API contracts. CommerceIQ uses React for the interface, Java Spring Boot for backend orchestration and Python FastAPI for AI and order endpoints. DTOs, WebClient, request IDs and error mapping help coordinate the services.

## Implementation Boundary
The integrated `/ai/query` endpoint used deterministic, keyword-based responses and static policy evidence. The Day 14 integration verified service communication, but it did not connect the complete earlier RAG pipeline to this active endpoint. The frontend approval actions also remained demonstration-only.

---

# Day 15 – Evaluation and Baseline Metrics

## Concepts Learned
- Application evaluation.
- Expected versus actual outputs.
- Evaluation datasets.
- Task-completion rate.
- API success rate.
- Evidence keyword-match rate.
- Order-lookup success rate.
- Response latency.
- Baseline metrics.
- Evaluation limitations.
- Difference between keyword evidence checks and true retrieval Hit@K.

## Practical Implementation
- Created `day15/evaluation_dataset.json`.
- Added 12 representative customer-support questions:
  - 3 return-related queries.
  - 3 refund-related queries.
  - 3 order-status queries.
  - 3 unsupported queries.
- Defined expected intents, order IDs, evidence keywords and approval states.
- Created `day15/evaluate.py`.
- Sent each test question to the Java `/api/chat` endpoint.
- Measured request latency.
- Compared actual and expected intent values.
- Checked order lookup results and approval states.
- Checked expected evidence keywords where policy evidence was applicable.
- Generated `results.json`, `results.csv` and `baseline_metrics.json`.
- Corrected evaluation labels after discovering that the API returned `order_status` while the dataset expected `order`.
- Removed policy-evidence expectations from order-tracking queries because those queries were expected to return order information rather than policy passages.
- Re-ran the evaluation after correcting the expected behavior.

## Recorded Baseline Results

| Metric | Result |
|---|---:|
| Test cases | 12 |
| API success rate | 100% |
| Task completion rate | 100% |
| Evidence keyword-match rate | 100% |
| Order lookup success rate | 100% |
| Average latency | 28.34 ms |

The evidence keyword-match result applies to the six return/refund test cases where policy evidence was expected.

## Problems Encountered
- Initially, three order tests failed because the expected intent label did not match the API's `order_status` output.
- The initial evidence checks incorrectly expected policy evidence for order-status queries.
- Inspected the actual evidence returned by the API to identify the mismatch.
- Corrected the evaluation criteria to reflect the expected behavior of each query type.
- Learned that a 100% score on a small manually designed dataset does not establish production-level accuracy.

## What I Understood
- Evaluation requires a representative dataset and clearly defined expected behavior.
- API availability and task correctness are different metrics.
- Expected labels must match the actual application contract.
- Evidence should only be required for workflows where evidence is expected.
- Average latency describes the measured test run and its local conditions.
- Keyword matching is not equivalent to semantic relevance or Retrieval Hit@K.
- A baseline provides a reference for future improvements.
- Evaluation limitations must be documented honestly.

## Interview Takeaway

An evaluation dataset makes application behavior measurable by comparing actual outputs against expected results. Separate metrics should be used for API success, task completion, evidence matching, order lookup and latency. Small baseline results must be presented with their test-set size and limitations.

## Evaluation Limitation
The active AI endpoint used deterministic mock responses. The evidence metric checked expected keywords in returned evidence; it did not measure ranked RAG retrieval or true Retrieval Hit@K.

---

# Day 16 – Unit Testing and API Integration Testing

## Concepts Learned
- Unit testing.
- Integration testing.
- pytest.
- Assertions.
- Test parametrization.
- Fixtures.
- Test isolation.
- FastAPI TestClient.
- Business-rule testing.
- Approval and denial testing.
- Negative testing.
- Audit-log verification.

## Practical Implementation
- Created `day16/test_day10.py`.
- Used pytest to test the existing Day 10 refund application.
- Used FastAPI TestClient to test API endpoints without starting a live server.
- Created fixtures to isolate order, proposal and audit-log state between tests.
- Added tests for valid and invalid order IDs.
- Tested refund eligibility for delivered, undelivered, expired and already-refunded orders.
- Tested the seven-day return-window boundary.
- Tested proposal creation and rejection of ineligible orders.
- Tested proposal approval and rejection.
- Tested prevention of repeated approval and invalid proposal operations.
- Tested that customers cannot execute refunds.
- Tested that refunds cannot execute without approval.
- Tested that rejected proposals cannot execute.
- Tested successful simulated execution and audit-log creation.
- Tested proposal, approval, rejection, execution and audit-log API endpoints.
- Ran the test file and the complete Day 16 folder using pytest.

## Verified Results

**34 tests passed, 0 failed.**

## Problems Encountered
- Initially, pytest reported that no tests were collected because a test file had not yet been created.
- Inspected the existing Day 10 application to identify its actual function names, signatures and endpoints.
- Used the inspection output to write tests against the real implementation rather than assuming endpoint names.
- Created test fixtures to prevent test cases from sharing mutable application state.
- Verified both individual test execution and folder-level test discovery.

## What I Understood
- Unit tests isolate individual functions and business rules.
- Integration tests verify that multiple application components work together.
- Assertions compare actual outcomes with expected outcomes.
- Fixtures prepare repeatable test state.
- Test isolation prevents one test from affecting another.
- Negative tests verify that invalid or unauthorized operations are rejected.
- Approval and denial paths need explicit tests because they protect sensitive operations.
- Audit-log tests verify that important operations leave a record.

## Interview Takeaway

Unit tests verify individual business rules, while integration tests verify how API endpoints and application components work together. Pytest fixtures and isolated state make tests repeatable, and negative tests help validate security-sensitive workflows.

---

# Day 17 – Observability and Security

## Concepts Learned
- Structured JSON logging.
- Application observability.
- Security-minded logging.
- Personally Identifiable Information (PII).
- Input validation.
- Authorization.
- Role checks.
- HTTP 403 and 422 responses.
- Secret management.
- `.gitignore`.
- Security checklists.
- Difference between demonstration authorization and verified authentication.

## Practical Implementation
- Added structured JSON logging to the Day 10 refund API.
- Created a `log_event()` helper to record timestamp, service, event and relevant operational details.
- Added logs for proposal creation, blocked proposals, approval, rejection, denied operations and successful simulated refund execution.
- Avoided logging raw customer messages, passwords, API keys and authentication tokens.
- Added Pydantic `Field` validation for order IDs using the expected `A` followed by four digits format.
- Added admin-role checks to the approval and rejection endpoints.
- Retained the existing admin-role check for refund execution.
- Used the `X-User-Role` header as a local demonstration mechanism.
- Updated Day 16 tests to include the required admin header for authorized approval and rejection requests.
- Added security tests for customer approval denial, customer rejection denial and invalid order IDs.
- Added a test that verifies structured JSON logging.
- Created `day17/security_checklist.md`.
- Updated the root `.gitignore` to exclude secrets, virtual environments, generated files and IDE metadata.

## Verified Results

**38 tests passed, 0 failed.**

This included the original 34 Day 16 tests plus four additional Day 17 checks.

## Problems Encountered
- The two existing approval and rejection API tests initially received HTTP 403 after authorization checks were added.
- Updated those tests to send `X-User-Role: admin` for authorized operations.
- Kept separate customer-denial tests without the admin header to verify that unauthorized requests still receive HTTP 403.
- Distinguished STS/Maven IDE warnings from actual application build errors during the wider project work.

## What I Understood
- Structured logs make application events easier to inspect and process.
- Logs should record operational details without exposing sensitive information.
- Input validation should happen before business logic uses incoming data.
- Authorization checks determine whether a caller can perform a requested operation.
- HTTP 403 indicates that the request is understood but the caller is not permitted to perform the action.
- `.gitignore` helps prevent local secrets and generated files from being committed.
- A role header that a caller can freely set is not genuine authentication.
- Security checklists help track implemented controls and remaining gaps.

## Interview Takeaway

Observability helps engineers understand application behavior through structured events and logs. Security requires input validation, authorization, careful handling of secrets and PII, and explicit documentation of limitations. A demonstration role header must not be presented as production authentication.

## Security Limitations
- `X-User-Role` is forgeable and is used only for local demonstration.
- Verified JWT authentication is not implemented.
- Rate limiting is not implemented.
- Production secret management and log-retention policies are not configured.

---

# Day 18 – Docker and Containerization

## Concepts Learned
- Docker images and containers.
- Dockerfiles.
- Multi-stage builds.
- Docker Compose.
- Container networking.
- Port mapping.
- Environment variables.
- Named volumes.
- Health checks.
- Container logs.
- Differences between host networking and container networking.

## Practical Implementation
- Created a multi-stage Dockerfile for the Java Spring Boot application.
- Used Maven with Java 25 for the build stage.
- Used an Eclipse Temurin Java 25 runtime image for the final Java container.
- Built the Java image as `commerceiq-java:local`.
- Created a Dockerfile for the Python FastAPI service using `python:3.14-slim`.
- Built the Python image as `commerceiq-ai:local`.
- Created a frontend Docker image using Node 22 Alpine.
- Built the frontend image as `commerceiq-frontend:local`.
- Created a root `docker-compose.yml`.
- Configured four services:
  - React frontend.
  - Java Spring Boot backend.
  - Python FastAPI AI service.
  - PostgreSQL with pgvector.
- Configured service ports:
  - Frontend host port 5173.
  - Java host port 8080.
  - Python host port 8000.
  - PostgreSQL host port 5433 mapped to container port 5432.
- Added a named PostgreSQL volume for persistent database storage.
- Added health checks for Python and PostgreSQL.
- Configured Java to communicate with Python using the Docker Compose service name `ai-service`.
- Started all four containers using Docker Compose.
- Verified Python and PostgreSQL health states.
- Verified Java-to-Python communication through the integrated chat API.

## Problems Encountered
- Initial Docker image downloads and extraction took considerable time.
- Maven reported duplicate declarations for WebFlux and validation dependencies; corrected the POM.
- Local Maven initially used a JDK that did not support the Java 25 release target; the Docker build environment provided Java 25.
- A Docker Compose port conflict occurred because Java was already running locally in STS on port 8080.
- Resolved the conflict by stopping the local Java process before starting the Java container.
- Learned that `localhost` inside a container refers to that container rather than another service.
- Used the Compose service name `ai-service` for Java-to-Python communication.
- Used the `docker compose config` command to validate YAML configuration before startup.

## What I Understood
- A Docker image packages application code and dependencies.
- A container is a running instance of an image.
- Multi-stage builds separate build tools from the final runtime image.
- Docker Compose manages multiple services through one configuration file.
- Port mapping exposes container services to the host machine.
- Named volumes preserve database data beyond a container's lifecycle.
- Health checks help determine whether a service is ready.
- Container-to-container communication should use service names on the Compose network.
- Docker logs help inspect startup and runtime behavior.

## Interview Takeaway

Docker packages applications into reproducible images, while Docker Compose defines and runs multiple related containers. Multi-stage builds, service networking, health checks and persistent volumes help create a consistent local environment for multi-service applications.

## Verified Local Deployment

The four services were running through Docker Compose. Python and PostgreSQL reported healthy status, and the Java-to-Python chat request was verified.

## Implementation Boundary
PostgreSQL was included in Compose but was not connected to the active chat/order request path. The Day 10 refund API remained a separate application.

---

# Day 19 – Deployment and Application Polish

## Concepts Learned
- Development server vs production frontend serving.
- Production React builds.
- Nginx static-file serving.
- Docker image rebuilding.
- Smoke testing.
- End-to-end verification.
- Runtime configuration.
- Service data consistency.
- Local deployment documentation.

## Practical Implementation
- Replaced the React development-server container configuration with a multi-stage frontend Dockerfile.
- Used Node 22 Alpine to build the React application.
- Generated the optimized production frontend using `npm run build`.
- Used Nginx Alpine to serve the generated static files.
- Created `frontend/nginx.conf`.
- Configured Nginx to serve the React application and fall back to `index.html` for frontend routes.
- Updated the Compose frontend mapping from host port 5173 to container port 80.
- Rebuilt the frontend container.
- Opened the production-style frontend through `http://localhost:5173`.
- Verified that the chat interface, order card and policy evidence panel rendered.
- Identified an inconsistency between the Day 10 and Day 12 mock records for order A1042.
- Updated the Day 12 A1042 status from `Shipped` to `Delivered` to align with the Day 10 refund eligibility record.
- Rebuilt the Python service.
- Verified the corrected order response through `/orders/A1042`.
- Rebuilt Java from the Java project copied into the CommerceIQ repository.
- Verified that Java started from the repository-based Docker build context.
- Inspected Java logs and confirmed Spring Boot and Tomcat startup.

## Problems Encountered
- The React development server was not the preferred serving approach for the production-style local demo.
- Needed to map the host frontend port to Nginx's internal port 80.
- Found inconsistent order status between separate simulated order datasets.
- The Java project originally lived outside the CommerceIQ repository, making the Compose configuration dependent on a personal Windows path.
- Copied the Java project into `commerceiq/backend` and changed the Compose build context to `./backend`.
- Verified the updated configuration and rebuilt the Java container.

## What I Understood
- A production frontend build serves optimized static assets instead of using the development server.
- Nginx can serve the built React application.
- A smoke test verifies that critical functionality remains available after a build or deployment.
- Simulated datasets must remain consistent across services when they represent the same order.
- A repository should contain the source and build files required by its documented startup process.
- Absolute local workspace paths make projects difficult for others to clone and build.
- Docker Compose can build a service from a project-relative context.

## Interview Takeaway

Deployment preparation includes more than starting containers. A reliable local demo needs a production-style frontend build, consistent service configuration, smoke tests, useful logs and portable project paths.

## Known Limitations
- No public cloud deployment was completed; the deliverable is a local Dockerized demo.
- React approval and rejection actions remain frontend-only demonstrations.
- The separate Day 10 refund API is not connected to the active Java chat workflow.
- Java and React did not yet have dedicated Compose health checks.

---

# Day 20 – Portfolio Packaging

## Concepts Learned
- Portfolio-oriented project documentation.
- Repository organization.
- Portable build configuration.
- README structure.
- Architecture documentation.
- API documentation.
- Evaluation reporting.
- Screenshot documentation.
- Git hygiene.
- `.gitignore`.
- Honest documentation of trade-offs and limitations.

## Practical Implementation
- Reviewed the existing learning journal and planned to consolidate the project progress into a complete portfolio narrative.
- Copied the Java backend source and build files from the separate STS workspace into `commerceiq/backend`.
- Kept the original STS project untouched.
- Updated the Java Docker Compose build context from an absolute Windows workspace path to `./backend`.
- Validated the Compose configuration using `docker compose config`.
- Rebuilt the Java image from the repository copy.
- Confirmed that the Java container started successfully using Java 25.0.5 and Spring Boot 4.2.0.
- Verified the Java container logs and the four-service Compose status.
- Drafted a professional README covering project overview, features, technology stack, architecture, project structure, setup, API examples, testing, evaluation, trade-offs and limitations.
- Prepared an architecture-document structure and a screenshot checklist.
- Reviewed `.gitignore` rules for environment secrets, Python environments, Node dependencies, Java build output, IDE files, logs and generated artifacts.

## Problems Encountered
- The Java backend was originally outside the CommerceIQ repository.
- A repository clone would not have access to the original local STS workspace path.
- Corrected the project structure by copying Java source and build files into the repository.
- Had to distinguish files required for Maven builds from IDE-specific workspace files.
- Needed to ensure that screenshots and evaluation reports could be included without accidentally committing secrets or generated dependencies.

## What I Understood
- A portfolio repository should be self-contained and reproducible.
- README documentation should explain the problem, architecture, setup, APIs, tests and limitations.
- Architecture diagrams communicate service responsibilities and request flow.
- Evaluation results are more credible when accompanied by dataset size and methodology.
- Screenshots provide visual evidence of the actual application.
- `.gitignore` prevents unnecessary files and local secrets from entering version control.
- A project should document incomplete integrations honestly rather than presenting planned features as implemented.

## Interview Takeaway

Portfolio packaging turns an implemented project into a reproducible engineering artifact. A strong repository combines source code, build configuration, architecture documentation, setup instructions, API examples, measurable test evidence, screenshots and clearly stated limitations.

## Current Status
**In progress.**

The Java backend has been copied into the CommerceIQ repository and successfully rebuilt from the project-relative Docker context. README and documentation content have been drafted, but the final screenshot collection, repository review and commit still need to be completed.

---

# Day 21 – Interview Story and Final Project Review

## Planned Focus
- Prepare a concise explanation of the CommerceIQ problem and solution.
- Explain the complete system architecture.
- Review the React, Java and Python request flow.
- Explain API contracts, DTOs and service communication.
- Review RAG, embeddings, pgvector and the current mock AI endpoint distinction.
- Explain deterministic refund eligibility and human approval safeguards.
- Review Dockerfiles, Docker Compose, service networking and health checks.
- Explain the Day 15 evaluation dataset and metrics.
- Review the Day 16 automated test suite.
- Prepare a genuine debugging and failure-handling story.
- Identify current limitations and prioritize future improvements.
- Review the project source code and ensure that every documented feature is understood.

## Planned Deliverables
- A two-minute CommerceIQ project pitch.
- A technical architecture deep dive.
- A walkthrough of the main customer-support workflow.
- A debugging and failure-handling example.
- A clear explanation of security limitations and trade-offs.
- Final README and GitHub repository review.
- Interview notes based on the actual implementation.

## Status
**Planned — not yet completed.**

This section will be updated after the final project review and interview preparation are completed.

---

# Overall Project Progress

| Day | Focus | Status |
|---|---|---|
| 1 | LLM Foundations | Completed |
| 2 | Structured Outputs | Completed |
| 3 | Function Calling | Completed |
| 4 | Project Setup and API Design | Completed |
| 5 | Embeddings and Semantic Search | Completed |
| 6 | RAG Pipeline | Completed |
| 7 | PostgreSQL + pgvector | Completed |
| 8 | RAG Quality and LLM Integration | Completed |
| 9 | Bounded Agent Workflow | Completed |
| 10 | Safe Tool Execution | Completed |
| 11 | Conversation State | Completed |
| 12 | Failure Handling | Completed |
| 13 | Frontend Vertical Slice | Completed |
| 14 | Backend Integration | Completed |
| 15 | Evaluation | Completed |
| 16 | Testing | Completed |
| 17 | Observability + Security | Completed |
| 18 | Docker | Completed |
| 19 | Deployment + Polish | Completed |
| 20 | Portfolio Packaging | In progress |
| 21 | Interview Story | Planned |

## Final Project Positioning

CommerceIQ demonstrates practical work across LLM application development, semantic search and RAG foundations, backend API design, multi-service integration, testing, evaluation, observability, security fundamentals and Docker-based local deployment.

The current implementation is a local portfolio prototype. Its deterministic AI endpoint, separate refund API, simulated authorization and disconnected PostgreSQL service are documented limitations and future integration opportunities.

The goal of the project is to demonstrate the engineering process behind building a dependable AI-assisted software application—not to claim production readiness or capabilities that have not been implemented.
