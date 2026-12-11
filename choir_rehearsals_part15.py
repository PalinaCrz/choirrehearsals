# === Stage 15: Смена статуса ===
# Project: ChoirRehearsals
from datetime import date

STATUSES = ("новичок", "участник", "старший", "выпускник")


class StatusError(Exception):
    pass


class Singer:
    def __init__(self, name, part, phone, join_date):
        self.name = name
        self.part = part
        self.phone = phone
        self.join_date = join_date
        self.status = "новичок"
        self.reasons = []

    def change_status(self, new_status, reason):
        if new_status not in STATUSES:
            raise StatusError(
                "Недопустимый статус: допустимы {}".format(STATUSES)
            )
        if self.status == "выпускник":
            raise StatusError("Выпускник не может менять статус")
        if new_status == self.status:
            raise StatusError("Статус уже {}".format(self.status))
        self.status = new_status
        self.reasons.append(reason)

    def __repr__(self):
        return "Singer(name={!r}, status={!r})".format(
            self.name, self.status
        )


if __name__ == "__main__":
    s = Singer("Иванова", "сопрано", "+79001112233", date(2020, 1, 5))
    print(s)
    s.change_status("участник", "стабильное выступление")
    print(s.reasons)
    s.change_status("выпускник", "по личным обстоятельствам")
    print(s)
    try:
        s.change_status("выпускник", "повторно")
    except StatusError as exc:
        print("ошибка:", exc)
