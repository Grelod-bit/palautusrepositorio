import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

PROJECT_ROOT = Path(__file__).resolve().parents[2]
_process = None


def start_web_app():
    global _process

    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]

    url = f"http://127.0.0.1:{port}"
    env = os.environ.copy()
    env["KPS_HOST"] = "127.0.0.1"
    env["KPS_PORT"] = str(port)
    _process = subprocess.Popen(
        [sys.executable, str(PROJECT_ROOT / "src" / "web_app.py")],
        cwd=PROJECT_ROOT,
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
        text=True,
    )

    deadline = time.monotonic() + 10
    while time.monotonic() < deadline:
        if _process.poll() is not None:
            stderr = _process.stderr.read() if _process.stderr else ""
            stop_web_app()
            raise RuntimeError(f"Web app exited before startup:\n{stderr}")

        try:
            with urlopen(url, timeout=0.25) as response:
                if response.status == 200:
                    return url
        except URLError, TimeoutError:
            time.sleep(0.1)

    stop_web_app()
    raise RuntimeError(f"Web app did not become ready at {url}")


def api_request(url, method, payload=None):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    request = Request(
        url,
        data=data,
        method=method,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urlopen(request, timeout=2) as response:
            body = response.read()
            return response.status, json.loads(body) if body else {}
    except HTTPError as error:
        body = error.read()
        return error.code, json.loads(body) if body else {}


def stop_web_app():
    global _process

    if _process is None:
        return

    if _process.poll() is None:
        _process.terminate()
        try:
            _process.wait(timeout=3)
        except subprocess.TimeoutExpired:
            _process.kill()
            _process.wait()

    if _process.stderr:
        _process.stderr.close()
    _process = None
