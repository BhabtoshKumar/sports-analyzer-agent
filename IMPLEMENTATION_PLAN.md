# Implementation Plan: Personalized Sports News Summarizer & Newsletter Agent

## Overview
Building an AI-powered sports news assistant with news collection, summarization, user personalization, and newsletter delivery.

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                        Frontend Layer                         │
│  (Streamlit Dashboard / Next.js UI)                           │
│  - Login/Signup                                               │
│  - Dashboard with summaries                                   │
│  - Q/A Agent Interface                                        │
│  - Preferences Management                                     │
└────────────────────┬──────────────────────────────────────────┘
                     │
┌────────────────────▼──────────────────────────────────────────┐
│                     API Layer                                  │
│  (FastAPI Backend)                                             │
│  - Authentication (JWT)                                        │
│  - User Management                                             │
│  - News Retrieval                                              │
│  - Q/A Endpoints                                               │
│  - Newsletter Trigger                                          │
└────────────────────┬──────────────────────────────────────────┘
                     │
┌────────────────────▼──────────────────────────────────────────┐
│                  Processing Layer                              │
│  - News Scraper (DuckDuckGo/RSS)                              │
│  - Chunking & Embedding                                        │
│  - RAG Summarizer (LLM + Vector DB)                           │
│  - Personalization Engine                                      │
│  - Newsletter Generator                                        │
└────────────────────┬──────────────────────────────────────────┘
                     │
