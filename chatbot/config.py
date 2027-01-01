import os
from pathlib import Path

from dotenv import load_dotenv

MAX_HISTORY_MESSAGES = 20

# Find the project's root directory.
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load environment variables from the project's .env file.
load_dotenv(PROJECT_ROOT / ".env")


def get_api_key() -> str:
    """Retrieve the OpenAI API key from environment variables."""
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key or api_key == "your_actual_api_key_here":
        raise ValueError(
            "OpenAI API key is missing. Please configure OPENAI_API_KEY "
            "in your .env file."
        )

    return api_key


def get_model() -> str:
    """Retrieve the configured OpenAI model."""
    return os.getenv("OPENAI_MODEL", "gpt-4o-mini")