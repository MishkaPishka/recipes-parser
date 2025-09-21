from openai import OpenAI
from config import load_config
from llm_service.llm_conector.contants import DEFAULT_OPEN_AI_MODEL
from llm_service.llm_conector.llm_client import LLMClient


class OpenAIChatClient(LLMClient):
    def __init__(self, model=DEFAULT_OPEN_AI_MODEL, temperature=0.3, max_tokens=800):
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.cfg = load_config()
        self.client = OpenAI(api_key=self.cfg.OPENAI_API_KEY)

    def get_response(
        self,
        messages: list[dict],
        model: str = None,
        temperature: float = None,
        max_tokens: int = None
    ) -> str:
        response = self.client.chat.completions.create(
            model=model or self.model,
            messages=messages,
            # temperature=temperature if temperature is not None else self.temperature,
            # max_tokens=max_tokens if max_tokens is not None else self.max_tokens,
        )
        return response.choices[0].message.content