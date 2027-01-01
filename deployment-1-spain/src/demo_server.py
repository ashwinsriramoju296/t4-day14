"""Tiny demo HTTP endpoint for the Spain deployment (stdlib only)."""
import json, os, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
sys.path.insert(0, os.path.dirname(__file__))
from score import load_rows, summarize

def build_summary(path=None):
    rows = load_rows(path)
    s = summarize(rows)
    s["sample_rows"] = [{"hotel": r["hotel"], "lead_time": r["lead_time"],
        "deposit_type": r["deposit_type"], "is_canceled": r["is_canceled"]} for r in rows[:3]]
    return s

class DemoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            body = {"status": "ok", "deployment": "spain-hospitality-booking"}
        elif self.path == "/summary":
            body = build_summary()
        else:
            self.send_response(404); self.end_headers(); return
        data = json.dumps(body).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def log_message(self, *a): return

def run(port=8041):
    httpd = HTTPServer(("0.0.0.0", port), DemoHandler)
    print("serving on", port)
    httpd.serve_forever()

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--port", type=int, default=8041)
    args = p.parse_args()
    run(args.port)