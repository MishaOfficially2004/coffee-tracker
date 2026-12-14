"""Модульные тесты для src/inventory.py."""

import pytest

from src.inventory import Inventory


class TestInventoryInit:
    """Тесты инициализации Inventory."""

    def test_init_creates_empty_stock(self) -> None:
        """После создания склад пуст."""
        inventory = Inventory()
        assert inventory._stock == {}


class TestAddItem:
    """Тесты метода add_item."""

    def test_add_new_item(self) -> None:
        """Добавление нового ингредиента создаёт запись с заданным количеством."""
        inventory = Inventory()
        inventory.add_item("Зёрна кофе", 10)
        assert inventory.get_stock("Зёрна кофе") == 10

    def test_add_existing_item_increases_quantity(self) -> None:
        """Повторное добавление увеличивает остаток."""
        inventory = Inventory()
        inventory.add_item("Зёрна кофе", 10)
        inventory.add_item("Зёрна кофе", 5)
        assert inventory.get_stock("Зёрна кофе") == 15

    def test_add_item_returns_none(self) -> None:
        """Метод add_item не возвращает значение (None)."""
        inventory = Inventory()
        result = inventory.add_item("Молоко", 3)
        assert result is None

    def test_add_item_name_not_str_raises_typeerror(self) -> None:
        """name не str -> TypeError."""
        inventory = Inventory()
        with pytest.raises(TypeError, match="имя ингредиента должно быть строкой"):
            inventory.add_item(123, 5)  # type: ignore[arg-type]

    def test_add_item_quantity_not_int_raises_typeerror(self) -> None:
        """quantity не int -> TypeError."""
        inventory = Inventory()
        with pytest.raises(TypeError, match="количество должно быть целым числом"):
            inventory.add_item("Сахар", "5")  # type: ignore[arg-type]

    def test_add_item_quantity_bool_raises_typeerror(self) -> None:
        """quantity bool -> TypeError (bool — подкласс int)."""
        inventory = Inventory()
        with pytest.raises(TypeError, match="количество должно быть целым числом"):
            inventory.add_item("Сахар", True)

    def test_add_item_name_empty_raises_valueerror(self) -> None:
        """name пустая строка -> ValueError."""
        inventory = Inventory()
        with pytest.raises(ValueError, match="имя ингредиента не может быть пустым"):
            inventory.add_item("", 5)

    def test_add_item_name_whitespace_raises_valueerror(self) -> None:
        """name состоит из пробелов -> ValueError."""
        inventory = Inventory()
        with pytest.raises(ValueError, match="имя ингредиента не может быть пустым"):
            inventory.add_item("   ", 5)

    def test_add_item_quantity_zero_raises_valueerror(self) -> None:
        """quantity == 0 -> ValueError."""
        inventory = Inventory()
        with pytest.raises(ValueError, match="количество должно быть больше 0"):
            inventory.add_item("Сахар", 0)

    def test_add_item_quantity_negative_raises_valueerror(self) -> None:
        """quantity < 0 -> ValueError."""
        inventory = Inventory()
        with pytest.raises(ValueError, match="количество должно быть больше 0"):
            inventory.add_item("Сахар", -3)

    def test_add_item_with_spaces_normalizes_name(self) -> None:
        """Имя с пробелами по краям нормализуется при добавлении."""
        inventory = Inventory()
        inventory.add_item(" Кофе ", 10)
        assert inventory.get_stock("Кофе") == 10

    def test_add_item_spaces_and_existing_item_merge(self) -> None:
        """Добавление с пробелами объединяется с существующей записью без пробелов."""
        inventory = Inventory()
        inventory.add_item("Кофе", 5)
        inventory.add_item(" Кофе ", 3)
        assert inventory.get_stock("Кофе") == 8


