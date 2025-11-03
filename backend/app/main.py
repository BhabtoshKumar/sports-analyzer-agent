"""
FastAPI application entry point.

This module initializes the FastAPI application and includes all API routes.
Follows the open/closed principle by being extensible through route modules.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.api import auth, users

# Initialize FastAPI app
app = FastAPI(
    title="Sports Summarizer Agent API",
    description="AI-powered sports news summarization and newsletter service",
    version="0.1.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint to check API status."""
    return {
        "message": "Sports Summarizer Agent API",
        "version": "0.1.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


# Include API routers
app.include_router(auth.router)
app.include_router(users.router)

