
from flask import Flask, render_template, jsonify
import psutil
import platform
import os

app = Flask(__name__)

VERSION = "1.0.0"


@app.route("/")
def home():
    return render_template("index.html", version=VERSION)


@app.route("/health")
def health():
    return jsonify({
        "application": "ServerWatch",
        "status": "healthy",
        "version": VERSION
    })


@app.route("/api/metrics")
def metrics():
    return jsonify({
        "cpu": psutil.cpu_percent(interval=0.5),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage(os.path.abspath(os.sep)).percent,
        "processes": len(psutil.pids()),
        "os": platform.system(),
        "cores": psutil.cpu_count()
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=3003)