class TestConsumeItem:
    """Тесты метода consume_item."""

    def test_consume_existing_item(self) -> None:
        """Списание уменьшает остаток."""
        inventory = Inventory()
        inventory.add_item("Зёрна кофе", 10)
        inventory.consume_item("Зёрна кофе", 3)
        assert inventory.get_stock("Зёрна кофе") == 7

    def test_consume_item_returns_none(self) -> None:
        """Метод consume_item не возвращает значение (None)."""
        inventory = Inventory()
        inventory.add_item("Молоко", 3)
        result = inventory.consume_item("Молоко", 1)
        assert result is None

    def test_consume_item_name_not_str_raises_typeerror(self) -> None:
        """name не str -> TypeError."""
        inventory = Inventory()
        with pytest.raises(TypeError, match="имя ингредиента должно быть строкой"):
            inventory.consume_item(123, 5)  # type: ignore[arg-type]

    def test_consume_item_quantity_not_int_raises_typeerror(self) -> None:
        """quantity не int -> TypeError."""
        inventory = Inventory()
        with pytest.raises(TypeError, match="количество должно быть целым числом"):
            inventory.consume_item("Сахар", "5")  # type: ignore[arg-type]

    def test_consume_item_quantity_bool_raises_typeerror(self) -> None:
        """quantity bool -> TypeError."""
        inventory = Inventory()
        with pytest.raises(TypeError, match="количество должно быть целым числом"):
            inventory.consume_item("Сахар", True)

    def test_consume_item_name_empty_raises_valueerror(self) -> None:
        """name пустая строка -> ValueError."""
        inventory = Inventory()
        with pytest.raises(ValueError, match="имя ингредиента не может быть пустым"):
            inventory.consume_item("", 5)

    def test_consume_item_name_whitespace_raises_valueerror(self) -> None:
        """name состоит из пробелов -> ValueError."""
        inventory = Inventory()
        with pytest.raises(ValueError, match="имя ингредиента не может быть пустым"):
            inventory.consume_item("   ", 5)

    def test_consume_item_quantity_zero_raises_valueerror(self) -> None:
        """quantity == 0 -> ValueError."""
        inventory = Inventory()
        with pytest.raises(ValueError, match="количество должно быть больше 0"):
            inventory.consume_item("Сахар", 0)

    def test_consume_item_quantity_negative_raises_valueerror(self) -> None:
        """quantity < 0 -> ValueError."""
        inventory = Inventory()
        with pytest.raises(ValueError, match="количество должно быть больше 0"):
            inventory.consume_item("Сахар", -3)

    def test_consume_unknown_item_raises_valueerror(self) -> None:
        """Списание неизвестного ингредиента -> ValueError."""
        inventory = Inventory()
        with pytest.raises(
            ValueError, match="ингредиента 'Чай' нет в наличии"
        ):
            inventory.consume_item("Чай", 1)

    def test_consume_insufficient_stock_raises_valueerror(self) -> None:
        """Недостаточно остатка -> ValueError."""
        inventory = Inventory()
        inventory.add_item("Зёрна кофе", 2)
        with pytest.raises(
            ValueError, match="недостаточно ингредиента 'Зёрна кофе'"
        ):
            inventory.consume_item("Зёрна кофе", 100)

    def test_consume_exact_stock_becomes_zero(self) -> None:
        """Списание всего остатка делает его равным 0."""
        inventory = Inventory()
        inventory.add_item("Зёрна кофе", 5)
        inventory.consume_item("Зёрна кофе", 5)
        assert inventory.get_stock("Зёрна кофе") == 0

    def test_consume_item_zero_stock_removed_from_low_stock(self) -> None:
        """После списания в ноль ингредиент удаляется из get_low_stock(threshold=0), но get_stock возвращает 0."""
        inventory = Inventory()
        inventory.add_item("Зёрна кофе", 5)
        inventory.consume_item("Зёрна кофе", 5)
        assert inventory.get_stock("Зёрна кофе") == 0
        assert inventory.get_low_stock(threshold=0) == {}

    def test_consume_item_with_spaces_normalizes_name(self) -> None:
        """Списание с пробелами по краям работает с нормализованным именем."""
        inventory = Inventory()
        inventory.add_item("Кофе", 10)
        inventory.consume_item("  Кофе  ", 4)
        assert inventory.get_stock("Кофе") == 6


