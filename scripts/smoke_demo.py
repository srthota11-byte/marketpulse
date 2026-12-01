"""Run the built MarketPulse demonstration against a fresh temporary database."""

import json
import os
import signal
import socket
import sqlite3
import subprocess
import sys
import tempfile
import time
from contextlib import closing
from http.client import HTTPConnection
from pathlib import Path


def request(port, path):
    with closing(HTTPConnection("127.0.0.1", port, timeout=3)) as connection:
        connection.request("GET", path)
        response = connection.getresponse()
        if response.status != 200:
            raise RuntimeError(f"GET {path} returned HTTP {response.status}")
        return response.read()


def wait_for_server(process, port):
    deadline = time.monotonic() + 90
    while time.monotonic() < deadline and process.poll() is None:
        try:
            return json.loads(request(port, "/api/system"))
        except OSError:
            time.sleep(0.2)
    raise RuntimeError("The synthetic terminal did not start")


def verify(port, database, system):
    assert system["mode"] == "simulated" and system["database"] == "available"
    assert system["credentials_present"] is False
    assert b'id="root"' in request(port, "/")
    assert b"TradingView Lightweight Charts" in request(port, "/THIRD_PARTY_NOTICES.txt")
    sources = json.loads(request(port, "/api/sources"))
    assert sources and all(source["kind"] == "synthetic" for source in sources)
    for path in ("/api/anomalies", "/api/events", "/api/context"):
        items = json.loads(request(port, path))["items"]
        assert items, f"Expected seeded records from {path}"
        if path == "/api/context":
            assert all(item["synthetic"] for item in items)
    research = json.loads(request(port, "/api/research"))
    assert any(item["kind"] == "synthetic demo" for item in research["evaluations"])
    with closing(sqlite3.connect(f"{database.as_uri()}?mode=ro", uri=True)) as connection:
        assert connection.execute("PRAGMA integrity_check").fetchall() == [("ok",)]
        assert not connection.execute("PRAGMA foreign_key_check").fetchall()


def main():
    root = Path(__file__).resolve().parents[1]
    environment = {
        key: value
        for key, value in os.environ.items()
        if not key.startswith(("APCA_", "MASSIVE_", "MARKETPULSE_SEC_"))
        and not key.lower().endswith("_proxy")
    }
    # The smoke request uses a direct loopback connection. Deny normal provider HTTP traffic.
    environment.update(HTTP_PROXY="http://127.0.0.1:1", HTTPS_PROXY="http://127.0.0.1:1")
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        port = listener.getsockname()[1]
    with tempfile.TemporaryDirectory(prefix="marketpulse-smoke-") as temp:
        database = Path(temp) / "synthetic.sqlite3"
        command = [
            sys.executable,
            "-m",
            "market_anomaly.terminal",
            "demo",
            "--db",
            str(database),
            "--settings",
            str(Path(temp) / "no-local-settings.toml"),
            "--port",
            str(port),
        ]
        with subprocess.Popen(command, cwd=root, env=environment) as process:
            try:
                verify(port, database, wait_for_server(process, port))
            finally:
                if process.poll() is None:
                    process.send_signal(signal.SIGINT)
                    try:
                        process.wait(timeout=15)
                    except subprocess.TimeoutExpired:
                        process.kill()
                        raise
        if process.returncode not in (0, 128 + signal.SIGINT):
            raise RuntimeError(f"Terminal exited with status {process.returncode}")
    print("Synthetic terminal, HTTP responses, database integrity, and shutdown verified.")


if __name__ == "__main__":
    main()
