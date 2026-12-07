# === Stage 17: Массовое обновление ===
# Project: PantryCheck
from __future__ import annotations


class Product:
    def __init__(self, name: str, category: str, quantity: int,
                 expiration_date: str) -> None:
        self.name = name
        self.category = category
        self.quantity = quantity
        self.expiration_date = expiration_date


class Movement:
    def __init__(self, product_name: str, quantity: int,
                 movement_type: str) -> None:
        self.product_name = product_name
        self.quantity = quantity
        self.movement_type = movement_type


def _match_products(products: list[Product],
                    conditions: dict[str, object]) -> list[Product]:
    matched: list[Product] = []
    for product in products:
        if all(
            getattr(product, key) == value
            for key, value in conditions.items()
        ):
            matched.append(product)
    return matched


def preview_changes(products: list[Product],
                    conditions: dict[str, object],
                    updates: dict[str, object]) -> list[dict]:
    matched = _match_products(products, conditions)
    preview: list[dict] = []
    for product in matched:
        preview.append({
            "name": product.name,
            "category": product.category,
            "quantity": product.quantity,
            "expiration_date": product.expiration_date,
            "changes": {
                key: (old, updates[key])
                for key, old in updates.items()
                if key in product.__dict__
            },
        })
    return preview


def apply_updates(products: list[Product],
                  conditions: dict[str, object],
                  updates: dict[str, object]) -> list[Product]:
    matched = _match_products(products, conditions)
    for product in matched:
        for key, value in updates.items():
            if key in product.__dict__:
                setattr(product, key, value)
    return matched


def generate_movements(products: list[Product],
                       conditions: dict[str, object],
                       updates: dict[str, object]) -> list[Movement]:
    matched = _match_products(products, conditions)
    movements: list[Movement] = []
    for product in matched:
        for key, value in updates.items():
            if key in product.__dict__:
                delta = value - getattr(product, key)
                if delta > 0:
                    movements.append(
                        Movement(product.name, delta, "add")
                    )
                elif delta < 0:
                    movements.append(
                        Movement(product.name, -delta, "remove")
                    )
    return movements
