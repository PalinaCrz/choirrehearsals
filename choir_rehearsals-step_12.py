# === Stage 12: Слияние записей ===
# Project: ChoirRehearsals
def merge_singers(singer_a, singer_b):
    """Объединяет две записи певца, выбирая победителя для каждого поля."""
    winner = {}
    for field in singer_a:
        if field in singer_b:
            winner[field] = singer_a[field] if singer_a[field] >= singer_b[field] else singer_b[field]
        else:
            winner[field] = singer_a[field]
    return winner

if __name__ == "__main__":
    singer1 = {"name": "Иван", "part": "Сoprano", "phone": "123-456", "joined": "2020-01-15"}
    singer2 = {"name": "Мария", "part": "Soprano", "phone": "789-012", "joined": "2019-06-20"}
    merged = merge_singers(singer1, singer2)
    print(merged)
