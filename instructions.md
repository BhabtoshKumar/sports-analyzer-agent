📌 Project PRD: Personalized Sports News Summarizer & Newsletter Agent
🎯 Goal
Build an AI-powered sports news assistant that:
Collects sports news daily (Football, NBA, NFL, etc.).
Summarizes events using RAG + Agents.
Lets users sign up/login, choose domains (e.g., NBA, Premier League, Manchester United).
Sends personalized newsletters and provides an interactive Q/A agent.

🔹 1. Features
1.1 Core News Summarizer
Ingest news from web search (DuckDuckGo, APIs, RSS).
Store news chunks in a vector DB (Milvus/FAISS/Chroma).
Summarize top stories daily/weekly (per domain).
Provide interactive Q/A (user can ask: “What were the top 3 NBA games this week?”).

1.2 User Management & Personalization
Sign-up/Login:
Store user accounts in SQLite/Postgres.
Use JWT-based authentication (FastAPI/NextAuth).
Preferences:
User chooses sports domains (Football, NBA, NFL, etc.).
Sub-categories: teams (e.g., Manchester United), leagues (e.g., Premier League).
Multi-select (e.g., Football + NBA).
Personalization:
Summarizer filters sources based on user preferences.
Curated daily/weekly digest for each user.

1.3 Newsletter & Delivery
Auto-generate email newsletters with daily/weekly summaries.
Each email includes:
Top news (based on user’s domain selection).
Quick stats (if available).
Links to full articles.
Delivery via SendGrid/Mailgun or a local email SMTP.
Option: PDF/Markdown digest downloadable via UI.

1.4 Web UI (Streamlit / Next.js + FastAPI backend)
Dashboard after login:
Shows latest AI-generated sports summaries.
Allows Q/A agent interaction (“Ask me about Manchester United this week”).
Settings page: change sports preferences.
Optional: add charts/visuals for performance metrics.

            ┌─────────────┐
            │ Web Scraper │──► Raw News (HTML/feeds)
            └─────┬───────┘
                  │
        ┌─────────▼───────────┐
        │   Chunking + Embed   │──► Vector DB (Milvus/FAISS)
        └─────────┬───────────┘
                  │
        ┌─────────▼──────────┐
        │   RAG Summarizer    │──► Summaries
        └─────────┬──────────┘
                  │
     ┌────────────▼───────────────┐
     │ Personalization Engine      │
     │ (Filter by user preferences)│
     └────────────┬───────────────┘
                  │
        ┌─────────▼─────────┐
        │  Delivery Layer    │──► Email Newsletter
        │  (SendGrid/SMTP)   │──► User Dashboard
        └────────────────────┘

🔹 3. Tech Stack
Backend / Orchestration:
FastAPI (user auth, APIs, newsletter trigger).
Celery/cron for scheduled newsletter jobs.
Data Layer:
Milvus/FAISS for embeddings.
Postgres/SQLite for users + preferences.
LLM Layer:
Local (Qwen, Llama2, Gemma via Ollama) or OpenAI for summarization.
Embeddings with gte-small (local) or OpenAI text-embedding-3-small.
Frontend:
Streamlit (simple UI) or Next.js + Tailwind (production-grade).
Email Delivery:
SendGrid/Mailgun API.
Or local SMTP for dev testing.

🔹 4. Example User Flow
Alice signs up → chooses Football + Manchester United.
System scrapes football + Man Utd related news daily.
Summarizer agent produces digest:

📰 Manchester United Weekly Digest
- United beat Chelsea 2-1 with Rashford scoring in 78th minute.
- Transfer Rumors: Talks with Benfica for midfielder João Neves.
- Injury Update: Varane expected to return next week.

Alice gets this in her email & can also log in to ask:
“How did Rashford perform this week?”
→ Agent answers with retrieved + summarized context.

5. Extensions
Add multi-modal outputs: highlight images, simple match charts.
Add trending sentiment (is coverage positive/negative?).