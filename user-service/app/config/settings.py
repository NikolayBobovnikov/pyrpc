"""
Settings configuration for User Service.
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings:
    # Database configuration
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///data/users.db")
    
    # JWT configuration
    JWT_SECRET = os.getenv("JWT_SECRET", "your-super-secret-jwt-key-here")
    JWT_EXPIRATION_HOURS = int(os.getenv("JWT_EXPIRATION_HOURS", "24"))
    
    # Server configuration
    SERVER_HOST = os.getenv("SERVER_HOST", "127.0.0.1")
    SERVER_PORT = int(os.getenv("SERVER_PORT", "5001"))
    
    # Logging configuration
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
    # External service URLs
    ENVIRONMENT_SERVICE_URL = os.getenv("ENVIRONMENT_SERVICE_URL", "http://localhost:5002")

# Create settings instance
settings = Settings()