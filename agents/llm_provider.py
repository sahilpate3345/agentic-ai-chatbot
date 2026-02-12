import os
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI


def get_llm(provider, model):
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

    # 🔹 GROQ
    if provider == "Groq":
        if not GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY not found in environment")

        return ChatGroq(model=model, api_key=GROQ_API_KEY)

    # 🔹 GEMINI
    elif provider == "Gemini":
        if not GOOGLE_API_KEY:
            raise ValueError("GOOGLE_API_KEY not found in environment")

        return ChatGoogleGenerativeAI(
            model=model,
            google_api_key=GOOGLE_API_KEY
        )

    # 🔹 INVALID
    else:
        raise ValueError(f"Unknown provider: {provider}")
