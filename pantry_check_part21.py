# === Stage 21: Просмотр истории ===
# Project: PantryCheck
PantryCheck.history_view

from datetime import datetime
from typing import List, Optional, Dict, Any


def _format_date(value: Optional[str]) -> str:
    if not value:
        return "—"
    try:
        parsed = datetime.fromisoformat(value)
        return parsed.strftime("%d.%m.%Y")
    except (ValueError, TypeError):
        return str(value)


def _product_label(record: Dict[str, Any]) -> str:
    name = record.get("name", "?")
    category = record.get("category", "")
    quantity = record.get("quantity", 0)
    if category:
        return f"{name} ({category})"
    return name


def _expiry_status(expiry: Optional[str]) -> str:
    if not expiry:
        return "без срока"
    today = datetime.now().date()
    try:
        expiry_date = datetime.fromisoformat(expiry).date()
        delta = (expiry_date - today).days
        if delta < 0:
            return f"просрочен на {abs(delta)} дн."
        if delta == 0:
            return "сегодня"
        if delta <= 3:
            return f"скоро ({delta} дн.)"
        return f"осталось {delta} дн."
    except (ValueError, TypeError):
        return "без срока"


def render_product_history(record: Dict[str, Any], movements: List[Dict[str, Any]]) -> str:
    header = f"#{record.get('id', '?')} · {_product_label(record)}"
    lines = [header, f"  срок годности: {_format_date(record.get('expiry'))} ({_expiry_status(record.get('expiry'))})", f"  количество: {record.get('quantity', 0)}"]
    lines.append("  история:")
    if not movements:
        lines.append("    (пусто)")
    for move in movements:
        action = move.get("action", "?")
        amount = move.get("amount", 0)
        date = move.get("date", "")
        note = move.get("note", "")
        detail = f"{amount} ед."
        if note:
            detail += f" · {note}"
        lines.append(f"    {_format_date(date)} — {action}: {detail}")
    return "\n".join(lines)


def format_product_history_compact(record: Dict[str, Any], movements: List[Dict[str, Any]]) -> str:
    return render_product_history(record, movements)
