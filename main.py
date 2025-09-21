import argparse
import json
from logger import setup_logger
from recipe_allergen_service.recipe_allergen import RecipeAllergenService

logger = setup_logger("cli")
DEFAULT_URL = "https://www.allrecipes.com/recipe/46822/indian-chicken-curry-ii/"

def main():
    """
    Main function to parse command-line arguments and extract allergenic ingredients
    from multiple recipe URLs.
    """
    parser = argparse.ArgumentParser(description="Extract allergenic ingredients from recipe URLs")
    parser.add_argument("urls", nargs="*", default=[DEFAULT_URL], help=f"Recipe URLs (default: {DEFAULT_URL})")
    args = parser.parse_args()

    svc = RecipeAllergenService()
    for url in args.urls:
        try:
            recipe_allergen_data = svc.extract(url)
            print(json.dumps(recipe_allergen_data, indent=2, ensure_ascii=False))
        except Exception as e:
            logger.error("Failed for %s: %s", url, e)

if __name__ == "__main__":
    main()