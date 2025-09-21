import json
import re
from typing import List

from llm_service.llm_conector.llm_client import LLMClient


class AllergenAnalyzer:
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client
        self.known_allergens = [
    "celery",
    "cereals containing gluten (e.g. wheat)",
    "crustaceans (e.g. shrimp)",
    "eggs",
    "fish (e.g. cod)",
    "lupin",
    "milk",
    "molluscs (e.g.clam)",
    "mustard",
    "peanuts",
    "sesame seeds",
    "soybeans",
    "sulphur dioxide and sulphites",
    "tree nuts (e.g. almond)"
]

    #BASED ON EU REGULATIONS


    def analyze_allergens(self, text: str, ingredient_candidates: List[str]) -> List[str]:
        system = (
            "You are an assistant that extracts common allergenic ingredients from recipes. "
            "Return a JSON array (e.g. [\"milk\",\"eggs\"]) with unique canonical names and no extra text."
        )
        user = (
            f"Canonical allergens: {json.dumps(self.known_allergens)}\n\n"
            f"Recipe text:\n{text[:4000]}\n\n"
            f"Ingredient candidates: {json.dumps(ingredient_candidates)}\n\n"
            "Task: From the ingredient candidates, return a JSON array listing only those that are allergenic. "
            "Map synonyms to canonical names (e.g., 'almond' -> 'tree nuts', 'garbanzo' -> not a top allergen unless 'peanut'/'tree nuts'). "
            "Return only the JSON array."
        )
        messages = [
            {"role": "system", "content": system},
            {"role": "user", "content": user}
        ]
        content = self.llm_client.get_response(messages, temperature=0.0, max_tokens=200)
        try:
            arr = json.loads(content)
            if not isinstance(arr, list):
                raise ValueError("AI result not a JSON array")
            return [str(x).lower().strip() for x in arr if isinstance(x, str)]
        except json.JSONDecodeError:
            m = re.search(r"\[.*\]", content, re.S)
            if m:
                arr = json.loads(m.group(0))
                return [str(x).lower().strip() for x in arr if isinstance(x, str)]
            raise
