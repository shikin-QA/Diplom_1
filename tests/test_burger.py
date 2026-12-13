import pytest


class TestBurgerInit:
    def test_init(self, burger):
        assert burger.bun is None
        assert burger.ingredients == []


class TestBurgerBuns:
    def test_set_buns(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun is mock_bun


class TestBurgerAddIngredient:
    def test_add_single(self, burger, mock_sauce):
        burger.add_ingredient(mock_sauce)
        assert burger.ingredients == [mock_sauce]

    def test_add_multiple(self, burger, mock_sauce, mock_filling):
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        assert burger.ingredients == [mock_sauce, mock_filling]


class TestBurgerRemoveIngredient:
    def test_remove(self, burger, mock_sauce, mock_filling):
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        burger.remove_ingredient(0)
        assert burger.ingredients == [mock_filling]

    def test_remove_invalid_index_raises(self, burger):
        with pytest.raises(IndexError):
            burger.remove_ingredient(0)


class TestBurgerMoveIngredient:
    def test_move(self, burger, mock_sauce, mock_filling):
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        burger.move_ingredient(0, 1)
        assert burger.ingredients == [mock_filling, mock_sauce]

    def test_move_same_index(self, burger, mock_sauce):
        burger.add_ingredient(mock_sauce)
        burger.move_ingredient(0, 0)
        assert burger.ingredients == [mock_sauce]


class TestBurgerGetPrice:
    def test_bun_only(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.get_price() == 200

    def test_bun_and_one_ingredient(self, burger, mock_bun, mock_sauce):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        assert burger.get_price() == 250

    def test_bun_and_multiple_ingredients(self, burger, mock_bun, mock_sauce, mock_filling):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        assert burger.get_price() == 320

    def test_no_bun_raises(self, burger):
        with pytest.raises(AttributeError):
            burger.get_price()


class TestBurgerGetReceipt:
    def test_receipt_bun_only(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        expected = "(==== black bun ====)\n(==== black bun ====)\n\nPrice: 200"
        assert burger.get_receipt() == expected

    def test_receipt_with_ingredients(self, burger, mock_bun, mock_sauce, mock_filling):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        expected = (
            "(==== black bun ====)\n"
            "= sauce hot sauce =\n"
            "= filling cutlet =\n"
            "(==== black bun ====)\n\n"
            "Price: 320"
        )
        assert burger.get_receipt() == expected

    def test_receipt_no_bun_raises(self, burger):
        with pytest.raises(AttributeError):
            burger.get_receipt()
