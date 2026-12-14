from .config import CAPACITY


def remaining(con, day, clock):
    used = con.execute(
        "SELECT COALESCE(SUM(party),0) FROM reservations WHERE date=? AND time=? AND status='confirmed'",
        (day, clock),
    ).fetchone()[0]
    return CAPACITY - used
