from dataclasses import dataclass
from typing import List

from scraper_service.scrape_result import ScrapeResult


class IScraper:
    def scrape(self, url: str, html: str = None) -> ScrapeResult:
        raise NotImplementedError

@dataclass
class ScraperConfig:
    entity_schema_keys: List[str]
    entity_selectors: List[str]
    metadata_keys: List[str]
    schema_type: str

# Example config for
ingredientsrecipe_config = ScraperConfig(
    entity_schema_keys=["recipeIngredient", "ingredients", "recipeInstructions"],
    entity_selectors=[".ingredients", ".ingredient-list", ".recipe-instructions", ".instructions", "[itemprop=recipeInstructions]"],
    metadata_keys=["name", "description"],
    schema_type="Recipe"
)
ingredientsrecipe_config = ScraperConfig(
    # include both ingredient and instruction schema keys
    entity_schema_keys=[
        "name",                 # recipe title in JSON-LD
        "recipeIngredient",     # standard ingredient list
        "ingredients",          # alternative ingredient key
        "recipeInstructions",   # standard instructions (string or list)
        "instructions",         # alternative instructions key
    ],
    # selectors for title, ingredient lists, and instruction blocks
    entity_selectors=[
        "h1.headline",                  # common title
        "h1.entry-title",
        "h1.recipe-summary__h1",
        ".ingredients-section",
        ".ingredients",
        ".ingredient-list",
        ".ingredients-list",
        ".recipe-ingredients",
        "[itemprop=recipeIngredient]",
        ".instructions-section",
        ".instructions",
        ".recipe-instructions",
        ".directions",
        "[itemprop=recipeInstructions]",
    ],
    # metadata keys to capture page-level metadata
    metadata_keys=["name", "description"],
    schema_type="Recipe"
)

medicine_config = ScraperConfig(
    entity_schema_keys=["sideEffects", "contraindications"],
    entity_selectors=[".side-effects", ".contraindications"],
    metadata_keys=["name", "description"],
    schema_type="Drug"
)