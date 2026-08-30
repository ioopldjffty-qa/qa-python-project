import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

class TestIngredient:
    def test_get_price(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        assert ingredient.get_price() == 100

    def test_get_name(self):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 100)
        assert ingredient.get_name() == "cutlet"

    def test_get_type(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        assert ingredient.get_type() == INGREDIENT_TYPE_SAUCE

    def test_ingredient_initialization(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "sour cream", 200)
        assert ingredient.type == INGREDIENT_TYPE_SAUCE
        assert ingredient.name == "sour cream"
        assert ingredient.price == 200
