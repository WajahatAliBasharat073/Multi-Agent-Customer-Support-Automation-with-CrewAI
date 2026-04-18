import os
from dotenv import load_dotenv

def get_openai_api_key():
    """
    Load the OpenAI API key from the .env file.
    """
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY is not set. Please check your .env file.")
    return api_key
