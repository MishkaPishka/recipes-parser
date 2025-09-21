import os
from dataclasses import dataclass


@dataclass
class Config:
    AZURE_OPENAI_ENDPOINT: str
    AZURE_OPENAI_KEY: str
    AZURE_OPENAI_DEPLOYMENT: str
    OPENAI_API_KEY: str
    AZURE_DEPLOYMENT_VERSION: str
    USER_AGENT: str = "AllergenExtractor/1.0 (+https://example.com)"
    HTTP_TIMEOUT: int = 10
    RETRIES: int = 3
    LOG_LEVEL: str = "INFO"


def load_config() -> Config:
    return Config(
        AZURE_OPENAI_ENDPOINT=os.getenv("AZURE_OPENAI_ENDPOINT", ""),
        AZURE_OPENAI_KEY=os.getenv("AZURE_OPENAI_KEY", ""),
        AZURE_OPENAI_DEPLOYMENT=os.getenv("AZURE_OPENAI_DEPLOYMENT", ""),
        OPENAI_API_KEY=os.getenv("OPENAI_API_KEY", ""),

        AZURE_DEPLOYMENT_VERSION=os.getenv("AZURE_DEPLOYMENT_VERSION", ""),
        USER_AGENT=os.getenv("USER_AGENT", "AllergenExtractor/1.0"),
        HTTP_TIMEOUT=int(os.getenv("HTTP_TIMEOUT", "10")),
        RETRIES=int(os.getenv("RETRIES", "3")),
        LOG_LEVEL=os.getenv("LOG_LEVEL", "INFO"),
    )
