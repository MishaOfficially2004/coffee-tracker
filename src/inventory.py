"""Модуль учёта остатков ингредиентов для кофейни."""


class Inventory:
    """Учёт остатков ингредиентов на складе кофейни.

    Attributes:
        _stock: Словарь остатков ингредиентов в формате {имя: количество}.
    """

    def __init__(self) -> None:
        """Инициализировать пустой склад ингредиентов."""
        self._stock: dict[str, int] = {}

    def add_item(self, name: str, quantity: int) -> None:
        """Добавить ингредиент или увеличить его остаток.

        Args:
            name: Название ингредиента.
            quantity: Количество для добавления (должно быть > 0).

        Raises:
            TypeError: Если name не str или quantity не int (включая bool).
            ValueError: Если name пустая или consists из пробелов, или quantity <= 0.
        """
        if not isinstance(name, str):
            raise TypeError("имя ингредиента должно быть строкой")

        if not name.strip():
            raise ValueError("имя ингредиента не может быть пустым")
        name = name.strip()

        if not isinstance(quantity, int) or isinstance(quantity, bool):
            raise TypeError("количество должно быть целым числом")

        if quantity <= 0:
            raise ValueError("количество должно быть больше 0")

        if name in self._stock:
            self._stock[name] += quantity
        else:
            self._stock[name] = quantity

    def consume_item(self, name: str, quantity: int) -> None:
        """Списать указанное количество ингредиента.

        Args:
            name: Название ингредиента.
            quantity: Количество для списания (должно быть > 0).

        Raises:
            TypeError: Если name не str или quantity не int (включая bool).
            ValueError: Если name пустая или consists из пробелов, quantity <= 0,
                ингредиента нет в наличии или остатка недостаточно.
        """
        if not isinstance(name, str):
            raise TypeError("имя ингредиента должно быть строкой")

        if not name.strip():
            raise ValueError("имя ингредиента не может быть пустым")
        name = name.strip()

        if not isinstance(quantity, int) or isinstance(quantity, bool):
            raise TypeError("количество должно быть целым числом")

        if quantity <= 0:
            raise ValueError("количество должно быть больше 0")

        if name not in self._stock:
            raise ValueError(f"ингредиента '{name}' нет в наличии")

        if self._stock[name] < quantity:
            raise ValueError(f"недостаточно ингредиента '{name}'")

        self._stock[name] -= quantity
        if self._stock[name] == 0:
            del self._stock[name]

    def get_stock(self, name: str) -> int:
        """Вернуть текущий остаток ингредиента.

        Args:
            name: Название ингредиента.

        Returns:
            Текущий остаток ингредиента (0, если ингредиента нет).

        Raises:
            TypeError: Если name не str.
            ValueError: Если name пустая или consists из пробелов.
        """
        if not isinstance(name, str):
            raise TypeError("имя ингредиента должно быть строкой")

        if not name.strip():
            raise ValueError("имя ингредиента не может быть пустым")

        name = name.strip()

        return self._stock.get(name, 0)

    def get_low_stock(self, threshold: int = 5) -> dict[str, int]:
        """Вернуть ингредиенты с остатком <= threshold.

        Args:
            threshold: Порог низкого остатка (должен быть >= 0). По умолчанию 5.

        Returns:
            Словарь {имя: остаток} для ингредиентов с остатком <= threshold.

        Raises:
            TypeError: Если threshold не int (включая bool).
            ValueError: Если threshold < 0.
        """
        if not isinstance(threshold, int) or isinstance(threshold, bool):
            raise TypeError("порог должен быть целым числом")

        if threshold < 0:
            raise ValueError("порог не может быть меньше 0")

        return {
            name: qty
            for name, qty in self._stock.items()
            if qty <= threshold
        }