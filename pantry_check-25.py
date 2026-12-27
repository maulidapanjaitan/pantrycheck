# === Stage 25: Скользящее среднее ===
# Project: PantryCheck
import statistics
from collections import defaultdict


def sliding_mean(values, window, fill=None):
    """Вычисляет скользящее среднее по числовому показателю продукта.

    window - размер скользящего окна (1 или больше);
    fill - значение для заполнения, если в окне меньше window точек
    (None - такие окна пропускаются).
    """
    if window <= 0:
        raise ValueError("Размер окна должен быть больше нуля")

    result = []
    buffer = []
    for value in values:
        if not isinstance(value, (int, float)):
            raise TypeError("Все значения должны быть числовыми")
        buffer.append(value)
        if len(buffer) >= window:
            result.append(statistics.mean(buffer[-window:]))
            if fill is not None and len(buffer) < window:
                result[-1] = fill
    return result


def rolling_average_by_product(products, metric, window):
    """Группирует продукты по числовому показателю и считает скользящее
    среднее для каждого продукта.

    products - список объектов с атрибутом metric;
    metric - имя числового атрибута (например, 'количество' или 'срок_годности');
    window - размер скользящего окна.
    """
    grouped = defaultdict(list)
    for product in products:
        grouped[product].append(getattr(product, metric))

    averages = {}
    for product, values in grouped.items():
        averages[product] = sliding_mean(values, window)
    return averages
