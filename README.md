# Sports Summarizer Agent

An AI-powered sports news assistant that collects, summarizes, and delivers personalized sports news to users based on their preferences.

## Features

- 📰 **Automated News Collection**: Scrapes sports news from web sources (DuckDuckGo, RSS feeds)
- 🤖 **AI-Powered Summarization**: Uses RAG (Retrieval Augmented Generation) to create intelligent summaries
- 👤 **User Personalization**: Users can choose sports domains, teams, and leagues
- 📧 **Newsletter Delivery**: Automated daily/weekly personalized newsletters
- 💬 **Interactive Q/A**: Ask questions about sports news and get AI-generated answers
- 🎯 **Multi-Domain Support**: Football, NBA, NFL, and more

## Architecture

```
Frontend (Streamlit) → FastAPI Backend → Processing Layer → Data Layer
                                    ↓
                    News Scraper → Vector DB → RAG Engine → Newsletter
```

## Project Structure

```
sports-analyzer-agent/
├── backend/
│   ├── app/
│   │   ├── models/          # Database models
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── api/             # API routes
│   │   ├── services/        # Business logic
│   │   ├── utils/           # Utilities
│   │   ├── config.py        # Configuration
│   │   ├── database.py      # DB connection
│   │   └── main.py          # FastAPI app
│   └── requirements.txt
├── scraper/                 # News collection module
├── rag/                     # RAG & summarization
├── newsletter/              # Newsletter generation
├── tests/                   # Test suite
├── scripts/                 # Utility scripts
└── logs/                    # Application logs
```

## Tech Stack

### Backend
- **Framework**: FastAPI (async, auto-documented API)
- **Database**: SQLite (dev) / PostgreSQL (production)
- **ORM**: SQLAlchemy
- **Authentication**: JWT (python-jose, passlib)

### AI & Embeddings
- **LLM**: Ollama (local) or OpenAI (cloud)
- **Embeddings**: sentence-transformers
- **Vector DB**: ChromaDB

### Other
- **Task Queue**: Celery + Redis
- **Email**: SendGrid / SMTP
- **Frontend**: Streamlit

## Setup Instructions

### Prerequisites

- Python 3.10+
- pip
- (Optional) Ollama for local LLM inference
- (Optional) Redis for Celery task queue

### Installation

1. **Clone the repository** (if not already done)
   ```bash
   git clone <repository-url>
   cd sports-analyzer-agent
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Initialize database**
   ```bash
   # Run database migrations (coming in Phase 2)
   ```

6. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```

   The API will be available at `http://localhost:8000`
   - API docs: `http://localhost:8000/api/docs`
   - ReDoc: `http://localhost:8000/api/redoc`

### Ollama Setup (Optional - for local LLM)

If using Ollama for local LLM inference:

```bash
# Install Ollama (macOS)
brew install ollama

# Pull a model
ollama pull qwen2:7b
# or
ollama pull llama2
```

## Development Phases

This project is being built in phases:

- ✅ **Phase 1**: Project Setup & Infrastructure
- ⏳ **Phase 2**: Data Models & Database
- ⏳ **Phase 3**: Authentication & User Management
- ⏳ **Phase 4**: News Collection & Processing
- ⏳ **Phase 5**: RAG Summarization Engine
- ⏳ **Phase 6**: Newsletter Generation & Delivery
- ⏳ **Phase 7**: Web UI (Streamlit)
- ⏳ **Phase 8**: Testing & Documentation

See `IMPLEMENTATION_PLAN.md` for detailed planning.

## Configuration

Key environment variables (see `.env.example`):

- `DATABASE_URL`: Database connection string
- `SECRET_KEY`: JWT secret key
- `LLM_PROVIDER`: `ollama` or `openai`
- `OLLAMA_MODEL`: Model name for Ollama
- `OPENAI_API_KEY`: Required if using OpenAI
- `SENDGRID_API_KEY`: Required for email delivery
- `CHROMA_PERSIST_DIR`: Vector database directory

## Code Quality

This project follows best practices:

- **DRY** (Don't Repeat Yourself): Shared utilities and reusable components
- **YAGNI** (You Aren't Gonna Need It): Build only what's needed
- **SOLID Principles**: Single responsibility, dependency inversion, etc.
- **Type Hints**: Full Python type annotations
- **Docstrings**: Google-style documentation
- **Error Handling**: Comprehensive exception handling

## Contributing

1. Follow the coding standards mentioned above
2. Write tests for new features
3. Update `CHANGELOG.txt` with your changes
4. Commit in modular chunks with clear messages

## License

[To be added]

## Changelog

See `CHANGELOG.txt` for detailed history of all code changes.
