# SenAI Solutions — Submission Package

## Candidate Information

- Name: Ajit Kulkarni
- Program: B.Tech - VIIT Pune
- Specialization: Information Technology
- Email: ajit.22211426@viit.ac.in/askulkarni10@gmail.com
- GitHub: https://github.com/AjitKulkarni10
- LinkedIn: https://linkedin.com/in/kulkarniajit1407

---

# Project Overview

SenAI Solutions is an AI-powered CRM intelligence system designed to process incoming customer emails, classify intent, retrieve relevant knowledge base context using RAG (Retrieval-Augmented Generation), and assist support workflows through automated reasoning pipelines.

The system focuses on:
- Email ingestion
- Heuristic filtering
- AI-based classification
- Knowledge retrieval using FAISS
- Agent reasoning workflows
- Structured storage and analytics

---

# Tech Stack

## Backend
- FastAPI
- Python
- Async SQLAlchemy
- PostgreSQL

## AI / Retrieval
- Ollama (Local LLMs)
- FAISS Vector Store
- RAG Pipeline

## Other Tools
- Alembic
- Pydantic
- Uvicorn

---

# Included Deliverables

## 1. Source Code
Complete backend implementation including:
- APIs
- Database models
- Heuristic engine
- RAG pipeline
- Retrieval logic
- Agent workflows

---

## 2. README
Contains:
- Setup instructions
- Environment variables
- Running the project
- Architecture explanation
- Design tradeoffs

---

## 3. Architecture Diagram
High-level system architecture covering:
- Ingestion flow
- Heuristic filtering
- LLM engine
- Retrieval pipeline
- Database layer

---

## 4. Knowledge Base Files
Markdown-based KB documents used for retrieval:
- pricing.md
- sla.md
- refund_policy.md
- escalation_matrix.md
- api_docs.md

---

## 5. ER Diagram + Schema
Database schema and migration files including:
- messages
- threads
- classifications
- kb_chunks
- agent_actions

---

## 6. Demo Recording
Screen recording demonstrating:
- Email ingestion
- Classification pipeline
- Retrieval flow
- Database persistence
- sen_recording.mp4

---

## 7. doc Specification
Swagger documentation exported from FastAPI.

---

# Running the Project

## Install dependencies

```bash
pip install -r requirements.txt

```

## Run Code for backend
```bash
cd /be/app
uvicorn main:app --reload

```

## Run Code for frontend
```bash
cd /fe
streamlit app.py

```