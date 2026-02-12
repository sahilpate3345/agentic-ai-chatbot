from pydantic import BaseModel
from typing import List


class RequestState(BaseModel):
    """
    Schema for incoming request to the AI agent.
    """

    model_name: str          # e.g. "llama3-8b-8192" or "gemini-1.5-flash"
    model_provider: str      # "Groq" or "Gemini"
    system_prompt: str       # System instruction for the AI
    messages: List[str]      # Conversation messages
    allow_search: bool       # Enable/disable web search tool
