# === Stage 14: Статусы записей ===
# Project: ChoirRehearsals
from enum import Enum


class SingerLifecycleStatus(Enum):
    """Статусы жизненного цикла певца в хоре.

    Описывает все возможные состояния участника и
    допустимые переходы между ними для моделирования
    жизненного цикла членства в хоре.
    """

    APPLIED = "заявка"
    ACCEPTED = "принят"
    ACTIVE = "активный"
    ON_LEAVE = "на отпуске"
    RESIGNED = "покинул"

    PREVIOUS_STATES = {
        APPLIED: set(),
        ACCEPTED: {APPLIED},
        ACTIVE: {APPLIED, ACCEPTED},
        ON_LEAVE: {ACTIVE},
        RESIGNED: {ACTIVE, ON_LEAVE},
    }

    def is_reachable_from(self, other):
        return other in SingerLifecycleStatus.PREVIOUS_STATES[self]
