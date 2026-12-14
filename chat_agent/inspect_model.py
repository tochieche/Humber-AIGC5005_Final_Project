import json
from .config import METRICS

if __name__ == "__main__":
    data = json.loads(METRICS.read_text())
    print("Counts:", data["audit"]["split_counts"])
    print("Potential leakage:", data["audit"]["exact_normalized_overlap"])
    print("Test scores:", {k: data["held_out"][k] for k in ("accuracy", "macro_f1")})
