# llm_service/llm_analyzer/jewish_holiday_analyzer.py
import json
import re
from typing import List
from llm_service.llm_conector.llm_client import LLMClient

class JewishHolidayAnalyzer:
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client
        self.jewish_holidays = [
            "Passover", "Rosh Hashanah", "Yom Kippur", "Sukkot", "Hanukkah", "Purim", "Shavuot", "Simchat Torah"
        ]

    def analyze_holiday(self, text: str, ingredient_candidates: List[str]) -> List[str]:
        system = (
            "You are an assistant that determines if a recipe is related to a Jewish holiday. "
            "Return a JSON array (e.g. [\"Passover\"]) with the names of relevant holidays, or an empty array if none."
        )
        user = (
            f"Jewish holidays: {json.dumps(self.jewish_holidays)}\n\n"
            f"Recipe text:\n{text[:4000]}\n\n"
            f"Ingredient candidates: {json.dumps(ingredient_candidates)}\n\n"
            "Task: From the recipe and ingredients, return a JSON array listing any Jewish holidays this recipe is typically associated with. "
            "Return only the JSON array."
        )
        messages = [
            {"role": "system", "content": system},
            {"role": "user", "content": user}
        ]
        content = self.llm_client.get_response(messages, temperature=0.0, max_tokens=100)
        try:
            arr = json.loads(content)
            if not isinstance(arr, list):
                raise ValueError("AI result not a JSON array")
            return [str(x).strip() for x in arr if isinstance(x, str)]
        except json.JSONDecodeError:
            m = re.search(r"\[.*\]", content, re.S)
            if m:
                arr = json.loads(m.group(0))
                return [str(x).strip() for x in arr if isinstance(x, str)]
            raise