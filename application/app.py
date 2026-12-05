
import os
import socket
from flask import Flask, render_template, jsonify

app = Flask(__name__)

def get_backend_info():
    return {
        "hostname": socket.gethostname(),
        "private_ip": socket.gethostbyname(socket.gethostname()),
        "environment": os.getenv("APP_ENV", "LOCAL"),
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "build": os.getenv("BUILD_ID", "local-build")
    }


@app.route("/")
def home():
    return render_template("index.html", backend=get_backend_info())


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200


@app.route("/version")
def version():
    return jsonify(get_backend_info())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
