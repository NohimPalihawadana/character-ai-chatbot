from openai import (
    OpenAI,
    APIError,
    AuthenticationError,
    RateLimitError,
    APITimeoutError,
)

from chatbot.config import get_api_key, get_model


def create_client() -> OpenAI:
    """Create and return an authenticated OpenAI client."""
    return OpenAI(api_key=get_api_key())


def generate_response(
    client: OpenAI,
    system_prompt: str,
    conversation_history: list[dict],
) -> str:
    """
    Generate an AI response using the selected persona
    and the conversation history.
    """

    try:
        response = client.responses.create(
            model=get_model(),
            instructions=system_prompt,
            input=conversation_history,
            max_output_tokens=500,
            store=False,
        )

        return response.output_text

    except AuthenticationError as error:
        raise RuntimeError(
            "Authentication failed. Check your OpenAI API key."
        ) from error

    except RateLimitError as error:
        raise RuntimeError(
            "API rate limit or available quota exceeded. "
            "Check your API usage and billing."
        ) from error

    except APITimeoutError as error:
        raise RuntimeError(
            "The request timed out. Please try again."
        ) from error

    except APIError as error:
        raise RuntimeError(
            "An OpenAI API error occurred. Please try again later."
        ) from error