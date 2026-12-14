from pathlib import Path
import os

DB = Path(
    os.environ.get("FRONTDESK_DB", Path(__file__).resolve().parents[1] / "reservations.sqlite3")
)
CAPACITY = 24
MAX_PARTY = 8
