"""Reproducible public corpus loader; refuses unexpected bytes."""

import hashlib
from urllib.request import urlopen
from .config import DATA

URL = "https://raw.githubusercontent.com/clinc/oos-eval/master/data/data_full.json"
EXPECTED = "36923c3705a59e08fe9c3883d8bc2dd966ef93e22cb78ac41171782a698d56e0"


def ensure_data():
    if not DATA.exists():
        DATA.parent.mkdir(parents=True, exist_ok=True)
        with urlopen(URL, timeout=30) as response:
            payload = response.read()
        if hashlib.sha256(payload).hexdigest() != EXPECTED:
            raise ValueError("Unexpected dataset fingerprint")
        DATA.write_bytes(payload)
    if hashlib.sha256(DATA.read_bytes()).hexdigest() != EXPECTED:
        raise ValueError("Dataset fingerprint mismatch")
    return DATA


if __name__ == "__main__":
    print(ensure_data(), EXPECTED)
