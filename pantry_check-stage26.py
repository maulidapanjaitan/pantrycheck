# === Stage 26: Аномальные значения ===
# Project: PantryCheck
from statistics import mean, stdev


def detect_anomalies(values, threshold=3.0):
    """Выявляет аномальные числовые значения простым статистическим методом.

    Используется метод Z-оценки: для каждого значения вычисляется, на сколько
    стандартных отклонений оно отличается от среднего. Значения, превышающие
    заданный порог, считаются аномальными.
    """
    if values is None or len(values) < 2:
        return []

    numeric_values = [v for v in values if isinstance(v, (int, float))]
    if len(numeric_values) < 2:
        return []

    avg = mean(numeric_values)
    std = stdev(numeric_values)
    if std == 0:
        return []

    anomalies = []
    for value in numeric_values:
        z_score = abs(value - avg) / std
        if z_score > threshold:
            anomalies.append({
                "value": value,
                "z_score": round(z_score, 2),
                "deviation": round(value - avg, 2),
            })

    return anomalies


def find_field_anomalies(products, field="quantity"):
    """Находит аномальные значения в указанном числовом поле продуктов.

    Аргумент products — список словарей, представляющих продукты.
    Аргумент field — название числового поля для проверки.
    Возвращает список аномалий с указанием продукта.
    """
    values = [product[field] for product in products if isinstance(product.get(field), (int, float))]
    if len(values) < 2:
        return []

    anomalies = detect_anomalies(values)
    result = []
    for anomaly in anomalies:
        for product in products:
            if product.get(field) == anomaly["value"]:
                result.append({
                    "product": product,
                    "field": field,
                    "value": anomaly["value"],
                    "z_score": anomaly["z_score"],
                    "deviation": anomaly["deviation"],
                })
                break

    return result