┌────────────────────▼──────────────────────────────────────────┐
│                   Data Layer                                   │
│  - Vector DB (Chroma/FAISS) - News embeddings                  │
│  - SQLite/Postgres - Users & Preferences                       │
│  - File Storage - Generated Newsletters                        │
└────────────────────────────────────────────────────────────────┘
```

---

## Phase-by-Phase Implementation Plan

### **Phase 1: Project Setup & Infrastructure**
**Goal**: Initialize project structure, dependencies, and development environment

#### Tasks:
1. **Initialize Git Repository**
   - Create `.gitignore` for Python/Node projects
   - Initial commit with project structure

2. **Project Structure**
   ```
   sports-analyzer-agent/
   ├── backend/
   │   ├── app/
   │   │   ├── __init__.py
   │   │   ├── main.py                 # FastAPI app entry
   │   │   ├── config.py               # Configuration management
   │   │   ├── models/                 # Database models
   │   │   ├── schemas/                # Pydantic schemas
   │   │   ├── api/                    # API routes
   │   │   ├── services/               # Business logic
   │   │   ├── utils/                  # Utilities
   │   │   └── database.py             # DB connection
   │   ├── requirements.txt
   │   └── .env.example
   ├── frontend/                       # (Phase 4)
   ├── scraper/                        # News collection module
   │   ├── __init__.py
   │   ├── sources.py                  # DuckDuckGo, RSS parsers
   │   └── processors.py               # HTML cleaning, chunking
   ├── rag/                            # RAG & summarization
   │   ├── __init__.py
   │   ├── vector_store.py             # Vector DB wrapper
   │   ├── embeddings.py               # Embedding generation
   │   ├── summarizer.py               # LLM summarization
   │   └── qa_agent.py                 # Q/A agent
   ├── newsletter/                     # Newsletter generation
   │   ├── __init__.py
   │   ├── generator.py                # Template-based generation
   │   └── delivery.py                 # Email sending
   ├── tests/                          # Unit & integration tests
   ├── scripts/                        # Utility scripts
   ├── logs/                           # Application logs
   ├── CHANGELOG.txt                   # Code change log
   ├── instructions.md
   └── README.md
   ```

3. **Dependencies Setup**
   - Backend: FastAPI, SQLAlchemy, Pydantic, JWT, Celery
   - LLM: Ollama client / OpenAI SDK
   - Vector DB: Chroma (simple, local-first)
   - Scraping: DuckDuckGo, feedparser, beautifulsoup4
   - Email: SendGrid SDK / SMTPLib

4. **Configuration Management**
   - Environment variables (.env)
   - Config class with validation

**Commit**: "Phase 1: Project setup and infrastructure"

---

### **Phase 2: Data Models & Database**
**Goal**: Define data models and set up database schema

#### Tasks:
1. **User Model**
   - id, email, password_hash, created_at, is_active

2. **UserPreferences Model**
   - user_id (FK), sports_domains (JSON), teams (JSON), leagues (JSON)

3. **NewsArticle Model**
   - id, title, content, source_url, domain, published_at, created_at

4. **NewsEmbedding Model** (metadata tracking)
   - article_id (FK), embedding_id (vector DB reference)

5. **Newsletter Model**
   - id, user_id (FK), content, generated_at, sent_at

6. **Database Setup**
   - SQLAlchemy models
   - Database initialization script
   - Migration support (Alembic)

**Commit**: "Phase 2: Database models and schema setup"

---

### **Phase 3: Authentication & User Management**
**Goal**: Implement secure authentication and user CRUD operations

#### Tasks:
1. **Authentication Service**
   - Password hashing (bcrypt)
   - JWT token generation/validation
   - Login/Signup endpoints

2. **User Service**
   - Create user
   - Update preferences
   - Get user preferences

3. **API Routes**
   - POST /auth/signup
   - POST /auth/login
   - GET /auth/me (protected)
   - PUT /users/preferences (protected)

4. **Middleware**
   - JWT authentication middleware

**Commit**: "Phase 3: Authentication and user management"

---

### **Phase 4: News Collection & Processing**
**Goal**: Build news scraper and processing pipeline

#### Tasks:
1. **News Sources**
   - DuckDuckGo search integration
   - RSS feed parser
   - HTML content extraction

2. **Content Processing**
   - HTML cleaning (BeautifulSoup)
   - Text chunking (sentence-based)
   - Deduplication logic

3. **Vector Store Integration**
   - Initialize Chroma collection
   - Store embeddings with metadata
   - Query interface

4. **Embedding Generation**
   - Local embeddings (gte-small via sentence-transformers)
   - Batch processing

5. **Scheduled Jobs Setup**
   - Celery tasks for daily scraping
   - Cron-like scheduling

**Commit**: "Phase 4: News collection and vector store integration"

---

### **Phase 5: RAG Summarization Engine**
**Goal**: Build RAG-based summarization with LLM

#### Tasks:
1. **Summarizer Service**
   - Retrieve relevant chunks from vector DB
   - LLM prompt engineering
   - Summary generation (daily/weekly)

2. **LLM Integration**
   - Ollama client (local LLM) or OpenAI
   - Fallback mechanism

3. **Personalization Filter**
   - Filter news by user preferences
   - Domain/team/league matching

4. **Q/A Agent**
   - Query understanding
   - Context retrieval from vector DB
   - LLM-based answer generation

5. **API Endpoints**
   - POST /summarize (trigger manual summary)
   - POST /qa/ask (Q/A endpoint)
   - GET /summaries (user's personalized summaries)

**Commit**: "Phase 5: RAG summarization and Q/A agent"

---

### **Phase 6: Newsletter Generation & Delivery**
**Goal**: Generate and send personalized newsletters

#### Tasks:
1. **Newsletter Generator**
   - Template engine (Jinja2)
   - Summary formatting
   - Stats inclusion (if available)
   - Link generation

2. **Delivery Service**
   - SendGrid integration
   - SMTP fallback for dev
   - Email queue management

3. **Scheduled Newsletter Job**
   - Celery task for daily/weekly generation
   - User preference-based filtering
   - Batch email sending

4. **API Endpoints**
   - POST /newsletter/generate (manual trigger)
   - GET /newsletter/preview
   - GET /newsletter/download (PDF/Markdown)

**Commit**: "Phase 6: Newsletter generation and delivery"

---

### **Phase 7: Web UI (Streamlit)**
**Goal**: Build user-facing dashboard

#### Tasks:
1. **Pages Structure**
   - Login/Signup page
   - Dashboard (summaries display)
   - Q/A Interface
   - Preferences/Settings
   - Newsletter Archive

2. **UI Components**
   - Summary cards
   - Chat interface for Q/A
   - Preferences form
   - Navigation

3. **API Integration**
   - FastAPI backend calls
   - Authentication state management
   - Error handling

**Commit**: "Phase 7: Streamlit web UI implementation"

---

### **Phase 8: Testing & Documentation**
**Goal**: Write tests and improve documentation

#### Tasks:
1. **Unit Tests**
   - Service layer tests
   - Utility function tests

2. **Integration Tests**
   - API endpoint tests
   - Database integration tests

3. **Documentation**
   - API documentation (OpenAPI/Swagger)
   - README updates
   - Deployment guide

**Commit**: "Phase 8: Testing and documentation"

---

## Technology Stack Summary

### Backend
- **Framework**: FastAPI (async, auto-docs)
- **Database**: SQLite (dev) / PostgreSQL (production)
- **ORM**: SQLAlchemy
- **Auth**: JWT (python-jose, passlib)
- **Tasks**: Celery + Redis (or RabbitMQ)
- **Vector DB**: Chroma (simple, embeddable)

### LLM & Embeddings
- **Local Option**: Ollama (Qwen/Llama/Gemma)
- **Cloud Option**: OpenAI API
- **Embeddings**: sentence-transformers (gte-small)

### Scraping
- **Search**: DuckDuckGo (duckduckgo-search)
- **RSS**: feedparser
- **HTML**: BeautifulSoup4

### Frontend
- **Framework**: Streamlit (simple, rapid) or Next.js (production)

### Email
- **Service**: SendGrid API / SMTPLib

---

## Development Principles

### Best Practices
1. **DRY (Don't Repeat Yourself)**
   - Shared utilities for common operations
   - Base classes for services
   - Reusable templates

2. **YAGNI (You Aren't Gonna Need It)**
   - Build only what's required per phase
   - Avoid premature optimization
   - Focus on MVP features first

3. **SOLID Principles**
   - **S**: Single Responsibility (separate services for scraping, RAG, email)
   - **O**: Open/Closed (extensible without modification)
   - **L**: Liskov Substitution (interfaces for LLM providers)
   - **I**: Interface Segregation (focused interfaces)
   - **D**: Dependency Inversion (depend on abstractions)

4. **Code Quality**
   - Type hints (Python typing)
   - Docstrings (Google style)
   - Clear naming conventions (snake_case for functions/variables)
   - Logging throughout
   - Error handling with proper exceptions

5. **Git Workflow**
   - Feature branches for major changes
   - Meaningful commit messages
   - Modular commits per phase/feature
   - No large monolithic commits

---

## Implementation Order

1. ✅ **Phase 1**: Setup & Infrastructure
2. ✅ **Phase 2**: Data Models
3. ✅ **Phase 3**: Authentication
4. ✅ **Phase 4**: News Collection
5. ✅ **Phase 5**: RAG Summarization
6. ✅ **Phase 6**: Newsletter
7. ✅ **Phase 7**: Web UI
8. ✅ **Phase 8**: Testing & Docs

---

## Risk Mitigation

1. **LLM Availability**: Support both local (Ollama) and cloud (OpenAI) options
2. **Scraping Rate Limits**: Implement delays and retry logic
3. **Vector DB Performance**: Start with Chroma, can migrate to Milvus if needed
4. **Email Deliverability**: Use SendGrid for production, SMTP for dev

---

## Next Steps

Once this plan is approved, we'll begin with Phase 1 and work through each phase systematically, committing changes in modular chunks.

