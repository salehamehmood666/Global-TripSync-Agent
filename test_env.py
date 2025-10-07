"""
Test script to demonstrate environment variable loading
"""

from config import config, get_env
import os

print("\n" + "=" * 60)
print("ENVIRONMENT VARIABLES TEST")
print("=" * 60)

# Method 1: Using config class
print("\n1. Using Config Class:")
print(f"   OPENAI_API_KEY: {config.OPENAI_API_KEY}")
print(f"   DEBUG: {config.DEBUG}")
print(f"   LOG_LEVEL: {config.LOG_LEVEL}")
print(f"   MAX_HISTORY: {config.MAX_HISTORY}")

# Method 2: Using get_env function
print("\n2. Using get_env() function:")
print(f"   WEATHER_API_KEY: {get_env('WEATHER_API_KEY', 'not_set')}")
print(f"   DATABASE_URL: {get_env('DATABASE_URL')}")

# Method 3: Using os.getenv directly
print("\n3. Using os.getenv() directly:")
print(f"   GOOGLE_API_KEY: {os.getenv('GOOGLE_API_KEY', 'not_set')}")
print(f"   SERPAPI_KEY: {os.getenv('SERPAPI_KEY', 'not_set')}")

# Display full configuration
print("\n" + config.display_config())

# Check if keys are configured
print("\n4. Checking API Key Configuration:")
keys_to_check = ['OPENAI_API_KEY', 'GOOGLE_API_KEY', 'SERPAPI_KEY']
for key in keys_to_check:
    is_configured = config.is_configured(key)
    status = "✓ Configured" if is_configured else "✗ Not configured"
    print(f"   {key}: {status}")

print("\n" + "=" * 60)

