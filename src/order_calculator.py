"""Модуль расчета стоимости заказа для кофейни."""


def calculate_order_total(items: list[dict], discount_percent: float = 0.0) -> float:
    """Рассчитать итоговую стоимость заказа с учетом скидки.

    Args:
        items: Список позиций заказа. Каждый элемент — словарь с ключами
            "name" (str), "price" (float|int), "quantity" (int).
        discount_percent: Процент скидки (0–100). По умолчанию 0.0.

    Returns:
        Итоговая стоимость заказа после применения скидки.

    Raises:
        TypeError: Если типы входных данных некорректны.
        ValueError: Если значения входных данных некорректны.
    """
    # Валидация items
    if not isinstance(items, list):
        raise TypeError("items должен быть списком")

    if len(items) == 0:
        raise ValueError("items не может быть пустым")

    # Валидация каждой позиции
    for item in items:
        if not isinstance(item, dict):
            raise TypeError("каждый элемент items должен быть словарём")

        # Проверка name
        if "name" not in item or not isinstance(item["name"], str):
            raise TypeError("name должен быть строкой")

        if not item["name"].strip():
            raise ValueError("название товара не может быть пустым")

        # Проверка price (int или float, но не bool)
        if (
            "price" not in item
            or not isinstance(item["price"], (int, float))
            or isinstance(item["price"], bool)
        ):
            raise TypeError("price должен быть числом")

        # Проверка quantity (int, но не bool)
        if (
            "quantity" not in item
            or not isinstance(item["quantity"], int)
            or isinstance(item["quantity"], bool)
        ):
            raise TypeError("quantity должен быть целым числом")

        # Проверка значений price и quantity
        if item["price"] <= 0:
            raise ValueError("цена должна быть больше 0")

        if item["quantity"] <= 0:
            raise ValueError("количество должно быть больше 0")

    # Валидация discount_percent (int или float, но не bool)
    if (
        not isinstance(discount_percent, (int, float))
        or isinstance(discount_percent, bool)
    ):
        raise TypeError("discount_percent должен быть числом")

    if discount_percent < 0:
        raise ValueError("скидка не может быть меньше 0")

    if discount_percent > 100:
        raise ValueError("скидка не может быть больше 100")

    # Расчет итоговой стоимости
    subtotal = sum(item["price"] * item["quantity"] for item in items)
    total = subtotal * (1 - discount_percent / 100)
    return round(float(total), 2)