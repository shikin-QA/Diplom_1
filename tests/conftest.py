import pytest
from unittest.mock import Mock

from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


@pytest.fixture
def burger():
    from praktikum.burger import Burger
    return Burger()


@pytest.fixture
def mock_bun():
    bun = Mock(spec=Bun)
    bun.get_name.return_value = "black bun"
    bun.get_price.return_value = 100
    return bun


@pytest.fixture
def mock_sauce():
    ing = Mock(spec=Ingredient)
    ing.get_name.return_value = "hot sauce"
    ing.get_price.return_value = 50
    ing.get_type.return_value = INGREDIENT_TYPE_SAUCE
    return ing


@pytest.fixture
def mock_filling():
    ing = Mock(spec=Ingredient)
    ing.get_name.return_value = "cutlet"
    ing.get_price.return_value = 70
    ing.get_type.return_value = INGREDIENT_TYPE_FILLING
    return ing
