import pytest

from src.order_calculator import calculate_order_total


class TestCalculateOrderTotalNormalCalculation:
    """Тесты обычного расчёта стоимости заказа без скидки."""

    def test_single_item_no_discount(self):
        """Одна позиция, скидка 0%."""
        items = [{"name": "Капучино", "price": 250.0, "quantity": 2}]
        assert calculate_order_total(items) == 500.0

    def test_multiple_items_no_discount(self):
        """Несколько позиций, скидка 0%."""
        items = [
            {"name": "Капучино", "price": 250.0, "quantity": 2},
            {"name": "Круассан", "price": 120.0, "quantity": 1},
        ]
        assert calculate_order_total(items) == 620.0

    def test_integer_price_and_quantity(self):
        """Цена и количество переданы как int."""
        items = [{"name": "Чай", "price": 150, "quantity": 3}]
        assert calculate_order_total(items) == 450.0

    def test_single_item_quantity_one(self):
        """Одна позиция с количеством 1."""
        items = [{"name": "Эспрессо", "price": 150.0, "quantity": 1}]
        assert calculate_order_total(items) == 150.0

    def test_float_rounding(self):
        """Округление результата до 2 знаков после запятой."""
        items = [{"name": "Конфета", "price": 0.1, "quantity": 3}]
        # 0.1 * 3 = 0.30000000000000004, после round(..., 2) -> 0.3
        assert calculate_order_total(items) == 0.3


class TestCalculateOrderTotalDiscounts:
    """Тесты применения скидки."""

    def test_discount_10_percent(self):
        """Скидка 10%."""
        items = [{"name": "Латте", "price": 300.0, "quantity": 1}]
        assert calculate_order_total(items, discount_percent=10.0) == 270.0

    def test_discount_100_percent_free(self):
        """Скидка 100% — заказ бесплатный."""
        items = [{"name": "Эспрессо", "price": 150.0, "quantity": 3}]
        assert calculate_order_total(items, discount_percent=100.0) == 0.0

    def test_default_discount_is_zero(self):
        """Скидка по умолчанию 0.0."""
        items = [{"name": "Американо", "price": 200.0, "quantity": 2}]
        assert calculate_order_total(items) == 400.0

    def test_discount_as_integer(self):
        """Скидка передана как int (например, 10 вместо 10.0)."""
        items = [{"name": "Кофе", "price": 100.0, "quantity": 1}]
        assert calculate_order_total(items, discount_percent=10) == 90.0

    def test_discount_50_percent_multiple_items(self):
        """Скидка 50% на несколько позиций."""
        items = [
            {"name": "Капучино", "price": 200.0, "quantity": 2},
            {"name": "Круассан", "price": 100.0, "quantity": 1},
        ]
        # Подытог: 200*2 + 100*1 = 500. Со скидкой 50%: 250.0
        assert calculate_order_total(items, discount_percent=50.0) == 250.0


class TestCalculateOrderTotalValueError:
    """Тесты ValueError для некорректных значений."""

    def test_empty_items_list(self):
        """Пустой список позиций."""
        with pytest.raises(ValueError, match="items не может быть пустым"):
            calculate_order_total([])

    def test_empty_name(self):
        """Пустая строка в name."""
        items = [{"name": "", "price": 100.0, "quantity": 1}]
        with pytest.raises(ValueError, match="название товара не может быть пустым"):
            calculate_order_total(items)

    def test_whitespace_only_name(self):
        """name состоит только из пробелов."""
        items = [{"name": "   ", "price": 100.0, "quantity": 1}]
        with pytest.raises(ValueError, match="название товара не может быть пустым"):
            calculate_order_total(items)

    def test_negative_price(self):
        """Отрицательная цена."""
        items = [{"name": "Чай", "price": -50.0, "quantity": 1}]
        with pytest.raises(ValueError, match="цена должна быть больше 0"):
            calculate_order_total(items)

    def test_zero_price(self):
        """Цена равна нулю."""
        items = [{"name": "Чай", "price": 0, "quantity": 1}]
        with pytest.raises(ValueError, match="цена должна быть больше 0"):
            calculate_order_total(items)

    def test_negative_quantity(self):
        """Отрицательное количество."""
        items = [{"name": "Кофе", "price": 100.0, "quantity": -1}]
        with pytest.raises(ValueError, match="количество должно быть больше 0"):
            calculate_order_total(items)

    def test_zero_quantity(self):
        """Количество равно нулю."""
        items = [{"name": "Кофе", "price": 100.0, "quantity": 0}]
        with pytest.raises(ValueError, match="количество должно быть больше 0"):
            calculate_order_total(items)

    def test_discount_percent_negative(self):
        """Скидка меньше 0."""
        items = [{"name": "Кофе", "price": 100.0, "quantity": 1}]
        with pytest.raises(ValueError, match="скидка не может быть меньше 0"):
            calculate_order_total(items, discount_percent=-1.0)

    def test_discount_percent_above_100(self):
        """Скидка больше 100."""
        items = [{"name": "Кофе", "price": 100.0, "quantity": 1}]
        with pytest.raises(ValueError, match="скидка не может быть больше 100"):
            calculate_order_total(items, discount_percent=150.0)

    def test_value_error_on_second_invalid_item_price(self):
        """ValueError на второй некорректной позиции (цена)."""
        items = [
            {"name": "Кофе", "price": 100.0, "quantity": 1},
            {"name": "Чай", "price": -10.0, "quantity": 1},
        ]
        with pytest.raises(ValueError, match="цена должна быть больше 0"):
            calculate_order_total(items)

    def test_value_error_on_second_invalid_item_quantity(self):
        """ValueError на второй некорректной позиции (количество)."""
        items = [
            {"name": "Кофе", "price": 100.0, "quantity": 1},
            {"name": "Чай", "price": 50.0, "quantity": 0},
        ]
        with pytest.raises(ValueError, match="количество должно быть больше 0"):
            calculate_order_total(items)


