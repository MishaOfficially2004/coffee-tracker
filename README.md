# Coffee Tracker

Учебный проект системы учёта заказов и остатков ингредиентов для кофейни. Разработан с применением методологий **Spec-Driven Development (SDD)**, **Test-Driven Development (TDD)** и ветвления через Pull Request с обязательным код-ревью.

## Реализованные модули

1. **Калькулятор стоимости заказа** (`src/order_calculator.py`)
   - Спецификация: `docs/specs/01-order-calculator.md`
   - Тесты: `tests/test_order_calculator.py`
   - Расчёт итоговой суммы заказа с учётом количества позиций, процентной скидки, округления до 2 знаков и валидации входных данных.

2. **Учёт остатков ингредиентов** (`src/inventory.py`)
   - Спецификация: `docs/specs/02-inventory.md`
   - Тесты: `tests/test_inventory.py`
   - Класс `Inventory` для пополнения, списания, проверки текущего остатка и поиска заканчивающихся позиций (`get_low_stock`), с нормализацией названий и очисткой нулевых остатков.

## Структура проекта

```text
coffee-tracker/
├── AGENTS.md                  # Правила разработки и стандарты для ИИ-агента
├── README.md                  # Описание проекта
├── docs/
│   └── specs/                 # Спецификации фич (SDD)
│       ├── 01-order-calculator.md
│       └── 02-inventory.md
├── src/                       # Исходный код модулей
│   ├── __init__.py
│   ├── order_calculator.py
│   └── inventory.py
└── tests/                     # Модульные тесты (pytest)
    ├── test_order_calculator.py
    └── test_inventory.py
```

## Процесс разработки

Каждая фича разрабатывалась в отдельной ветке (`feat/*`) по циклу:
1. Написание спецификации (`docs:` коммит).
2. Написание unit-тестов (`test:` коммит).
3. Реализация логики (`feat:` коммит).
4. Открытие Pull Request, проведение код-ревью и закрытие каждого замечания отдельным `fix:` коммитом перед слиянием в `main`.

## Запуск тестов и проверка покрытия

```powershell
python -m venv .venv
.\.venv\Scripts\pip install pytest pytest-cov
.\.venv\Scripts\pytest --cov=src --cov-report=term-missing
```