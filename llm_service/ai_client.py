from typing import List
from config import load_config
from llm_service.llm_analyzer.allergen_analyzer import AllergenAnalyzer
from llm_service.llm_conector.azure_client import AzureChatClient
from llm_service.llm_conector.openai_client import OpenAIChatClient
from logger import setup_logger

# Set up a logger for the AI client
logger = setup_logger("ai_client")

# Load the configuration settings
cfg = load_config()

class AIClient:
    """
    A client for analyzing allergens using a language model (LLM).
    This class integrates with an LLM client and an allergen analyzer to process
    text and identify potential allergens in ingredient candidates.
    """

    def __init__(self):
        """
        Initialize the AIClient with an LLM client and an allergen analyzer.
        By default, the AzureChatClient is used as the LLM client.
        """
        # Uncomment the following line to use OpenAIChatClient instead of AzureChatClient
        # self.llm_client = OpenAIChatClient()
        self.llm_client = AzureChatClient()
        self.analyzer = AllergenAnalyzer(self.llm_client)

    def analyze_allergens(self, text: str, ingredient_candidates: List[str]) -> List[str]:
        """
        Analyze a given text and a list of ingredient candidates to identify allergens.

        :param text: The text to analyze (e.g., a recipe or ingredient list).
        :param ingredient_candidates: A list of ingredient names to check for allergens.
        :return: A list of allergens identified in the ingredient candidates.
        """
        return self.analyzer.analyze_allergens(text, ingredient_candidates)