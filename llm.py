import os

from strands import Agent
from strands.models import Model


def build_model(temperature: float = 0.7) -> Model | None:
    provider = os.getenv("LLM_PROVIDER", "gemini").lower()
    model_id = os.getenv("LLM_MODEL", "gemini-2.5-flash-lite")
    if provider == "gemini":
        api_key = os.getenv("LLM_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if not api_key:
            return None
        from strands.models.gemini import GeminiModel

        return GeminiModel(client_args={"api_key": api_key}, model_id=model_id, params={"temperature": temperature})
    if provider == "openai":
        api_key = os.getenv("LLM_API_KEY")
        if not api_key:
            return None
        from strands.models.openai import OpenAIModel

        client_args = {"api_key": api_key}
        if os.getenv("LLM_BASE_URL"):
            client_args["base_url"] = os.getenv("LLM_BASE_URL")
        return OpenAIModel(client_args=client_args, model_id=model_id, params={"temperature": temperature})
    if provider == "anthropic":
        api_key = os.getenv("LLM_API_KEY")
        if not api_key:
            return None
        from strands.models.anthropic import AnthropicModel

        return AnthropicModel(
            client_args={"api_key": api_key}, model_id=model_id, max_tokens=1024, params={"temperature": temperature}
        )
    if provider == "ollama":
        from strands.models.ollama import OllamaModel

        return OllamaModel(
            host=os.getenv("LLM_BASE_URL", "http://localhost:11434"), model_id=model_id, temperature=temperature
        )
    return None


def complete(model: Model, prompt: str) -> str:
    agent = Agent(model=model, callback_handler=None)
    return str(agent(prompt))
