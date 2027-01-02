# === Stage 27: Серии по дням ===
# Project: PantryCheck
def build_run_days(movements, days):
    """Собрать непрерывные отрезки дней с действиями.

    movements - список кортежей (date, action, product_id).
    days - число дней в году (обычно 365 или 366).
    Возвращает список кортежей (start_date, end_date, count) для
    подряд идущих дней, где день считается "живым", если по нему
    есть хотя бы одно действие.
    """
    if days <= 0:
        raise ValueError("days должен быть положительным")

    year_days = list(range(days))
    alive = [False] * days

    for date, action, product_id in movements:
        if date < 1 or date > days:
            continue
        alive[date - 1] = True

    runs = []
    run_start = None
    run_end = None

    for idx in range(days):
        if alive[idx]:
            if run_start is None:
                run_start = idx
                run_end = idx
            else:
                run_end = idx
        else:
            if run_start is not None:
                runs.append((run_start, run_end, run_end - run_start + 1))
                run_start = None
                run_end = None

    if run_start is not None:
        runs.append((run_start, run_end, run_end - run_start + 1))

    return runs


def group_by_product(movements, product_id):
    """Разбить движения по продукту, сохранив порядок дней."""
    buckets = {}
    for date, action, product_id in movements:
        buckets.setdefault(product_id, []).append((date, action))
    return buckets


def longest_run_days(movements, days):
    """Найти самый длинный подряд идущий отрезок дней с действиями."""
    runs = build_run_days(movements, days)
    if not runs:
        return 0
    best = max(runs, key=lambda r: r[2])
    return best[2]


def summarize_runs_by_product(movements, product_id, days):
    """Собрать отрезки дней с действиями только для одного продукта."""
    movements_of_product = [
        (date, action)
        for date, action, pid in movements
        if pid == product_id
    ]
    return build_run_days(movements_of_product, days)


def mark_expired(days_list):
    """Отметить дни, где срок годности уже истёк."""
    expired = []
    for start, end, count in days_list:
        expired.extend([(start, end) for _ in range(count)])
    return expired


if __name__ == "__main__":
    sample = [
        (15, "purchase", "milk"),
        (16, "consume", "milk"),
        (17, "consume", "milk"),
        (20, "consume", "milk"),
        (21, "consume", "milk"),
    ]
    print(build_run_days(sample, 30))
    print(longest_run_days(sample, 30))
    print(summarize_runs_by_product(sample, "milk", 30))
