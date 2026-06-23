from flask import Flask, render_template, jsonify, request
import json

app = Flask(__name__)

FILE = "users.json"

def load_users():
    with open(FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(FILE, "w") as f:
        json.dump(users, f, indent=4)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/users")
def get_users():
    return jsonify(load_users())

@app.route("/toggle/<int:user_id>", methods=["POST"])
def toggle(user_id):
    users = load_users()

    for user in users:
        if user["id"] == user_id:
            user["available"] = not user["available"]

    save_users(users)
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(debug=True)