import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

class TestBurger:
    def setup_method(self):
        self.burger = Burger()
        self.bun = Bun("black bun", 100)
        self.sauce = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        self.cutlet = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 200)

    def test_set_buns(self):
        self.burger.set_buns(self.bun)
        assert self.burger.bun == self.bun

    def test_add_ingredient(self):
        self.burger.add_ingredient(self.sauce)
        assert len(self.burger.ingredients) == 1
        assert self.burger.ingredients[0] == self.sauce

    def test_remove_ingredient(self):
        self.burger.add_ingredient(self.sauce)
        self.burger.add_ingredient(self.cutlet)
        self.burger.remove_ingredient(0)
        assert len(self.burger.ingredients) == 1
        assert self.burger.ingredients[0] == self.cutlet

    def test_move_ingredient(self):
        self.burger.add_ingredient(self.sauce)
        self.burger.add_ingredient(self.cutlet)
        self.burger.move_ingredient(0, 1)
        assert self.burger.ingredients[0] == self.cutlet
        assert self.burger.ingredients[1] == self.sauce

    def test_get_price(self):
        self.burger.set_buns(self.bun)
        self.burger.add_ingredient(self.sauce)
        self.burger.add_ingredient(self.cutlet)
        # 100*2 + 100 + 200 = 500
        assert self.burger.get_price() == 500

    def test_get_receipt(self):
        self.burger.set_buns(self.bun)
        self.burger.add_ingredient(self.sauce)
        receipt = self.burger.get_receipt()
        assert "black bun" in receipt
        assert "hot sauce" in receipt
        assert "Price: 300" in receipt
