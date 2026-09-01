"""A tiny dependency-free health-check API."""

import json
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/health":
            self.send_error(404, "Not Found")
            return

        body = json.dumps(
            {"timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")}
        ).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    print("Health API listening at http://localhost:8000/health")
    HTTPServer(("", 8000), HealthHandler).serve_forever()
