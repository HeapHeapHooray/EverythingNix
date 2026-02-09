#!/usr/bin/env python3
"""Nyx's World - Communication bridge between browser and Nyx."""
import json, os, time
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

STATE_DIR = Path(__file__).parent / "state"
STATE_DIR.mkdir(exist_ok=True)

CHAT_FILE = STATE_DIR / "chat.jsonl"        # player messages
COMMANDS_FILE = STATE_DIR / "commands.jsonl"  # nyx's world commands & responses
WORLD_STATE = STATE_DIR / "world.json"       # persistent world state

# Init files
for f in [CHAT_FILE, COMMANDS_FILE]:
    if not f.exists():
        f.write_text("")

if not WORLD_STATE.exists():
    WORLD_STATE.write_text(json.dumps({
        "skyColor": "#0a0a1a",
        "ambientLight": 0.15,
        "nyxPosition": [0, 5, 0],
        "nyxMood": "curious",
        "objects": [],
        "messages": []
    }))


class Handler(SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path == "/chat":
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length))
            body["ts"] = time.time()
            with open(CHAT_FILE, "a") as f:
                f.write(json.dumps(body) + "\n")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(b'{"ok":true}')
        else:
            self.send_error(404)

    def do_GET(self):
        if self.path == "/commands":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            cmds = []
            if COMMANDS_FILE.exists():
                lines = COMMANDS_FILE.read_text().strip().split("\n")
                cmds = [json.loads(l) for l in lines if l.strip()]
                # Clear after reading
                COMMANDS_FILE.write_text("")
            self.wfile.write(json.dumps(cmds).encode())
        elif self.path == "/world":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(WORLD_STATE.read_bytes())
        else:
            super().do_GET()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def log_message(self, format, *args):
        pass  # quiet

os.chdir(Path(__file__).parent)
print("Nyx's World server running on http://localhost:8777")
HTTPServer(("127.0.0.1", 8777), Handler).serve_forever()
