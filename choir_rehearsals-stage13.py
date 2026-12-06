# === Stage 13: Избранное ===
# Project: ChoirRehearsals
from datetime import date


class Singer:
    def __init__(self, name, section, phone, join_date):
        self.name = name
        self.section = section
        self.phone = phone
        self.join_date = join_date
        self.is_favorite = False

    def set_favorite(self, value=True):
        self.is_favorite = value

    def is_favorited(self):
        return self.is_favorite


def favorite_list(singers):
    return [s for s in singers if s.is_favorite]
