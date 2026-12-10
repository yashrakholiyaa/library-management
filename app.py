
from flask import Flask, jsonify

app = Flask(__name__)

# Home Route
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Library Management System",
        "status": "Running Successfully"
    }), 200


# Health Check Route
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    }), 200


# Run Flask Application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
