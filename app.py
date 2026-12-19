from flask import Flask, jsonify

app = Flask(__name__)

notes = [
    {"id": 1, "content": "Learn Flask"},
    {"id": 2, "content": "Learn Docker"},
    {"id": 3, "content": "Build DevOps project"}
]

@app.route("/")
def home():
    return jsonify({"message": "Welcome to DevDeploy Notes App!"})

@app.route("/notes")
def get_notes():
    return jsonify({"notes": notes})

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
