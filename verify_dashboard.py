"""Shared integration smoke test; no real contacts or network providers."""

from pathlib import Path
import subprocess
import tempfile
import os
import time
import json
from urllib.request import urlopen, Request
from urllib.error import HTTPError

ROOT = Path.cwd()


def call(url, path, body=None, expected=200):
    req = Request(
        url + path,
        data=None if body is None else json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        r = urlopen(req, timeout=5)
    except HTTPError as e:
        r = e
    with r:
        assert r.status == expected, (path, r.status, expected)
        return json.load(r)


def check(root, port, features, temp):
    url = f"http://127.0.0.1:{port}"
    proc = subprocess.Popen(
        ["python", "dashboard.py", "--port", str(port)],
        cwd=root,
        env={**os.environ, "FRONTDESK_DB": str(Path(temp) / f"{port}.sqlite3")},
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(50):
            try:
                assert call(url, "/api/features") == features
                break
            except OSError:
                time.sleep(0.2)
        else:
            raise RuntimeError("Server did not start")
        for route in ["/", "/app.js", "/style.css"]:
            with urlopen(url + route) as r:
                assert r.status == 200 and len(r.read()) > 100
        print(root.name, "HTTP assets + capabilities PASS")
        if "chat" in features:
            result = call(
                url, "/api/chat", {"text": "Please make me a restaurant reservation for two"}
            )
            assert result["intent"] == "restaurant_reservation"
            assert result["action"] == "booking"
            call(url, "/api/chat", {"text": ""}, 400)
            print("  ML chat:", result)
        if "booking" in features:
            payload = {
                "name": "Demo Guest",
                "email": "guest@example.invalid",
                "date": "2035-05-01",
                "time": "18:00",
                "party": 2,
            }
            result = call(url, "/api/book", payload, 201)
            assert result["status"] == "confirmed"
            assert call(url, "/api/bookings")[0]["id"] == result["id"]
            call(url, "/api/book", payload, 400)
            call(url, "/api/cancel", {"id": result["id"]})
            assert call(url, "/api/bookings")[0]["status"] == "cancelled"
            print("  Reservation create/list/duplicate rejection/cancel PASS")
        if "outreach" in features:
            result = call(url, "/api/voice", {"text": "Can I reserve a restaurant table"})
            assert result["mode"] == (
                "ml-intent" if "chat" in features else "standalone-rule-fallback"
            )
            print("  Voice transcript:", result["mode"])
            result = call(
                url,
                "/api/outreach",
                {
                    "channel": "email",
                    "purpose": "promotion",
                    "business": "Maple & Oak",
                    "details": "Dinner slots open",
                },
            )
            request = {"id": result["id"], "text": result["text"], "consent": False}
            call(url, "/api/approve", request, 400)
            final = call(url, "/api/approve", {**request, "consent": True})
            assert "not sent" in final["status"]
            print("  Email draft/consent rejection/approval PASS")
            result = call(
                url,
                "/api/outreach",
                {
                    "channel": "instagram",
                    "purpose": "promotion",
                    "business": "Maple & Oak",
                    "details": "Dinner slots open",
                },
            )
            assert (
                "not sent"
                in call(url, "/api/approve", {"id": result["id"], "text": result["text"]})["status"]
            )
            print("  Social caption/approval PASS")
    finally:
        proc.terminate()
        proc.wait()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp:
        check(ROOT, 8659, ["chat", "booking", "outreach"], temp)
    print("FINAL DASHBOARD HTTP SMOKE CHECKS PASS")
