from datetime import date, datetime, time
from .config import MAX_PARTY


def slot(day, clock, party, now=None):
    now = now or datetime.now()
    if not isinstance(day, str) or not isinstance(clock, str):
        raise ValueError("Date and time must be text")
    d = date.fromisoformat(day)
    t = time.fromisoformat(clock)
    if (
        t.tzinfo
        or t.second
        or t.microsecond
        or t.minute not in (0, 30)
        or not time(11) <= t <= time(21)
    ):
        raise ValueError("Use a half-hour slot between 11:00 and 21:00")
    if datetime.combine(d, t) <= now:
        raise ValueError("Choose a future time")
    if isinstance(party, bool) or not str(party).isdigit() or not 1 <= int(party) <= MAX_PARTY:
        raise ValueError("Party size must be 1–8")
    return d.isoformat(), t.strftime("%H:%M"), int(party)
