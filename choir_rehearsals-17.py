# === Stage 17: Просмотр истории ===
# Project: ChoirRehearsals
def _join_dates(parts):
    if not parts:
        return "—"
    if len(parts) == 1:
        return parts[0]
    return " — ".join(parts)


def render_singer_history(singer):
    """Компактный вид истории одной записи певца.

    Показывает имя, партию, дату вступления и, если есть,
    список дат репетиций, в которых певец участвовал.
    """
    name = singer.get("name", "Певец")
    part = singer.get("part", "—")
    join_date = singer.get("join_date", "—")

    lines = [
        f"Певец: {name}",
        f"Партия: {part}",
        f"Вступил: {join_date}",
    ]

    rehearsal_dates = singer.get("rehearsal_dates", [])
    if rehearsal_dates:
        lines.append(f"Репетиции: {_join_dates(rehearsal_dates)}")
    else:
        lines.append("Репетиции: —")

    return "\n".join(lines)


def format_history_table(singers):
    """Формирует компактную таблицу истории для списка певцов."""
    rows = []
    for singer in singers:
        name = singer.get("name", "Певец")
        part = singer.get("part", "—")
        join_date = singer.get("join_date", "—")
        rows.append((name, part, join_date))

    if not rows:
        return "История пуста"

    headers = ("Певец", "Партия", "Вступил")
    width = len(headers)
    table = " | ".join(f"{h:<{width}}" for h in headers)
    separator = "-+-".join("-" * width for _ in headers)
    lines = [table, separator]
    for row in rows:
        lines.append(" | ".join(f"{cell:<{width}}" for cell in row))
    return "\n".join(lines)
