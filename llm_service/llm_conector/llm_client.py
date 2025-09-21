from abc import ABC, abstractmethod


class LLMClient(ABC):
    @abstractmethod
    def get_response(self, messages: list[dict], model: str = None,
                     temperature: float = None,
                     max_tokens: int = None) -> str:
        pass
