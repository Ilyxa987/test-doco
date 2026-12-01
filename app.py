import http.server
import json
import os
import socketserver
import sys

PORT = int(os.environ.get("PORT", "8090"))
VERSION = os.environ.get("APP_VERSION", "dev")


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(b"OK")
            return

        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            body = json.dumps({
                "app": "qthelper-test",
                "status": "running",
                "version": VERSION,
                "port": PORT,
            }, indent=2).encode()
            self.wfile.write(body)
            return

        self.send_response(404)
        self.end_headers()

    def log_message(self, fmt, *args):
        # Явный вывод в stderr (контейнерный лог)
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))


class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


if __name__ == "__main__":
    with ReusableTCPServer(("", PORT), Handler) as httpd:
        sys.stderr.write(f"Listening on :{PORT}, version={VERSION}\n")
        httpd.serve_forever()