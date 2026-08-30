import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from praktikum.database import Database

class TestDatabase:
    def setup_method(self):
        self.database = Database()

    def test_available_buns(self):
        buns = self.database.available_buns()
        assert len(buns) == 3
        assert buns[0].get_name() == "black bun"

    def test_available_ingredients(self):
        ingredients = self.database.available_ingredients()
        assert len(ingredients) == 6
