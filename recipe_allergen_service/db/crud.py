# crud.py

from sqlalchemy.orm import Session

from recipe_allergen_service.db.models import AllergenData


def add_recipe(db: Session, url: str, recipe: str, ingredients: str, allergens: str, html_hash: str):
    """Insert a new recipe into the DB."""
    new_recipe = AllergenData(
        url=url,
        recipe=recipe,
        ingredients=ingredients,
        allergens=allergens,
        html_hash=html_hash
    )
    db.add(new_recipe)
    db.commit()
    db.refresh(new_recipe)
    return new_recipe


def get_recipe_by_url(db: Session, url: str)-> AllergenData | None:
    """Fetch a recipe by its URL.
    :rtype: object
    """
    return db.query(AllergenData).filter(AllergenData.url == url).first()
