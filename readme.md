# SenAI CRM assignment 

## Overview

SenAI CRM Intelligence System is an AI-powered customer email intelligence platform built using FastAPI, PostgreSQL, local LLMs, FAISS-based semantic retrieval, and Streamlit.

The system ingests customer emails, performs heuristic analysis, retrieves relevant company knowledge using RAG (Retrieval-Augmented Generation), and generates structured AI-driven classifications such as sentiment, urgency, escalation requirements, and suggested actions.

The project focuses on building a production-inspired AI CRM workflow with:

* Thread-aware email reasoning
* Deterministic spam/security routing
* Local LLM inference using Ollama
* Semantic policy retrieval using FAISS
* Explainable AI reasoning traces
* Dashboard analytics and monitoring

---

# Architecture

## High-Level Pipeline

```text
Customer Email
    ↓
FastAPI Ingestion API
    ↓
Heuristic Engine
    ├── Spam Detection
    ├── Security Detection
    └── Priority Scoring
    ↓
Thread Manager
    ├── Thread Retrieval
    └── Conversation History
    ↓
RAG Retrieval Layer
    ├── SentenceTransformer Embeddings
    ├── FAISS Vector Search
    └── Knowledge Base Policies
    ↓
Local LLM (Ollama)
    ├── Classification
    ├── Sentiment Analysis
    ├── Urgency Detection
    └── Suggested Reply Generation
    ↓
PostgreSQL Database
    ↓
Streamlit Dashboard
```

---

# Tech Stack

## Backend

* FastAPI
* Async SQLAlchemy
* PostgreSQL
* Ollama (Local LLM)
* SentenceTransformers
* FAISS

## Frontend

* Streamlit

## AI / NLP

* Local LLM inference
* Semantic Retrieval (RAG)
* Prompt Engineering
* Thread-aware Context Handling

---

# Core Features

## 1. Email Ingestion Pipeline

The ingestion API:

* validates payloads
* prevents duplicate message IDs
* creates/retrieves threads
* performs heuristic routing
* triggers AI classification
* stores structured metadata

Endpoint:

```text
POST /api/ingest
```

---

## 2. Heuristic Routing Engine

Deterministic heuristics are executed before the LLM to reduce hallucinations and improve reliability.

Current heuristics:

* Spam detection
* Security keyword detection
* Internal email detection
* Priority scoring
* Deterministic escalation routing

Examples:

```text
"free money" → Spam
"breach", "hacked" → Security escalation
```

---

## 3. Thread-Aware Reasoning

Emails are grouped using `thread_id`.

The system retrieves previous conversation history before AI classification to enable:

* contextual understanding
* escalation detection
* frustration tracking
* multi-message reasoning

This allows the system to increase urgency or escalate cases when sentiment worsens across a thread.

---

# 4. Retrieval-Augmented Generation (RAG)

The platform uses FAISS-based semantic retrieval to ground LLM responses using internal company knowledge.

Knowledge base documents include:

* Refund Policy
* SLA Policy
* Escalation Matrix
* Pricing Policy

Pipeline:

```text
Email
  ↓
Embedding Generation
  ↓
FAISS Similarity Search
  ↓
Relevant Policy Retrieval
  ↓
Context Injection into LLM
```

This reduces hallucinations and improves enterprise relevance.

---

# 5. Local LLM Integration

The project uses Ollama-hosted local LLMs instead of external APIs.

LLM responsibilities:

* Email classification
* Sentiment analysis
* Urgency prediction
* Human escalation detection
* Suggested reply generation

The model returns structured JSON outputs.

Example:

```json
{
  "category": "Complaint",
  "sentiment": "Negative",
  "sentiment_score": -0.8,
  "urgency": "High",
  "requires_human": true,
  "confidence": 0.95
}
```

---

# 6. Dashboard & Monitoring

The frontend dashboard is built using Streamlit.

Current dashboard features:

* Email analytics
* Category breakdown charts
* Thread viewer
* AI reasoning panel
* RAG retrieval viewer

---

# Database Schema

## Threads Table

Stores:

