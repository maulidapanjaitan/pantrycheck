# === Stage 14: Быстрые фильтры ===
# Project: PantryCheck
from datetime import datetime, timedelta

TODAY = datetime.now()
WEEK_THRESHOLD = timedelta(days=7)


def _as_date(value):
    if isinstance(value, datetime):
        return value.date()
    return value


def is_expired(product, reference=TODAY):
    expires = _as_date(product.get("expires"))
    if expires is None:
        return False
    return expires < reference


def is_current_week(product, reference=TODAY):
    expires = _as_date(product.get("expires"))
    if expires is None:
        return False
    return WEEK_THRESHOLD <= (expires - reference).days < 0


def filter_by_today(products, reference=TODAY):
    expires = _as_date(reference)
    return [
        p
        for p in products
        if _as_date(p.get("expires")) == expires
    ]


def filter_by_week(products, reference=TODAY):
    expires = _as_date(reference)
    return [
        p
        for p in products
        if WEEK_THRESHOLD <= (_as_date(p.get("expires")) - expires).days < 0
    ]


def filter_expired(products, reference=TODAY):
    return [
        p
        for p in products
        if _as_date(p.get("expires")) < _as_date(reference)
    ]


QUICK_FILTERS = {
    "today": filter_by_today,
    "week": filter_by_week,
    "expired": filter_expired,
}


def apply_quick_filter(products, name):
    handler = QUICK_FILTERS.get(name)
    if handler is None:
        raise KeyError(name)
    return handler(products)
