# src/ingredient_parser.py
import re
from typing import List
from dataclasses import dataclass
from logger import setup_logger
from scraper_service.scrape_result import ScrapeResult

logger = setup_logger("recipe_ingredient_parser")


@dataclass
class Ingredient:
    name: str
    quantity: str | None
    unit: str | None
    raw: str


class SimpleRecipeParser:
    # Removes quantities and returns a simplified name
    qty_re = re.compile(r"^\s*[\d/.,\s]+(?:\([^)]+\))?\s*")  # leading numbers like "1 1/2", "2", "200g"
    paren_re = re.compile(r"\([^)]*\)")
    unit_words = [
        "cup", "cups", "tbsp", "tsp", "teaspoon", "tablespoon", "pound", "lb", "oz", "ounce", "grams", "g", "kg", "ml",
        "l", "pinch", "slice", "slices",
        "כוס", "כוסות", "כף", "כפות", "כפית", "כפיות", "גרם", "גרמים", "ק\"ג", "מ\"ל", "ליטר", "פינץ'", "פרוסה",
        "פרוסות"
    ]

    def _strip_quantity(self, s: str) -> str:
        s = self.qty_re.sub("", s)
        return s

    def _strip_parentheses(self, s: str) -> str:
        return self.paren_re.sub("", s)

    def _pick_name(self, s: str) -> str:
        s = s.lower().strip()
        # remove measurements/units inside
        for u in self.unit_words:
            s = re.sub(rf"\b{re.escape(u)}\b", "", s)
        # remove excess punctuation
        s = re.sub(r"[^a-z0-9\s-]", "", s)
        s = re.sub(r"\s+", " ", s).strip()
        # heuristics: take last token(s)
        # If "all-purpose flour", return "flour"
        parts = s.split()
        if len(parts) > 2:
            # prefer last word
            return parts[-1]
        return s

    def parse(self, lines: List[str]) -> List[Ingredient]:
        out = []
        seen = set()
        for raw in lines:
            if not raw or not raw.strip():
                continue
            s = raw.strip()
            s2 = self._strip_quantity(s)
            s2 = self._strip_parentheses(s2)
            name = self._pick_name(s2)
            if not name:
                continue
            if name in seen:
                continue
            seen.add(name)
            out.append(Ingredient(name=name, quantity=None, unit=None, raw=raw))
        logger.debug("Parsed %d ingredient candidates", len(out))
        return out


def format_recipe(scrape_result: ScrapeResult) -> str:
    recipe_str = ""
    if not type(scrape_result.metadata) == dict or not type(scrape_result.entities) == dict:
        logger.warning("Invalid scrape_result format")
        return recipe_str
    name = scrape_result.metadata.get("name") or scrape_result.entities.get("name", [""])[0]
    description = scrape_result.metadata.get("description", "")
    ingredients = scrape_result.entities.get("recipeIngredient", [])
    instructions = scrape_result.entities.get("recipeInstructions", [])

    recipe_str += f"Recipe: {name}\n"
    if description:
        recipe_str += f"Description: {description}\n"
    recipe_str += "Ingredients:"
    for ing in ingredients:
        recipe_str += f"- {ing}"
    recipe_str += "\nInstructions:"
    for idx, step in enumerate(instructions, 1):
        text = step.get("text") if isinstance(step, dict) else str(step)
        recipe_str += f"{idx}. {text}"
    return recipe_str


def ingredients_to_names(ingredients: List[Ingredient]) -> List[str]:
    return [ing.name for ing in ingredients if ing.name]
