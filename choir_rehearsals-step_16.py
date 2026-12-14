# === Stage 16: История изменений ===
# Project: ChoirRehearsals
class Change:
    def __init__(self, field, old_value, new_value, note=""):
        self.field = field
        self.old_value = old_value
        self.new_value = new_value
        self.note = note

    def describe(self):
        if self.old_value == self.new_value:
            return "{} -> {}{}".format(self.field, self.new_value,
                                      (" ({})".format(self.note) if self.note else ""))
        return "{}: {} -> {}{}".format(self.field, self.old_value,
                                       self.new_value,
                                       (" ({})".format(self.note) if self.note else ""))


class Voice:
    def __init__(self, name, part, phone, join_date):
        self.name = name
        self.part = part
        self.phone = phone
        self.join_date = join_date
        self.changes = []

    def add_change(self, field, old_value, new_value, note=""):
        self.changes.append(Change(field, old_value, new_value, note))

    def change_name(self, new_name, note=""):
        old = self.name
        self.name = new_name
        self.add_change("name", old, new_name, note)

    def change_part(self, new_part, note=""):
        old = self.part
        self.part = new_part
        self.add_change("part", old, new_part, note)

    def change_phone(self, new_phone, note=""):
        old = self.phone
        self.phone = new_phone
        self.add_change("phone", old, new_phone, note)

    def change_join_date(self, new_date, note=""):
        old = self.join_date
        self.join_date = new_date
        self.add_change("join_date", old, new_date, note)

    def history(self):
        return list(self.changes)

    def history_since(self, date):
        return [c for c in self.changes if c.field not in date]

    def history_field(self, field):
        return [c for c in self.changes if c.field == field]

    def summary(self):
        return "{} ({}): {} изменений".format(self.name, self.part, len(self.changes))

    def __repr__(self):
        return "Voice(name={!r}, part={!r}, phone={!r}, join_date={!r})".format(
            self.name, self.part, self.phone, self.join_date)


class Choir:
    def __init__(self, name):
        self.name = name
        self.members = []

    def add_member(self, voice):
        self.members.append(voice)

    def remove_member(self, voice):
        self.members.remove(voice)

    def find(self, name):
        for voice in self.members:
            if voice.name == name:
                return voice
        return None

    def history(self, voice):
        return voice.history()
