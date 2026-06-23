# AI IT Support Assistant

## Overview

AI IT Support Assistant is a FastAPI-based enterprise assistant that can answer IT support questions and perform business actions such as ticket creation.

The application combines Retrieval-Augmented Generation (RAG), conversation memory, and a local Large Language Model (Qwen 2.5 via Ollama) to provide contextual responses while remaining fully self-contained.

---

## Features

### Knowledge-Based Question Answering

* Answers common IT support questions
* Uses retrieval from an internal knowledge base
* Generates contextual responses using Qwen 2.5

### Ticket Creation

* Creates support tickets for reported issues
* Generates unique incident IDs
* Returns ticket status and issue summary

### Conversation Memory

* Maintains session-based conversation history
* Supports follow-up questions using previous context

### Retrieval-Augmented Generation (RAG)

* Retrieves relevant support documentation
* Augments prompts with retrieved context
* Improves response relevance and accuracy

---

## Architecture

User Request
↓
FastAPI API
↓
Intent Detection
↓
├── Knowledge Query
│ ↓
│ RAG Retrieval
│ ↓
│ Qwen 2.5 (Ollama)
│ ↓
│ Response
│
└── Ticket Creation
↓
Ticket Service
↓
Response

---

## API Endpoint

### POST /ask

Request

{
"question": "How do I reset my password?",
"session_id": "demo"
}

Response

{
"response": "To reset your password, go to password.company.com..."
}

---

## Business Action Example

Request

{
"question": "Create a ticket for VPN issue",
"session_id": "demo"
}

Response

{
"response": "Ticket created successfully. Ticket ID: INC1001..."
}

---

## Technology Stack

* Python
* FastAPI
* Ollama
* Qwen 2.5
* Sentence Transformers
* Scikit-learn
* Pydantic

---

## Engineering Improvement

Conversation Memory

The application stores recent interactions for each session, allowing the assistant to maintain context across multiple requests and support follow-up questions.

---

## Future Enhancements

* Persistent database storage
* Authentication and authorization
* Vector database integration
* ServiceNow/Jira integration
* Monitoring and observability
* Multi-user support
* Ticket status tracking
