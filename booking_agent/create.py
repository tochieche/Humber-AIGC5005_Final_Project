from datetime import datetime, timezone
from uuid import uuid4
from .contact import contact
from .slots import slot
from .capacity import remaining
from .db import connect


def create(payload, path=None, now=None):
    name, email = contact(payload.get("name"), payload.get("email"))
    day, clock, party = slot(payload.get("date"), payload.get("time"), payload.get("party"), now)
    con = connect(path)
    try:
        con.execute("BEGIN IMMEDIATE")
        if con.execute(
            "SELECT 1 FROM reservations WHERE date=? AND time=? AND email=? AND status='confirmed'",
            (day, clock, email),
        ).fetchone():
            raise ValueError("This contact already has a reservation in that slot")
        if remaining(con, day, clock) < party:
            raise ValueError("Not enough seats in this slot")
        ref = uuid4().hex[:12]
        con.execute(
            "INSERT INTO reservations VALUES (?,?,?,?,?,?,?,?)",
            (
                ref,
                name,
                email,
                day,
                clock,
                party,
                "confirmed",
                datetime.now(timezone.utc).isoformat(),
            ),
        )
        con.commit()
        return {
            "id": ref,
            "name": name,
            "date": day,
            "time": clock,
            "party": party,
            "status": "confirmed",
        }
    finally:
        con.close()
