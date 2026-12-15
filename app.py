"""Minimal standard-library HTTP service for the Python Docker demo."""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse


def response_for_path(path):
    """Return an HTTP status and JSON payload for a supported route."""
    if path == "/":
        return 200, {
            "service": "python-docker-demo",
            "message": "Hello from Python in Docker!",
        }
    if path == "/health":
        return 200, {"status": "healthy"}
    return 404, {"error": "not_found", "message": "Endpoint not found"}


class RequestHandler(BaseHTTPRequestHandler):
    """Handle GET requests and return JSON responses."""

    def do_GET(self):
        path = urlparse(self.path).path
        status, payload = response_for_path(path)
        body = json.dumps(payload).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format_string, *args):
        """Keep the standard request log format."""  # noqa: A002
        super().log_message(format_string, *args)


def main():
    port = int(os.environ.get("PORT", "8000"))
    server = ThreadingHTTPServer(("0.0.0.0", port), RequestHandler)
    print(f"Python Docker Demo listening on port {port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server", flush=True)
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
