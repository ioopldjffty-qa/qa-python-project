import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from praktikum.bun import Bun


class TestBun:
    def test_get_name(self):
        bun = Bun("black bun", 100)
        assert bun.get_name() == "black bun"

    def test_get_price(self):
        bun = Bun("black bun", 100)
        assert bun.get_price() == 100

    def test_bun_initialization(self):
        bun = Bun("white bun", 200)
        assert bun.name == "white bun"
        assert bun.price == 200
