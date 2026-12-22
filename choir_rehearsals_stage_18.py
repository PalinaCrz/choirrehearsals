# === Stage 18: Общая сводка ===
# Project: ChoirRehearsals
def summarize_singers(pervichi):
    """Сводка по всем певцам: общее количество, распределение по партиям и самые свежие записи о вступлении.

    Параметры
    ---------
    pervichi : list of dict
        Список словарей-объектов «певец» с ключами:
        имя, партия, телефон, дата вступления.
        Дата вступления хранится в строковом формате 'YYYY-MM-DD'.

    Возвращает
    ---------
    dict
        Словарь со следующими ключами:
        'total' - общее количество певцов;
        'by_party' - распределение количества певцов по партиям;
        'latest_joinings' - список певцов с самой поздней датой вступления.
    """
    if not pervichi:
        return {'total': 0, 'by_party': {}, 'latest_joinings': []}

    total = len(pervichi)
    by_party = {}
    for p in pervichi:
        party = p.get('pariya', 'без партии')
        by_party[party] = by_party.get(party, 0) + 1

    latest_joinings = []
    for p in pervichi:
        entry_date = p.get('data_vstupleniya', '')
        if not entry_date:
            continue
        latest_joinings.append(p)
    latest_joinings.sort(key=lambda p: p.get('data_vstupleniya', ''), reverse=True)

    return {'total': total, 'by_party': by_party, 'latest_joinings': latest_joinings}
