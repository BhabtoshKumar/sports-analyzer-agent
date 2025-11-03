"""
Configuration management for the Sports Summarizer Agent.

This module handles all configuration settings using environment variables
with sensible defaults. Follows the dependency inversion principle by
providing a centralized configuration interface.
"""

from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Database Configuration
    database_url: str = Field(
        default="sqlite:///./sports_news.db",
        description="Database connection URL"
    )
    
    # JWT Configuration
    secret_key: str = Field(
        default="change-this-secret-key-in-production",
        description="Secret key for JWT token signing"
    )
    algorithm: str = Field(
        default="HS256",
        description="JWT algorithm"
    )
    access_token_expire_minutes: int = Field(
        default=30,
        description="JWT token expiration time in minutes"
    )
    
    # LLM Configuration
    llm_provider: str = Field(
        default="ollama",
        description="LLM provider: 'ollama' or 'openai'"
    )
    ollama_base_url: str = Field(
        default="http://localhost:11434",
        description="Ollama API base URL"
    )
    ollama_model: str = Field(
        default="qwen2:7b",
        description="Ollama model name"
    )
    openai_api_key: Optional[str] = Field(
        default=None,
        description="OpenAI API key (required if using OpenAI)"
    )
    
    # Embeddings Configuration
    embedding_model: str = Field(
        default="sentence-transformers/all-MiniLM-L6-v2",
        description="Embedding model name"
    )
    
    # Email Configuration
    email_provider: str = Field(
        default="sendgrid",
        description="Email provider: 'sendgrid' or 'smtp'"
    )
    sendgrid_api_key: Optional[str] = Field(
        default=None,
        description="SendGrid API key"
    )
    smtp_host: str = Field(
        default="smtp.gmail.com",
        description="SMTP server host"
    )
    smtp_port: int = Field(
        default=587,
        description="SMTP server port"
    )
    smtp_user: Optional[str] = Field(
        default=None,
        description="SMTP username"
    )
    smtp_password: Optional[str] = Field(
        default=None,
        description="SMTP password"
    )
    from_email: str = Field(
        default="noreply@sports-summarizer.com",
        description="From email address"
    )
    
    # Vector Database Configuration
    chroma_persist_dir: str = Field(
        default="./chroma_db",
        description="ChromaDB persistent directory"
    )
    
    # Application Settings
    log_level: str = Field(
        default="INFO",
        description="Logging level"
    )
    environment: str = Field(
        default="development",
        description="Environment: 'development' or 'production'"
    )
    
    class Config:
        """Pydantic configuration."""
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Global settings instance
settings = Settings()

