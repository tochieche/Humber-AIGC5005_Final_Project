from .db import connect


def list_bookings(path=None):
    con = connect(path)
    try:
        return [
            dict(row)
            for row in con.execute(
                "SELECT id,name,date,time,party,status FROM reservations ORDER BY date,time,id"
            )
        ]
    finally:
        con.close()
