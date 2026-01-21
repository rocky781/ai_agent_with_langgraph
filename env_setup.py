"""
Example: Using LangGraph with environment variables
"""

import os
from dotenv import load_dotenv

load_dotenv()


def get_openai_api_key():
    """Get OpenAI API key from environment."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Warning: OPENAI_API_KEY not set")
    return api_key


def check_environment():
    """Check if environment is properly configured."""
    print("Environment Check")
    print("=" * 40)
    
    api_key = get_openai_api_key()
    print(f"OpenAI API Key: {'Set' if api_key else 'Not Set'}")
    
    required_vars = ["OPENAI_API_KEY"]
    missing = [var for var in required_vars if not os.getenv(var)]
    
    if missing:
        print(f"\nMissing environment variables: {', '.join(missing)}")
        print("Create a .env file with your API keys")
    else:
        print("\nAll required environment variables are set!")
    
    print("=" * 40)


if __name__ == "__main__":
    check_environment()
