# === Stage 19: Месячный отчёт ===
# Project: ChoirRehearsals
from datetime import datetime

MONTHS = ["январь", "февраль", "март", "апрель", "май", "июнь",
          "июль", "август", "сентябрь", "октябрь", "ноябрь", "декабрь"]


def _month_index(year, month):
    return datetime(year, month, 1)


def _rehearsals_in_month(rehearsals, year, month):
    count = 0
    for rehearsal in rehearsals:
        date = rehearsal["date"]
        if date.year == year and date.month == month:
            count += 1
    return count


def _attendance_in_month(attendance, year, month):
    count = 0
    for entry in attendance:
        date = entry["date"]
        if date.year == year and date.month == month:
            count += 1
    return count


def _participants_in_month(participants, year, month):
    count = 0
    for participant in participants:
        if participant["joined"] is not None:
            joined = participant["joined"]
            if joined.year == year and joined.month == month:
                count += 1
    return count


def build_month_report(year, month, rehearsals, attendance, participants):
    month_name = MONTHS[month - 1]
    label = f"{year} год, {month_name}"

    total_rehearsals = _rehearsals_in_month(rehearsals, year, month)
    total_attendance = _attendance_in_month(attendance, year, month)
    total_participants = _participants_in_month(participants, year, month)
    average_attendance = total_attendance / total_rehearsals if total_rehearsals else 0

    report = {
        "year": year,
        "month": month,
        "label": label,
        "total_rehearsals": total_rehearsals,
        "total_attendance": total_attendance,
        "participants": total_participants,
        "average_attendance": round(average_attendance, 2),
    }
    return report


def compare_with_previous_month(current, previous):
    if not previous:
        return {"comparison": "no_previous_data"}

    current_rehearsals = current["total_rehearsals"]
    previous_rehearsals = previous["total_rehearsals"]
    delta_rehearsals = current_rehearsals - previous_rehearsals

    current_avg = current["average_attendance"]
    previous_avg = previous["average_attendance"]
    delta_avg = current_avg - previous_avg

    comparison = {
        "rehearsals_delta": delta_rehearsals,
        "rehearsals_trend": "up" if delta_rehearsals > 0 else ("down" if delta_rehearsals < 0 else "same"),
        "average_attendance_delta": round(delta_avg, 2),
        "average_attendance_trend": "up" if delta_avg > 0 else ("down" if delta_avg < 0 else "same"),
    }
    return {"current": current, "previous": previous, "comparison": comparison}


def print_month_report(report):
    print(f"Месячный отчёт: {report['label']}")
    print(f"  Репетиций: {report['total_rehearsals']}")
    print(f"  Явка: {report['total_attendance']}")
    print(f"  Удостоверенные участники: {report['participants']}")
    print(f"  Средняя явка: {report['average_attendance']} чел.")


def print_month_comparison(comparison):
    if comparison["comparison"] == "no_previous_data":
        print("Нет данных за прошлый месяц")
        return
    print("Сравнение с прошлым месяцем:")
    print(f"  Репетиций: {comparison['comparison']['rehearsals_delta']} "
          f"({comparison['comparison']['rehearsals_trend']})")
    print(f"  Средняя явка: "
          f"{comparison['comparison']['average_attendance_delta']} "
          f"({comparison['comparison']['average_attendance_trend']})")
