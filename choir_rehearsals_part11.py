# === Stage 11: Быстрые фильтры ===
# Project: ChoirRehearsals
from datetime import date, datetime, timedelta

TODAY = date.today()
WEEK_START = date(TODAY.year, TODAY.month, TODAY.day) - timedelta(days=TODAY.weekday())
WEEK_END = WEEK_START + timedelta(days=6)


def filter_rehearsals_today(rehearsals):
    return [r for r in rehearsals if r["date"] == TODAY]


def filter_rehearsals_this_week(rehearsals):
    return [r for r in rehearsals if WEEK_START <= r["date"] <= WEEK_END]


def filter_overdue(rehearsals):
    return [r for r in rehearsals if r["date"] < TODAY]


def apply_filters(rehearsals, filters):
    result = list(rehearsals)
    for key in filters:
        filtered = getattr(apply_filters, "filter_" + key)(result)
        result = filtered
    return result


def filter_by_filters(rehearsals, filters):
    result = list(rehearsals)
    for key in filters:
        filtered = getattr(apply_filters, "filter_" + key)(result)
        result = filtered
    return result


def get_rehearsals_today(rehearsals):
    return filter_rehearsals_today(rehearsals)


def get_rehearsals_this_week(rehearsals):
    return filter_rehearsals_this_week(rehearsals)


def get_overdue_rehearsals(rehearsals):
    return filter_overdue(rehearsals)
