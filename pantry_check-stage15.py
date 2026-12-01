# === Stage 15: Поиск дубликатов ===
# Project: PantryCheck
from datetime import date


def normalize_name(name):
    """Нормализуем название: убираем лишние пробелы и приводим к нижнему регистру."""
    return name.strip().lower()


def normalize_category(category):
    """Нормализуем категорию: приводим к нижнему регистру и убираем лишние пробелы."""
    return category.strip().lower()


def normalize_expiration(expiration):
    """Нормализуем срок годности: приводим к формату 'YYYY-MM-DD'."""
    if isinstance(expiration, date):
        return expiration.isoformat()
    return str(expiration).strip()


def normalize_quantity(quantity):
    """Нормализуем количество: приводим к числу с плавающей точкой."""
    try:
        return float(quantity)
    except (TypeError, ValueError):
        return None


def is_duplicate(product, existing_products):
    """Проверяем, является ли продукт дубликатом уже существующих продуктов."""
    for existing in existing_products:
        if (
            normalize_name(product.name) == normalize_name(existing.name)
            and normalize_category(product.category) == normalize_category(existing.category)
            and normalize_quantity(product.quantity) == normalize_quantity(existing.quantity)
            and normalize_expiration(product.expiration) == normalize_expiration(existing.expiration)
        ):
            return True
    return False


def find_duplicates(products):
    """Находим дубликаты среди списка продуктов."""
    seen = []
    duplicates = []
    for product in products:
        if is_duplicate(product, seen):
            duplicates.append(product)
        else:
            seen.append(product)
    return duplicates


if __name__ == "__main__":
    class Product:
        def __init__(self, name, category, quantity, expiration):
            self.name = name
            self.category = category
            self.quantity = quantity
            self.expiration = expiration

    products = [
        Product("Молоко", "Молочные", 1, date(2024, 12, 1)),
        Product("молоко", "молочные", 1, date(2024, 12, 1)),
        Product("Хлеб", "Хлебобулочные", 2, date(2024, 12, 2)),
        Product("Сыр", "Молочные", 500, date(2024, 12, 3)),
    ]

    duplicates = find_duplicates(products)
    for duplicate in duplicates:
        print(f"Дубликат: {duplicate.name}")
