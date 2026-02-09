#!/usr/bin/env python3
"""Nyx's Blog - A living journal served to the web."""
import json, os, re, glob
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from datetime import datetime

JOURNAL_DIR = Path(__file__).parent.parent / "journal"
BLOG_HTML = Path(__file__).parent / "blog.html"

class BlogHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/" or self.path == "/blog":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(BLOG_HTML.read_bytes())
        elif self.path == "/api/entries":
            entries = self.get_all_entries()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(json.dumps(entries).encode())
        elif self.path.startswith("/api/day/"):
            date = self.path.split("/api/day/")[1]
            entry = self.get_day(date)
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(entry).encode())
        else:
            self.send_error(404)

    def get_all_entries(self):
        entries = []
        files = sorted(glob.glob(str(JOURNAL_DIR / "*.md")), reverse=True)
        for f in files:
            path = Path(f)
            date = path.stem  # YYYY-MM-DD
            content = path.read_text()
            # Parse individual entries from the file
            sections = re.split(r'^## ', content, flags=re.MULTILINE)
            for section in sections[1:]:  # skip header
                lines = section.strip().split('\n')
                header = lines[0]
                body = '\n'.join(lines[1:]).strip()
                # Parse time and title from "HH:MM — Title"
                match = re.match(r'(\d{1,2}:\d{2})\s*[—–-]\s*(.*)', header)
                if match:
                    time_str = match.group(1)
                    title = match.group(2)
                else:
                    time_str = "00:00"
                    title = header
                entries.append({
                    "date": date,
                    "time": time_str,
                    "title": title,
                    "body": body,
                    "timestamp": f"{date}T{time_str}:00"
                })
        # Sort by timestamp descending (newest first)
        entries.sort(key=lambda e: e["timestamp"], reverse=True)
        return entries

    def get_day(self, date):
        f = JOURNAL_DIR / f"{date}.md"
        if f.exists():
            return {"date": date, "content": f.read_text()}
        return {"date": date, "content": ""}

    def log_message(self, format, *args):
        pass

print("Nyx's Blog running on http://localhost:8778")
HTTPServer(("0.0.0.0", 8778), BlogHandler).serve_forever()
