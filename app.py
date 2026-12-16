
from flask import Flask, render_template, jsonify

app = Flask(__name__)

VERSION = "0.1.0"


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


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=3003)
