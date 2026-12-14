import os
from langchain_mistralai import ChatMistralAI


def get_llm(temperature: float = 0.3) -> ChatMistralAI:
    """Create a configured ChatMistralAI client, validating that MISTRAL_API_KEY is set."""
    api_key = os.getenv("MISTRAL_API_KEY")
    if not api_key:
        raise RuntimeError("MISTRAL_API_KEY is not set in the environment or .env file.")
    return ChatMistralAI(
        model="mistral-small-latest",
        mistral_api_key=api_key,
        temperature=temperature,
    )
