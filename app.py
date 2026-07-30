from flask import Flask, render_template, request, jsonify
from core.brain import ZeroTwoBrain

app = Flask(__name__)

brain = ZeroTwoBrain()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.json
    user = data["message"]

    reply = brain.think(user)

    return jsonify({
        "reply": reply
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)