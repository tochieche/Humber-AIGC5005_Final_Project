from threading import Lock
from uuid import uuid4

DRAFTS = {}
LOCK = Lock()


def new(channel, text, mode):
    ref = uuid4().hex[:12]
    with LOCK:
        DRAFTS[ref] = {"id": ref, "channel": channel, "text": text, "mode": mode, "status": "draft"}
        return dict(DRAFTS[ref])