class TestGetStock:
    """Тесты метода get_stock."""

    def test_get_stock_existing_item(self) -> None:
        """Возвращает текущий остаток существующего ингредиента."""
        inventory = Inventory()
        inventory.add_item("Зёрна кофе", 10)
        assert inventory.get_stock("Зёрна кофе") == 10

    def test_get_stock_unknown_item_returns_zero(self) -> None:
        """Для неизвестного ингредиента возвращается 0."""
        inventory = Inventory()
        assert inventory.get_stock("Молоко") == 0

    def test_get_stock_name_not_str_raises_typeerror(self) -> None:
        """name не str -> TypeError."""
        inventory = Inventory()
        with pytest.raises(TypeError, match="имя ингредиента должно быть строкой"):
            inventory.get_stock(123)  # type: ignore[arg-type]

    def test_get_stock_name_empty_raises_valueerror(self) -> None:
        """name пустая строка -> ValueError."""
        inventory = Inventory()
        with pytest.raises(ValueError, match="имя ингредиента не может быть пустым"):
            inventory.get_stock("")

    def test_get_stock_name_whitespace_raises_valueerror(self) -> None:
        """name состоит из пробелов -> ValueError."""
        inventory = Inventory()
        with pytest.raises(ValueError, match="имя ингредиента не может быть пустым"):
            inventory.get_stock("   ")

    def test_get_stock_with_spaces_normalizes_name(self) -> None:
        """get_stock с пробелами по краям находит ингредиент, добавленный без пробелов."""
        inventory = Inventory()
        inventory.add_item("Кофе", 10)
        assert inventory.get_stock(" Кофе ") == 10


class TestGetLowStock:
    """Тесты метода get_low_stock."""

    def test_get_low_stock_default_threshold(self) -> None:
        """По умолчанию threshold=5, возвращает ингредиенты с остатком <= 5."""
        inventory = Inventory()
        inventory.add_item("Зёрна кофе", 10)
        inventory.add_item("Молоко", 2)
        inventory.add_item("Сироп ванильный", 8)
        result = inventory.get_low_stock()
        assert result == {"Молоко": 2}

    def test_get_low_stock_custom_threshold(self) -> None:
        """Кастомный threshold включает ингредиенты с остатком <= threshold."""
        inventory = Inventory()
        inventory.add_item("Зёрна кофе", 10)
        inventory.add_item("Молоко", 2)
        inventory.add_item("Сироп ванильный", 8)
        result = inventory.get_low_stock(threshold=10)
        assert result == {"Зёрна кофе": 10, "Молоко": 2, "Сироп ванильный": 8}

    def test_get_low_stock_empty_inventory(self) -> None:
        """Пустой склад возвращает пустой словарь."""
        inventory = Inventory()
        assert inventory.get_low_stock() == {}

    def test_get_low_stock_threshold_zero(self) -> None:
        """threshold=0 возвращает только ингредиенты с остатком 0."""
        inventory = Inventory()
        inventory.add_item("Зёрна кофе", 5)
        assert inventory.get_low_stock(threshold=0) == {}

    def test_get_low_stock_threshold_not_int_raises_typeerror(self) -> None:
        """threshold не int -> TypeError."""
        inventory = Inventory()
        with pytest.raises(TypeError, match="порог должен быть целым числом"):
            inventory.get_low_stock(threshold="5")  # type: ignore[arg-type]

    def test_get_low_stock_threshold_bool_raises_typeerror(self) -> None:
        """threshold bool -> TypeError."""
        inventory = Inventory()
        with pytest.raises(TypeError, match="порог должен быть целым числом"):
            inventory.get_low_stock(threshold=True)

    def test_get_low_stock_threshold_negative_raises_valueerror(self) -> None:
        """threshold < 0 -> ValueError."""
        inventory = Inventory()
        with pytest.raises(ValueError, match="порог не может быть меньше 0"):
            inventory.get_low_stock(threshold=-1)