"""
Configuration management for the Employee Events Dashboard
"""
import os
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Application configuration"""

    # Base paths
    BASE_DIR = Path(__file__).parent.parent
    ASSETS_DIR = BASE_DIR / 'assets'

    # Application settings
    APP_ENV = os.getenv('APP_ENV', 'development')
    APP_HOST = os.getenv('APP_HOST', '127.0.0.1')
    APP_PORT = int(os.getenv('APP_PORT', 5001))
    DEBUG = os.getenv('DEBUG', 'false').lower() == 'true'

    # Database settings
    DB_PATH = os.getenv('DB_PATH', 'python-package/employee_events/employee_events.db')
    DB_FULL_PATH = BASE_DIR / DB_PATH

    # Cache settings
    CACHE_ENABLED = os.getenv('CACHE_ENABLED', 'true').lower() == 'true'
    CACHE_TTL_MINUTES = int(os.getenv('CACHE_TTL_MINUTES', 60))
    CACHE_DIR = BASE_DIR / 'cache'

    # Logging settings
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_DIR = BASE_DIR / os.getenv('LOG_DIR', 'logs')

    # Model settings
    MODEL_PATH = ASSETS_DIR / os.getenv('MODEL_PATH', 'model.pkl')

    # Security settings
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', '127.0.0.1,localhost').split(',')

    @classmethod
    def validate(cls) -> bool:
        """
        Validate configuration

        Returns:
            True if configuration is valid, False otherwise
        """
        errors = []

        if not cls.DB_FULL_PATH.exists():
            errors.append(f"Database file not found: {cls.DB_FULL_PATH}")

        if not cls.MODEL_PATH.exists():
            errors.append(f"Model file not found: {cls.MODEL_PATH}")

        if cls.APP_ENV == 'production' and cls.SECRET_KEY == 'dev-secret-key-change-in-production':
            errors.append("SECRET_KEY must be changed in production")

        if errors:
            for error in errors:
                print(f"Configuration error: {error}")
            return False

        return True

    @classmethod
    def get_db_path(cls) -> Path:
        """Get database path"""
        return cls.DB_FULL_PATH

    @classmethod
    def get_model_path(cls) -> Path:
        """Get model path"""
        return cls.MODEL_PATH

    @classmethod
    def is_development(cls) -> bool:
        """Check if running in development mode"""
        return cls.APP_ENV == 'development'

    @classmethod
    def is_production(cls) -> bool:
        """Check if running in production mode"""
        return cls.APP_ENV == 'production'

# Create config instance
config = Config()
