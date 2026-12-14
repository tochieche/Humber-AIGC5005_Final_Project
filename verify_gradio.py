"""Exercise the running Gradio API in both valid-model and missing-model modes."""

from pathlib import Path
import os
import subprocess
import sys
import time
from urllib.request import urlopen
from gradio_client import Client


def check(port, version=None):
    env = {
        **os.environ,
        "GRADIO_SERVER_PORT": str(port),
        "GRADIO_ANALYTICS_ENABLED": "False",
        "NO_PROXY": "127.0.0.1,localhost",
        "no_proxy": "127.0.0.1,localhost",
    }
    if version:
        env["FRONTDESK_MODEL_VERSION"] = version
    cmd = [sys.executable, "app.py"]
    process = subprocess.Popen(
        cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True
    )
    url = f"http://127.0.0.1:{port}"
    try:
        for _ in range(60):
            try:
                with urlopen(url, timeout=1) as r:
                    assert r.status == 200
                break
            except OSError:
                time.sleep(0.5)
        else:
            raise RuntimeError("Gradio app did not start")
        c = Client(url, verbose=False)
        if version:
            result = c.predict("hello", api_name="/predict")
            assert "Model missing" in result
            return f"Missing model (FRONTDESK_MODEL_VERSION={version}): {result}"
        result = c.predict("Please make me a restaurant reservation for two", api_name="/predict")
        assert "restaurant_reservation" in result
        bad = c.predict("", api_name="/predict")
        assert "1–500" in bad
        return f"Start: GRADIO_SERVER_PORT={port} python app.py\nHTTP 200: {url}\nInput: Please make me a restaurant reservation for two\nPrediction: {result}\nInvalid input (empty): {bad}"
    finally:
        process.terminate()
        try:
            process.communicate(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.communicate()


if __name__ == "__main__":
    report = (
        check(7868)
        + "\n"
        + check(7869, "missing-model")
        + "\nGradio API checks PASS. Public Space not created.\n"
    )
    Path("reports/app_check.txt").write_text(report)
    print(report)
