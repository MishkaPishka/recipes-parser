# Recipe Allergen Scraper

## Overview
This project extracts allergenic ingredients from online recipes using scraping and AI-powered analysis. It supports EU allergen regulations and leverages LLMs (Large Language Models) to identify allergens from recipe text and ingredient lists.

## Features
- Scrapes recipe data from provided URLs
- Parses ingredients and identifies potential allergens
- Uses LLMs to map synonyms and extract canonical allergen names
- Modular architecture for scraping, parsing, and AI analysis
- Configurable via `config.py`

## Project Structure
```
config.py                     # Configuration settings
http_client.py                # HTTP client utilities
logger.py                     # Logging setup
main.py                       # CLI entry point
reuqirements.txt              # Python dependencies
utils.py                      # Utility functions
llm_service/                  # LLM integration and analyzers
recipe_allergen_service/      # Ingredient parsing and allergen extraction
scraper_service/              # Scraper implementations
```

## Installation
1. Clone the repository:
   ```cmd
   git clone <repo-url>
   cd scraper
   ```
2. Install dependencies:
   ```cmd
   pip install -r reuqirements.txt
   ```

## Configuration
- Edit `config.py` to set up API keys, LLM provider settings, or other options.
- Adjust logging in `logger.py` as needed.
- Database settings (if used) can be configured in `allergens.db` or related files.

## How to Run
Run the CLI to extract allergens from a recipe URL:
```cmd
python main.py <recipe_url> <recipe_url>
python main.py https://www.allrecipes.com/recipe/46822/indian-chicken-curry-ii/ https://www.allrecipes.com/recipe/24074/alysias-basic-meat-lasagna/
```
- If no URL is provided, a default recipe will be used.
- Output is a JSON array of detected allergens.

## Example
```cmd
python main.py https://www.allrecipes.com/recipe/46822/indian-chicken-curry-ii/
```
Output:
```
{
  "url": "https://www.allrecipes.com/recipe/46822/indian-chicken-curry-ii/",
  "recipe": "Recipe: Indian Chicken Curry\nDescription: This creamy Indian chicken curry has an unbeatable combination of flavors thanks to an array of aromatic warm spices, plain yogurt, and coconut milk.\nIngredients:- 3 tablespoons olive oil- 1 small onion, chopped- 2 cloves garlic, minced- 3 tablespoons curry powder- 1 teaspoon ground cinnamon- 1 teaspoon paprika- 1 bay leaf- 0.5 teaspoon grated fresh ginger root- 0.5 teaspoon white sugar- salt to taste- 2 skinless, boneless chicken breast halves - cut into bite-size pieces- 1 tablespoon tomato paste- 1 cup plain yogurt- 0.75 cup coconut milk- 0.5 lemon, juiced- 0.5 teaspoon cayenne pepper\nInstructions:1. Heat olive oil in a skillet over medium heat. Sauté onion until lightly browned.2. Stir in garlic, curry powder, cinnamon, paprika, bay leaf, ginger, sugar, and salt. Continue stirring for 2 minutes.3. Add chicken pieces, tomato paste, yogurt, and coconut milk. Bring to a boil, reduce heat, and simmer for 20 to 25 minutes.4. Remove bay leaf, and stir in lemon juice and cayenne pepper. Simmer 5 more minutes.5. Serve hot and enjoy!",
  "ingredient_candidates": [
    "oil",
    "chopped",
    "minced",
    "powder",
    "ground cinnamon",
    "paprika",
    "bay leaf",
    "root",
    "white sugar",
    "taste",
    "pieces",
    "tomato paste",
    "plain yogurt",
    "coconut milk",
    "lemon juiced",
    "cayenne pepper"
  ],
  "allergenic_ingredients": [
    "milk"
  ],
  "status": "ai allergens list -  inserted to db"
}
```

## Dependencies
- Python 3.11+
- See `reuqirements.txt` for required packages (e.g., requests, openai, etc.)

## Troubleshooting
- Ensure API keys are set in `config.py` for LLM access.
- Check logs in case of errors (see `logger.py`).
- For scraping issues, verify the recipe URL and site compatibility.

## TODO
- Add tests for each module
- Expand support for other use-cases (not only allergens)
- Api flask app
- Add error handling - in parser  
- Dockerize the application?