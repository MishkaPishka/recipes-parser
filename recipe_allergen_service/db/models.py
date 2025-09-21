# models.py
from sqlalchemy import Column, Integer, String, Text, UniqueConstraint

from recipe_allergen_service.db.db_setup import Base


class AllergenData(Base):
    __tablename__ = "allergens_data"
    id = Column(Integer, primary_key=True, autoincrement=True)
    url = Column(String, unique=True, nullable=False)
    recipe = Column(Text, nullable=False)
    ingredients = Column(Text, nullable=False)
    allergens = Column(String)
    html_hash = Column(String, unique=True, nullable=False)

    __table_args__ = (UniqueConstraint("html_hash", name="uq_hash"),)

    def __repr__(self):
        return f"<ScrapedRecipe(url={self.url}, hash={self.html_hash})>"

# Domain object (not tied to DB)
class Allergens:
    def __init__(self, website: str, text: str, allergens: str):
        self.website = website
        self.text = text
        self.allergens = allergens

    def __repr__(self):
        return f"<Allergens website={self.website}, allergens={self.allergens}>"
