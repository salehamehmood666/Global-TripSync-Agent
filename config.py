"""
Configuration module for Multi-Tool API Agent
Loads environment variables from .env file
"""

import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables from .env file
env_path = Path(__file__).parent / '.env'
load_dotenv(dotenv_path=env_path)


class Config:
    """Configuration class to access environment variables"""
    
    # API Keys
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
    GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY', '')
    GOOGLE_CSE_ID = os.getenv('GOOGLE_CSE_ID', '')
    SERPAPI_KEY = os.getenv('SERPAPI_KEY', '')
    WEATHER_API_KEY = os.getenv('WEATHER_API_KEY', '')
    
    # Application Settings
    DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    MAX_HISTORY = int(os.getenv('MAX_HISTORY', '100'))
    
    # Database
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///agent.db')
    
    @classmethod
    def is_configured(cls, key: str) -> bool:
        """Check if an API key is configured"""
        value = getattr(cls, key, '')
        return bool(value and value != f'your_{key.lower()}_here')
    
    @classmethod
    def get_all_vars(cls) -> dict:
        """Get all environment variables as a dictionary"""
        return {
            key: value for key, value in cls.__dict__.items()
            if not key.startswith('_') and not callable(value)
        }
    
    @classmethod
    def display_config(cls) -> str:
        """Display configuration with masked API keys"""
        config_display = []
        config_display.append("=" * 60)
        config_display.append("CONFIGURATION STATUS")
        config_display.append("=" * 60)
        
        # API Keys
        config_display.append("\nAPI Keys:")
        api_keys = ['OPENAI_API_KEY', 'GOOGLE_API_KEY', 'GOOGLE_CSE_ID', 
                   'SERPAPI_KEY', 'WEATHER_API_KEY']
        for key in api_keys:
            value = getattr(cls, key, '')
            if cls.is_configured(key):
                masked = f"{value[:8]}...{value[-4:]}" if len(value) > 12 else "***"
                status = f"✓ {key}: {masked}"
            else:
                status = f"✗ {key}: Not configured"
            config_display.append(f"  {status}")
        
        # Application Settings
        config_display.append("\nApplication Settings:")
        config_display.append(f"  DEBUG: {cls.DEBUG}")
        config_display.append(f"  LOG_LEVEL: {cls.LOG_LEVEL}")
        config_display.append(f"  MAX_HISTORY: {cls.MAX_HISTORY}")
        
        # Database
        config_display.append("\nDatabase:")
        config_display.append(f"  DATABASE_URL: {cls.DATABASE_URL}")
        
        config_display.append("=" * 60)
        
        return "\n".join(config_display)


# Create a singleton instance
config = Config()


def get_env(key: str, default: str = '') -> str:
    """Get an environment variable value"""
    return os.getenv(key, default)


def set_env(key: str, value: str):
    """Set an environment variable (runtime only, doesn't persist to .env)"""
    os.environ[key] = value


if __name__ == "__main__":
    # Display configuration when run directly
    print(Config.display_config())

