from .store import DRAFTS, LOCK


def approve(payload):
    ref = payload.get("id")
    text = payload.get("text")
    if not isinstance(ref, str) or not isinstance(text, str) or not 1 <= len(text.strip()) <= 1000:
        raise ValueError("Valid draft reference and edited content required")
    with LOCK:
        record = DRAFTS.get(ref)
        if not record or record["status"] != "draft":
            raise ValueError("Draft not found or already approved")
        if record["channel"] == "email" and payload.get("consent") is not True:
            raise ValueError("Confirm recipient consent before approving an email")
        record.update(text=text.strip(), status="approved (simulated; not sent)")
        return dict(record)
