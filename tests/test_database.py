from praktikum.database import Database
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


class TestDatabase:
    def test_init(self):
        db = Database()
        assert len(db.buns) == 3
        assert len(db.ingredients) == 6

    def test_available_buns(self):
        db = Database()
        buns = db.available_buns()
        assert isinstance(buns, list)
        assert len(buns) == 3
        assert all(isinstance(b, Bun) for b in buns)

    def test_available_ingredients(self):
        db = Database()
        ings = db.available_ingredients()
        assert isinstance(ings, list)
        assert len(ings) == 6
        assert all(isinstance(i, Ingredient) for i in ings)