class TestCalculateOrderTotalTypeError:
    """Тесты TypeError для некорректных типов данных."""

    def test_items_not_a_list(self):
        """items не является списком."""
        with pytest.raises(TypeError, match="items должен быть списком"):
            calculate_order_total("not a list")  # type: ignore[arg-type]

    def test_items_none(self):
        """items равен None."""
        with pytest.raises(TypeError, match="items должен быть списком"):
            calculate_order_total(None)  # type: ignore[arg-type]

    def test_items_is_dict(self):
        """items передан как словарь."""
        with pytest.raises(TypeError, match="items должен быть списком"):
            calculate_order_total({"name": "Кофе"})  # type: ignore[arg-type]

    def test_element_not_a_dict(self):
        """Элемент списка не является словарём."""
        with pytest.raises(TypeError, match="каждый элемент items должен быть словарём"):
            calculate_order_total(["Кофе"])  # type: ignore[list-item]

    def test_element_is_list(self):
        """Элемент списка является списком вместо словаря."""
        with pytest.raises(TypeError, match="каждый элемент items должен быть словарём"):
            calculate_order_total([["Кофе", 100.0, 1]])  # type: ignore[list-item]

    def test_missing_name_key(self):
        """Отсутствует ключ name."""
        items = [{"price": 100.0, "quantity": 1}]
        with pytest.raises(TypeError, match="name должен быть строкой"):
            calculate_order_total(items)

    def test_name_not_string(self):
        """name не является строкой."""
        items = [{"name": 123, "price": 100.0, "quantity": 1}]
        with pytest.raises(TypeError, match="name должен быть строкой"):
            calculate_order_total(items)

    def test_name_is_none(self):
        """name равен None."""
        items = [{"name": None, "price": 100.0, "quantity": 1}]
        with pytest.raises(TypeError, match="name должен быть строкой"):
            calculate_order_total(items)

    def test_missing_price_key(self):
        """Отсутствует ключ price."""
        items = [{"name": "Кофе", "quantity": 1}]
        with pytest.raises(TypeError, match="price должен быть числом"):
            calculate_order_total(items)

    def test_price_not_number(self):
        """price не является числом (строка)."""
        items = [{"name": "Кофе", "price": "100", "quantity": 1}]
        with pytest.raises(TypeError, match="price должен быть числом"):
            calculate_order_total(items)

    def test_price_is_none(self):
        """price равен None."""
        items = [{"name": "Кофе", "price": None, "quantity": 1}]
        with pytest.raises(TypeError, match="price должен быть числом"):
            calculate_order_total(items)

    def test_price_is_bool(self):
        """price является bool (True/False)."""
        items = [{"name": "Кофе", "price": True, "quantity": 1}]
        with pytest.raises(TypeError, match="price должен быть числом"):
            calculate_order_total(items)

    def test_missing_quantity_key(self):
        """Отсутствует ключ quantity."""
        items = [{"name": "Кофе", "price": 100.0}]
        with pytest.raises(TypeError, match="quantity должен быть целым числом"):
            calculate_order_total(items)

    def test_quantity_not_int(self):
        """quantity не является int (строка)."""
        items = [{"name": "Кофе", "price": 100.0, "quantity": "1"}]
        with pytest.raises(TypeError, match="quantity должен быть целым числом"):
            calculate_order_total(items)

    def test_quantity_is_float(self):
        """quantity является float (например, 1.5)."""
        items = [{"name": "Кофе", "price": 100.0, "quantity": 1.5}]
        with pytest.raises(TypeError, match="quantity должен быть целым числом"):
            calculate_order_total(items)

    def test_quantity_is_bool(self):
        """quantity является bool."""
        items = [{"name": "Кофе", "price": 100.0, "quantity": True}]
        with pytest.raises(TypeError, match="quantity должен быть целым числом"):
            calculate_order_total(items)

    def test_discount_percent_not_number(self):
        """discount_percent не является числом."""
        items = [{"name": "Кофе", "price": 100.0, "quantity": 1}]
        with pytest.raises(TypeError, match="discount_percent должен быть числом"):
            calculate_order_total(items, discount_percent="10")  # type: ignore[arg-type]

    def test_discount_percent_is_none(self):
        """discount_percent равен None."""
        items = [{"name": "Кофе", "price": 100.0, "quantity": 1}]
        with pytest.raises(TypeError, match="discount_percent должен быть числом"):
            calculate_order_total(items, discount_percent=None)  # type: ignore[arg-type]

    def test_discount_percent_is_bool(self):
        """discount_percent является bool."""
        items = [{"name": "Кофе", "price": 100.0, "quantity": 1}]
        with pytest.raises(TypeError, match="discount_percent должен быть числом"):
            calculate_order_total(items, discount_percent=True)  # type: ignore[arg-type]