"""Local demonstration server. No external services receive customer data."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import argparse
import json
import importlib

ROOT = Path(__file__).resolve().parent
FEATURES = {}
for name, module in [
    ("chat", "chat_agent.api"),
    ("booking", "booking_agent.api"),
    ("outreach", "outreach_agent.api"),
]:
    try:
        FEATURES[name] = importlib.import_module(module)
    except ModuleNotFoundError as error:
        if error.name != module.split(".")[0]:
            raise


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, value):
        payload = json.dumps(value).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/api/features":
            return self.reply(200, list(FEATURES))
        if path == "/api/bookings" and "booking" in FEATURES:
            return self.reply(200, FEATURES["booking"].list_bookings())
        name = {"/": "index.html", "/style.css": "style.css", "/app.js": "app.js"}.get(path)
        if name is None:
            return self.reply(404, {"error": "Not found"})
        data = (ROOT / "static" / name).read_bytes()
        self.send_response(200)
        self.send_header(
            "Content-Type",
            {"html": "text/html", "css": "text/css", "js": "application/javascript"}[
                name.split(".")[-1]
            ],
        )
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        path = urlsplit(self.path).path
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 16000:
                raise ValueError("Invalid request size")
            body = json.loads(self.rfile.read(length))
            if not isinstance(body, dict):
                raise ValueError("Expected a JSON object")
            if path == "/api/chat" and "chat" in FEATURES:
                return self.reply(200, FEATURES["chat"].respond(body))
            if path == "/api/voice" and "outreach" in FEATURES:
                return self.reply(200, FEATURES["outreach"].voice(body, FEATURES.get("chat")))
            if path == "/api/book" and "booking" in FEATURES:
                return self.reply(201, FEATURES["booking"].create(body))
            if path == "/api/cancel" and "booking" in FEATURES:
                return self.reply(200, FEATURES["booking"].cancel(body))
            if path == "/api/outreach" and "outreach" in FEATURES:
                return self.reply(200, FEATURES["outreach"].draft(body))
            if path == "/api/approve" and "outreach" in FEATURES:
                return self.reply(200, FEATURES["outreach"].approve(body))
            return self.reply(404, {"error": "Feature not included in this edition"})
        except (ValueError, KeyError, TypeError) as error:
            return self.reply(400, {"error": str(error)})
        except Exception as error:
            self.log_error("%s", type(error).__name__)
            return self.reply(500, {"error": "Internal error; see local terminal."})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    print(
        f"Capstone Feasibility Prototype for CodeFounder AI: http://127.0.0.1:{args.port} | {list(FEATURES)}"
    )
    ThreadingHTTPServer(("127.0.0.1", args.port), Handler).serve_forever()
