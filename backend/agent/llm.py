"""
llm.py
-------
This file sets up the connection to the AI model (Gemini by default).

Beginner note: We keep this in its own file so that if you ever want to
switch from Gemini to OpenAI (or any other provider), you only need to
change the code in ONE place instead of hunting through the whole project.

We use LangChain's chat model wrapper because LangGraph (our agent
workflow engine) plugs directly into LangChain-compatible models.
"""

import os
from dotenv import load_dotenv

# Load variables from the .env file (API keys etc.) into the environment
load_dotenv()

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "gemini")  # "gemini" or "openai"


def get_llm():
    """
    Returns a ready-to-use chat model object.
    Both branches return an object with the same `.invoke(messages)` interface,
    so the rest of our code doesn't need to care which provider is active.
    """
    if LLM_PROVIDER == "openai":
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.4,
            api_key=os.getenv("OPENAI_API_KEY"),
        )
    else:
        # Default: Gemini
        from langchain_google_genai import ChatGoogleGenerativeAI

        return ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            temperature=0.4,
            google_api_key=os.getenv("GEMINI_API_KEY"),
        )


# A single shared LLM instance used across the whole agent
llm = get_llm()
