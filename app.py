from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "API Cloud OK",
        "status": "running"
    })

@app.route("/info")
def info():
    return jsonify({
        "project": "cloud-api",
        "level": "beginner"
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)