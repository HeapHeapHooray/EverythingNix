#!/usr/bin/env python3
"""Nyx Hub - Landing page for all Nyx services."""
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os

class HubHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/" or self.path == "/index.html":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write((Path(__file__).parent / "hub.html").read_bytes())
        else:
            super().do_GET()
    def log_message(self, format, *args):
        pass

os.chdir(Path(__file__).parent)
print("Nyx Hub running on http://localhost:8800")
HTTPServer(("0.0.0.0", 8800), HubHandler).serve_forever()
