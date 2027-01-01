# === Stage 22: Топ записей ===
# Project: ChoirRehearsals
def top_n_singers(singers, key, n):
    """
    Возвращает топ-N певцов по выбранному показателю.

    singers - список словарей с полями певца:
        {'name': str, 'part': str, 'phone': str, 'joined': str}
    key - имя поля, по которому ранжируем ('name', 'part', 'phone', 'joined')
    n - количество записей в результате

    Сортировка: по возрастанию даты вступления (кто раньше вошёл — тем выше),
    при равенстве даты — по имени.
    """
    def sort_key(singer):
        joined = singer.get('joined', '')
        # Дата в формате "YYYY-MM-DD" уже отсортируется как строка
        return (joined, singer.get('name', ''))

    return sorted(singers, key=sort_key, reverse=(key != 'joined'))[:n]


def top_n_by_singers():
    """Пример использования: найти 3 певцов, вошедших раньше всех."""
    singers = [
        {'name': 'Иванов', 'part': 'Сoprano', 'phone': '+7-900-111-22-33', 'joined': '2023-01-15'},
        {'name': 'Петрова', 'part': 'Аlt', 'phone': '+7-900-222-33-44', 'joined': '2022-09-01'},
        {'name': 'Сидоров', 'part': 'Baсk', 'phone': '+7-900-333-44-55', 'joined': '2022-09-01'},
        {'name': 'Козлова', 'part': 'Tenor', 'phone': '+7-900-444-55-66', 'joined': '2021-03-20'},
    ]
    top3 = top_n_singers(singers, 'joined', 3)
    for singer in top3:
        print(f"{singer['name']} ({singer['part']}) — {singer['joined']}")


if __name__ == '__main__':
    top_n_by_singers()
