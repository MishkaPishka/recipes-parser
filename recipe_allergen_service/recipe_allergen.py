from sqlalchemy.exc import SQLAlchemyError
from http_client import RequestsHttpClient
from llm_service.ai_client import AIClient
from logger import setup_logger
from utils import hash_large_text
from recipe_allergen_service.db.crud import add_recipe, get_recipe_by_url
from recipe_allergen_service.db.db_setup import init_db_and_session
from recipe_allergen_service.db.models import AllergenData
from recipe_allergen_service.ingredient_parser import SimpleRecipeParser, format_recipe, ingredients_to_names
from scraper_service.configurable_scraper import ConfigurableScraper
from scraper_service.iscraper import ingredientsrecipe_config

logger = setup_logger("service")


class RecipeAllergenService:

    def __init__(self, http_client: RequestsHttpClient = None, scraper: ConfigurableScraper = None,
                 parser: SimpleRecipeParser = None, ai_client: AIClient = None):
        self.http: RequestsHttpClient = http_client or RequestsHttpClient()
        self.scraper: ConfigurableScraper = scraper or ConfigurableScraper(ingredientsrecipe_config)

        self.parser: SimpleRecipeParser = parser or SimpleRecipeParser()
        self.ai: AIClient = ai_client or AIClient()
        self.db = init_db_and_session() # TODO -> pass parameter in constructor

    def extract(self, url: str) -> dict:
        """
        Extract allergen information from a recipe URL.

        :param url: The URL of the recipe to process.
        :return: A dictionary containing the recipe, ingredients, allergens, and status.
        :raises ValueError: If the URL is invalid.
        """
        # Validate basic URL
        if not url.startswith("http://") and not url.startswith("https://"):
            raise ValueError("Invalid URL. Must start with http:// or https://")
            #TODO - return error here

        # connect to URL and get HTML
        logger.info("Fetching URL: %s", url)
        status, html = self.http.get(url)
        logger.info("Fetched URL with status: %d", status)

        scrape_res = self.scraper.scrape(url, html)

        recipe_as_string = format_recipe(scrape_res)
        ingredients = self.parser.parse(scrape_res.entities.get("recipeIngredient"))
        ingredients_names_to_check = ingredients_to_names(ingredients)

        if not (recipe_as_string and ingredients_names_to_check):
            logger.warning("No recipe or ingredients found in scraped data")
            return {
                "url": url,
                "recipe": "",
                "ingredient_candidates": "",
                "allergenic_ingredients": [],
                "status": "no_recipe_or_ingredients - not inserted to db"
            }
        # check if db contains the url with a hash of the html
        existing_allergen_data = self.check_db_for_existing_url_data(url, recipe_as_string)
        # if found, return it - no llm call needed
        if existing_allergen_data:
            logger.info("Returning existing allergen data from DB")
            return {
                "url": existing_allergen_data.url,
                "recipe": existing_allergen_data.recipe,
                "ingredient_candidates": existing_allergen_data.ingredients.split(','),
                "allergenic_ingredients": existing_allergen_data.allergens.split(
                    ',') if existing_allergen_data.allergens else [],
                "status": "from_db"  # TODO - enum?
            }

        try:
            ai_allergens = self.ai.analyze_allergens(recipe_as_string, ingredients_names_to_check)
            unique_ai_allergens = list(set(ai_allergens))
            recipe = add_recipe(self.db, url, recipe=recipe_as_string, ingredients=','.join(ingredients_names_to_check),
                                allergens=','.join(unique_ai_allergens), html_hash=hash_large_text(recipe_as_string))
            logger.info(f"Stored new allergen data in DB, url:{recipe.url}")
            return {
                "url": url,
                "recipe": recipe_as_string,
                "ingredient_candidates": ingredients_names_to_check,
                "allergenic_ingredients": unique_ai_allergens,
                "status": "ai allergens list -  inserted to db"

            }
        except SQLAlchemyError as e:
            logger.warning("DB insert failed, using fallback. Error: %s", e)
            return {
                "url": existing_allergen_data.url,
                "recipe": recipe_as_string,
                "ingredient_candidates": existing_allergen_data.ingredients.split(','),
                "allergenic_ingredients": unique_ai_allergens,
                "status": " db error"
            }
        except Exception as e:
            logger.warning("AI failed, using fallback. Error: %s", e)
            return {
                "url": existing_allergen_data.url,
                "recipe_as_string": recipe_as_string,
                "ingredient_candidates": existing_allergen_data.ingredients.split(','),
                "allergenic_ingredients": [],
                "status": "ai_failed - not inserted to db"
            }

    def check_db_for_existing_url_data(self, url: str, html: str) -> AllergenData | None:
        # check if db contains the url with a hash of the html
        # the idea behind the hash -> compare entire html (not simply recipe) without storing all of it,
        # since the output is always different it's not possible so we compare recipes
        hashed_html = hash_large_text(html)
        allergen_data: AllergenData = get_recipe_by_url(self.db, url)
        if allergen_data and allergen_data.html_hash == hashed_html:
            logger.info("Found existing DB entry for URL with matching hash")
            return allergen_data

        return None

    def store_in_db(self, url: str, html: str, receipe: str = '', ingredients: str = '', allergens: list = None):
        # store the url, html hash and allergens in db
        html_hash = hash_large_text(html)
        logger.info("Storing new recipe data in DB for URL: %s", url)
        add_recipe(self.db, url, receipe, ingredients, ','.join(allergens) if allergens else '', html_hash)
