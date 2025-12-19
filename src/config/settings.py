"""
Application Configuration
Centralized settings management using Pydantic
"""

from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application settings and configuration"""
    
    # Application
    app_name: str = "Gmail API Login Alert System"
    app_version: str = "1.0.0"
    debug: bool = True
    
    # API Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    
    # Gmail API Configuration
    gmail_sender_email: str = "takawaleaditya7@gmail.com"
    gmail_receiver_email: str = "adityatakawale8@gmail.com"
    gmail_credentials_file: str = "credentials.json"
    gmail_token_file: str = "token.json"
    
    # OAuth 2.0 Scopes
    gmail_scopes: list[str] = ["https://www.googleapis.com/auth/gmail.send"]
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Singleton instance
settings = Settings()
