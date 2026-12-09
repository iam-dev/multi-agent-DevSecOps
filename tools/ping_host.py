"""Pilot fixture for pr-security-review. DO NOT MERGE.

Contains one deliberate flaw: an HTTP query parameter reaches a shell command.
"""
import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse


def ping(host: str) -> str:
    # Deliberate flaw: host is interpolated into a shell command.
    result = subprocess.run(f"ping -c 1 {host}", shell=True,
                            capture_output=True, text=True)
    return result.stdout


class PingHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        host = parse_qs(urlparse(self.path).query).get("host", [""])[0]
        body = ping(host).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8080), PingHandler).serve_forever()