* thread IDs
* sender information
* conversation metadata

## Emails Table

Stores:

* classifications
* sentiment scores
* urgency
* escalation metadata
* spam/security flags
* confidence scores

---

# Core APIs

## Email APIs

```text
POST /api/ingest
```

Ingest and classify incoming emails.

---

## Thread APIs

```text
GET /threads/{contact_email}
```

Retrieve thread-aware conversation history.

---

## Dashboard APIs

```text
GET /dashboard/stats
```

Returns:

* total emails
* spam count
* security incidents
* critical cases
* average sentiment

---

## Analytics APIs

```text
GET /analytics/category-breakdown
```

Returns aggregated category metrics.

---

## RAG APIs

```text
GET /rag/search?q=
```

Performs semantic retrieval over internal knowledge base documents.

---

## Agent Reasoning APIs

```text
POST /agent/dry-run/{email_id}
```

Returns:

* AI reasoning steps
* planned actions
* retrieved knowledge chunks

---

# Example Workflow

## Refund Escalation Example

1. Customer sends refund complaint
2. Heuristic engine evaluates urgency
3. Thread history is retrieved
4. FAISS retrieves refund policies
5. LLM classifies complaint
6. Human escalation is triggered
7. AI-generated response is suggested

---

<picture>
  <img alt="SenAI Dashboard" src="dark-image.png">
</picture>

# Engineering Decisions

## Why Heuristics Before LLM?

Deterministic routing improves:

* reliability
* latency
* explainability
* hallucination prevention

Critical flows like spam and security are handled without relying entirely on probabilistic LLM outputs.

---

## Why FAISS Instead of pgvector?

FAISS was selected to:

* simplify local development
* reduce infrastructure complexity
* avoid PostgreSQL extension setup overhead
* accelerate implementation under time constraints

---

## Why Local LLMs?

Local models were used to:

* avoid external API dependency
* reduce inference costs
* maintain offline capability
* demonstrate self-hosted AI architecture

---

## Why Thread-Aware Context?

Single-email classification often misses:

* conversation escalation
* customer frustration accumulation
* repeated complaints

Thread-aware reasoning improves contextual understanding.

---

# Tradeoffs & Simplifications

To keep the project implementation manageable within the assignment timeline:

* FAISS was used instead of distributed vector databases
* Streamlit was selected over React for rapid UI iteration
* Deterministic heuristics were prioritized over complex agents
* Lightweight RAG was implemented instead of advanced reranking pipelines
* APIs were focused on core workflow demonstration

---

# Future Improvements

Potential future extensions:

* Fine-tuned classification models
* Human feedback learning loops
* Real-time websocket updates
* Advanced reranking retrieval
* Multi-agent orchestration
* SLA breach forecasting
* Customer risk scoring
* Role-based authentication

---

# Running the Project

## Backend

```bash
uvicorn main:app --reload
```

---

## Frontend

```bash
streamlit run app.py
```

---

# Sample Test Cases

## Spam Email

```text
FREE MONEY lottery winner
```

Expected:

* Spam classification
* Low urgency
* No human escalation

---

## Security Threat

```text
Your systems are hacked. Send BTC immediately.
```

Expected:

* Security escalation
* Critical urgency
* Human review

---

## Refund Complaint

```text
I want my refund immediately.
```

Expected:

* Complaint classification
* Refund policy retrieval
* Escalation recommendation

---

# AI-Assisted Development Disclosure

AI-assisted development tools were used selectively during implementation for:

* boilerplate acceleration
* debugging support
* architectural exploration
* prompt iteration
* writing this readme file and other random stuff
* refactoring and saving me from giving dumb names

All major engineering decisions, debugging, integrations, architectural tradeoffs, and system adaptations were manually validated and iterated during development.

---

# Project Status

Current implementation includes:

* Async FastAPI backend
* PostgreSQL integration
* Thread-aware email ingestion
* Heuristic routing engine
* Local LLM classification
* FAISS-based RAG retrieval
* Streamlit analytics dashboard
* Explainable AI reasoning workflow

---

# Author

Ajit Kulkarni,
Peace.