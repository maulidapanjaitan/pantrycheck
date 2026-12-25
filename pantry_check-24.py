# === Stage 24: Недельный отчёт ===
# Project: PantryCheck
from datetime import date, timedelta

CATEGORIES = (
    "Овощи",
    "Фрукты",
    "Молочные",
    "Мясо",
    "Крупы",
    "Напитки",
    "Замороженные",
    "Прочее",
)


def _format_date(value):
    if value is None:
        return "—"
    return value.strftime("%d.%m.%Y")


def _format_quantity(value):
    if value is None:
        return "—"
    return f"{value:g}"


def render_pantry_week_report(products, movements, week_start):
    end = week_start + timedelta(days=6)
    title = f"Недельный отчёт по кладовой\nза {week_start.strftime('%d.%m.%Y')} — {end.strftime('%d.%m.%Y')}"
    lines = [title, "=" * len(title), ""]

    products_in_week = {}
    for product in products:
        if week_start <= product.expiry <= end:
            products_in_week[product.name] = product

    movements_in_week = [
        m
        for m in movements
        if week_start <= m.date <= end
    ]

    lines.append(f"Ассортимент на конец недели ({len(products_in_week)} позиций):")
    if not products_in_week:
        lines.append("  Нет данных")
    else:
        header = f"{'Название':<20}{'Категория':<12}{'Кол-во':>8}{'Срок годности':>12}"
        lines.append(header)
        lines.append("-" * len(header))
        for name in sorted(products_in_week):
            product = products_in_week[name]
            lines.append(
                f"{name:<20}{product.category:<12}"
                f"{_format_quantity(product.quantity):>8}"
                f"{_format_date(product.expiry):>12}"
            )

    lines.append("")
    lines.append(f"Движения за неделю ({len(movements_in_week)} записей):")
    if not movements_in_week:
        lines.append("  Нет данных")
    else:
        header = f"{'Дата':>12}{'Тип':>8}{'Название':<20}{'Кол-во':>8}"
        lines.append(header)
        lines.append("-" * len(header))
        for movement in sorted(
            movements_in_week, key=lambda m: (m.date, m.kind)
        ):
            lines.append(
                f"{_format_date(movement.date):>12}{movement.kind:>8}"
                f"{movement.product_name:<20}"
                f"{_format_quantity(movement.quantity):>8}"
            )

    lines.append("")
    lines.append(
        f"Итого движений: {sum(m.quantity for m in movements_in_week if m.kind == 'add')} добавлено, "
        f"{abs(sum(m.quantity for m in movements_in_week if m.kind == 'remove'))} списано"
    )
    return "\n".join(lines)


def save_pantry_week_report(text, path):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
