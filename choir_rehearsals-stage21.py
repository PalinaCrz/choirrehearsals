# === Stage 21: Серии по дням ===
# Project: ChoirRehearsals
from collections import Counter


def find_consecutive_streaks(actions, min_length=2):
    """
    Находит максимальные серии подряд идущих дней, в которые певец
    совершал действия (явка на репетицию, вступление и т. п.).

    actions: итерируемый объект, где каждый элемент - кортеж
             (дата_str, певец_str). Дата в формате "YYYY-MM-DD".
    min_length: минимальная длина серии для её включения в результат.

    Возвращает список кортежей (певец, список_дат).
    """
    days = set()
    for _date, singer in actions:
        try:
            days.add(_parse_date(_date))
        except ValueError:
            continue

    result = []
    for singer, dates in _group_by_singer(days).items():
        dates.sort()
        streaks = _extract_streaks(dates, min_length)
        result.extend((singer, streak) for streak in streaks)
    return result


def _parse_date(value):
    """
    Парсит строку даты в объект datetime.date.
    Считает валидным только формат "YYYY-MM-DD".
    """
    parts = value.split("-")
    if len(parts) != 3:
        raise ValueError(f"Неверный формат даты: {value!r}")
    year, month, day = parts
    return date(int(year), int(month), int(day))


def _group_by_singer(days):
    """Группирует множество дней по певцам."""
    grouped = {}
    for day in days:
        grouped.setdefault(day.singer, []).append(day)
    return grouped


class _Day:
    __slots__ = ("singer", "day")

    def __init__(self, singer, day):
        self.singer = singer
        self.day = day


def _extract_streaks(dates, min_length):
    """
    Разбивает отсортированный список дней на максимальные серии,
    в которых каждый следующий день идёт ровно на один день позже
    предыдущего.

    Возвращает список кортежей (first_date, last_date),
    для тех серий, длина которых не меньше min_length.
    """
    streaks = []
    start = dates[0]
    prev = dates[0]

    for current in dates[1:]:
        if current - prev == timedelta(days=1):
            prev = current
        else:
            if _is_complete(start, prev, min_length):
                streaks.append((start, prev))
            start = current
            prev = current

    if _is_complete(start, prev, min_length):
        streaks.append((start, prev))
    return streaks


def _is_complete(start, end, min_length):
    return (end - start).days + 1 >= min_length
