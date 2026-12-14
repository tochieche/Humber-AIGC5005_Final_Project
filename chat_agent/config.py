from pathlib import Path
import json
import os

ROOT = Path(__file__).resolve().parents[1]

SETTINGS = json.loads(
    Path(
        os.environ.get(
            "CAPSTONE_CONFIG",
            ROOT / "configs/base.json"
        )
    ).read_text()
)

DATA = ROOT / SETTINGS["data_path"]
REGISTRY = ROOT / SETTINGS["registry_path"]
REPORTS = ROOT / SETTINGS["reports_path"]

MODEL = ROOT / "models" / "intent.joblib"
METRICS = ROOT / "models" / "metrics.json"

SEED = SETTINGS["seed"]
INTENTS = frozenset(SETTINGS["intents"])