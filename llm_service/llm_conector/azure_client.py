import requests
from llm_service.llm_conector.llm_client import LLMClient
from config import load_config
cfg = load_config()
# TODO -> remove config and replace with parameters passed to constructor
class AzureChatClient(LLMClient):
    def __init__(self, model: str = None, temperature: float = 0.3, max_tokens: int = 800):

        self.model = model or cfg.AZURE_OPENAI_DEPLOYMENT
        self.temperature = temperature
        self.max_tokens = max_tokens
        if not (cfg.AZURE_OPENAI_ENDPOINT and self.model and cfg.AZURE_DEPLOYMENT_VERSION and  cfg.AZURE_OPENAI_KEY):
            raise ValueError("Azure OpenAI configuration is incomplete.")
            # TODO be more specific
        self.endpoint = (
            cfg.AZURE_OPENAI_ENDPOINT.rstrip("/") +
            "/openai/deployments/" + self.model +
            "/chat/completions?api-version=" + cfg.AZURE_DEPLOYMENT_VERSION
        )
        self.api_key = cfg.AZURE_OPENAI_KEY

    def get_response(
        self,
        messages: list[dict],
        model: str = None,
        temperature: float = None,
        max_tokens: int = None
    ) -> str:
        model = model or self.model
        temperature = temperature if temperature is not None else self.temperature
        max_tokens = max_tokens if max_tokens is not None else self.max_tokens

        payload = {
            "messages": messages,
            # "max_tokens": max_tokens,
            # "temperature": temperature
        }
        headers = {
            "api-key": self.api_key,
            "Content-Type": "application/json",
        }
        resp = requests.post(self.endpoint, headers=headers, json=payload, timeout=15)
        resp.raise_for_status()
        json_response = resp.json()
        try:
            return json_response["choices"][0]["message"]["content"]
        except (KeyError, IndexError):
            raise ValueError("Unexpected response format from Azure OpenAI API")
