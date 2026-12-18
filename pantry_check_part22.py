# === Stage 22: Скоро испортится ===
# Project: PantryCheck
def get_products_expiring_soon(products, days=7):
    """Возвращает продукты, у которых срок истекает в ближайшие `days` дней.

    Список `products` — последовательность объектов/словарей с полями
    ``name`` (название), ``category`` (категория), ``quantity`` (количество)
    и ``expiry_date`` (дата в формате ``YYYY-MM-DD`` или ``datetime.date``).

    Возвращается список кортежей ``(name, category, quantity, expiry_date, days_left)``
    отсортированный по возрастанию ``days_left``.
    """
    import datetime

    now = datetime.date.today()
    threshold = now + datetime.timedelta(days=days)

    result = []
    for product in products:
        if isinstance(product, dict):
            name = product["name"]
            category = product["category"]
            quantity = product["quantity"]
            expiry_date = product["expiry_date"]
        else:
            name = getattr(product, "name")
            category = getattr(product, "category")
            quantity = getattr(product, "quantity")
            expiry_date = getattr(product, "expiry_date")

        if isinstance(expiry_date, str):
            expiry_date = datetime.date.fromisoformat(expiry_date)

        if expiry_date > threshold:
            continue

        days_left = (expiry_date - now).days
        result.append((name, category, quantity, expiry_date, days_left))

    result.sort(key=lambda item: item[4])
    return result


def main():
    sample = [
        {"name": "Молоко", "category": "Молочные", "quantity": 2, "expiry_date": "2025-08-10"},
        {"name": "Хлеб", "category": "Хлебобулочные", "quantity": 1, "expiry_date": "2025-08-15"},
        {"name": "Сыр", "category": "Молочные", "quantity": 3, "expiry_date": "2026-01-01"},
        {"name": "Йогурт", "category": "Молочные", "quantity": 5, "expiry_date": "2025-08-05"},
    ]
    for item in get_products_expiring_soon(sample, days=7):
        print(f"{item[0]} ({item[1]}), кол-во: {item[2]}, истекает: {item[3]}, дней до: {item[4]}")


if __name__ == "__main__":
    main()
