"""
keep_alive.py — lightweight Flask server that keeps the Replit container awake.

Start it once at bot startup; an external uptime monitor (UptimeRobot, cron-job.org,
Freshping, etc.) should ping the root URL every 5 minutes.
"""

import logging
import threading

from flask import Flask

logger = logging.getLogger(__name__)

app = Flask(__name__)


@app.route("/")
def index():
    return "OK", 200


@app.route("/health")
def health():
    return {"status": "alive"}, 200


def keep_alive(port: int = 5000) -> None:
    """Run Flask in a daemon thread so it doesn't block the bot's event loop."""

    def _run() -> None:
        # use_reloader=False is critical — reloader forks, which breaks the bot
        app.run(host="0.0.0.0", port=port, use_reloader=False)

    t = threading.Thread(target=_run, daemon=True, name="keep-alive")
    t.start()
    logger.info("Keep-alive server started on port %d", port)
