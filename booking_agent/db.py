import sqlite3
from .config import DB
from .schema import SCHEMA


def connect(path=None):
    con = sqlite3.connect(str(path or DB), timeout=5)
    con.row_factory = sqlite3.Row
    con.executescript(SCHEMA)
    return con
