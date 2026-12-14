from .db import connect


def cancel(payload, path=None):
    ref = payload.get("id")
    if not isinstance(ref, str) or not ref:
        raise ValueError("Reservation reference is required")
    con = connect(path)
    try:
        cursor = con.execute(
            "UPDATE reservations SET status='cancelled' WHERE id=? AND status='confirmed'", (ref,)
        )
        if cursor.rowcount != 1:
            raise ValueError("Reservation not found or already cancelled")
        con.commit()
        return {"id": ref, "status": "cancelled"}
    finally:
        con.close()
