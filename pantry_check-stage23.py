# === Stage 23: Общая сводка ===
# Project: PantryCheck
from collections import defaultdict


def summarize_inventory(products):
    total_by_name = defaultdict(int)
    total_by_category = defaultdict(int)
    categories = defaultdict(list)
    for product in products:
        name = product["name"]
        category = product["category"]
        quantity = product["quantity"]
        total_by_name[name] += quantity
        total_by_category[category] += quantity
        categories[category].append(product)
    return total_by_name, total_by_category, categories


def most_recent_records(movements, limit=5):
    sorted_movements = sorted(
        movements,
        key=lambda movement: movement["timestamp"],
        reverse=True,
    )
    return sorted_movements[:limit]


def inventory_report(products, movements, limit=5):
    total_by_name, total_by_category, categories = summarize_inventory(products)
    recent = most_recent_records(movements, limit)
    return {
        "total_by_name": dict(total_by_name),
        "total_by_category": dict(total_by_category),
        "categories": {category: products_list for category, products_list in categories.items()},
        "most_recent": recent,
    }


def print_inventory_report(report):
    print("Общее количество по продуктам:")
    for name, quantity in report["total_by_name"].items():
        print(f"  {name}: {quantity}")
    print("Распределение по категориям:")
    for category, quantity in report["total_by_category"].items():
        print(f"  {category}: {quantity}")
    print("Самые свежие записи:")
    for movement in report["most_recent"]:
        print(
            f"  {movement['timestamp']} - {movement['type']} - {movement['product']} - {movement['quantity']}"
        )
