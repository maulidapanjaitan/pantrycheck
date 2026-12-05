# === Stage 16: Слияние записей ===
# Project: PantryCheck
from typing import Any, Dict, List, Optional, Tuple


def _coalesce(values: List[Any]) -> Any:
    for value in values:
        if value is not None:
            return value
    return None


def _combine_single(field: str, a: Any, b: Any) -> Any:
    if field == "название":
        return a if a is not None else b
    if field == "категория":
        return a if a is not None else b
    if field == "количество":
        return (a or 0) + (b or 0)
    if field == "срок годности":
        return a if a is not None else b
    return None


def merge_products(
    left: Dict[str, Any],
    right: Dict[str, Any],
    winners: Dict[str, str],
) -> Dict[str, Any]:
    """Объединяет две записи продукта.

    Для каждого поля выбирается победитель по правилу winners:
    - "left" -> берётся поле из левой записи, если не None;
    - "right" -> берётся поле из правой записи, если не None;
    - "coalesce" -> берётся первый непустой из left/right.
    """
    merged: Dict[str, Any] = {}
    for field in left:
        merged[field] = _combine_single(field, left[field], right.get(field, None))
    for field in right:
        if field not in merged:
            merged[field] = right[field]

    for field, rule in winners.items():
        if field not in merged:
            continue
        if rule == "left":
            merged[field] = _coalesce([left.get(field), merged[field]])
        elif rule == "right":
            merged[field] = _coalesce([merged[field], right.get(field)])
        elif rule == "coalesce":
            merged[field] = _coalesce([left.get(field), merged[field], right.get(field)])

    return merged


def find_conflicts(
    left: Dict[str, Any],
    right: Dict[str, Any],
    winners: Dict[str, str],
) -> List[Tuple[str, Any, Any]]:
    """Возвращает список конфликтов для полей, где победитель неоднозначен.

    Конфликт есть, когда оба значения непустые, но они различаются.
    """
    conflicts: List[Tuple[str, Any, Any]] = []
    for field, rule in winners.items():
        l = left.get(field)
        r = right.get(field)
        if l is None or r is None:
            continue
        if rule in ("left", "right"):
            if l != r:
                conflicts.append((field, l, r))
            continue
        if l != r:
            conflicts.append((field, l, r))
    return conflicts


def merge_movements(
    left: Dict[str, Any],
    right: Dict[str, Any],
) -> Dict[str, Any]:
    """Объединяет движения: суммирует количество, берёт первую дату и описание.

    Движения могут быть суммирующими (приход, списание) или описательными.
    """
    merged: Dict[str, Any] = {}
    for field in left:
        if field == "количество":
            merged[field] = (left.get(field) or 0) + (right.get(field) or 0)
        else:
            merged[field] = left.get(field)
    for field in right:
        if field not in merged:
            if field == "количество":
                merged[field] = (left.get(field) or 0) + (right.get(field) or 0)
            else:
                merged[field] = right.get(field)
    return merged


def summarize_movements(
    movements: List[Dict[str, Any]],
    kind: str,
) -> Dict[str, Any]:
    """Агрегирует список движений одного вида в итоговую запись.

    Суммирует количество по всем движениям вида kind, берёт первую дату
    и описание.
    """
    total = 0
    date: Optional[str] = None
    description: Optional[str] = None
    for movement in movements:
        if movement.get("вид") != kind:
            continue
        total += movement.get("количество") or 0
        if date is None:
            date = movement.get("дата")
        if description is None:
            description = movement.get("описание")
    return {
        "вид": kind,
        "название": movements[0].get("название") if movements else None,
        "количество": total,
        "дата": date,
        "описание": description,
    }
