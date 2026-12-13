import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestIngredient:
    @pytest.mark.parametrize("ing_type, name, price", [
        (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
        (INGREDIENT_TYPE_FILLING, "cutlet", 200),
        (INGREDIENT_TYPE_SAUCE, "chili sauce", 300.5),
    ])
    def test_getters(self, ing_type, name, price):
        ing = Ingredient(ing_type, name, price)
        assert ing.get_type() == ing_type
        assert ing.get_name() == name
        assert ing.get_price() == price
