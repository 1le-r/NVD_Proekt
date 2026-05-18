from flask import Flask, jsonify, send_from_directory, request, Response
from flask_cors import CORS
import threading
import json
import os
from pathlib import Path
from scraper import scrape

BASE_DIR = Path(__file__).parent
EVENTS_FILE = BASE_DIR / "events.json"
IMAGES_DIR  = BASE_DIR / "images"

app = Flask(__name__)
CORS(app)

# ─── state ────────────────────────────────────────────────────────────────────
state = {
    "scraping": False,
    "events":   [],
    "log":      [],
}

def load_cache():
    if EVENTS_FILE.exists():
        try:
            state["events"] = json.loads(EVENTS_FILE.read_text(encoding="utf-8"))
            print(f"Loaded {len(state['events'])} events from cache")
        except Exception as e:
            print(f"Cache load error: {e}")

def add_log(msg: str):
    from datetime import datetime
    line = f"[{datetime.now().strftime('%H:%M:%S')}] {msg}"
    state["log"].append(line)
    if len(state["log"]) > 400:
        state["log"].pop(0)
    print(line)

def run_scrape():
    state["scraping"] = True
    state["log"] = []
    state["events"] = []

    def _log(msg):
        add_log(msg)

    try:
        events = scrape(log=_log, base_dir=str(BASE_DIR))
        state["events"] = events
        EVENTS_FILE.write_text(
            json.dumps(events, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )
        add_log(f"💾 Saved {len(events)} events to events.json")
    except Exception as e:
        add_log(f"❌ Scrape error: {e}")
    finally:
        state["scraping"] = False

# ─── routes ───────────────────────────────────────────────────────────────────

@app.route("/api/status")
def api_status():
    return jsonify({
        "scraping": state["scraping"],
        "count":    len(state["events"]),
        "events":   state["events"],
    })

@app.route("/api/log")
def api_log():
    return jsonify({"log": state["log"]})

@app.route("/api/scrape", methods=["POST"])
def api_scrape():
    if state["scraping"]:
        return jsonify({"error": "Already scraping"}), 409
    t = threading.Thread(target=run_scrape, daemon=True)
    t.start()
    return jsonify({"ok": True})

@app.route("/images/<path:filename>")
def serve_image(filename):
    return send_from_directory(IMAGES_DIR, filename)

@app.route("/api/events")
def api_events():
    return jsonify(state["events"])

if __name__ == "__main__":
    IMAGES_DIR.mkdir(exist_ok=True)
    load_cache()
    print("\n🚀 MKTickets API running at http://localhost:3000\n")
    app.run(host="0.0.0.0", port=3000, debug=False)
