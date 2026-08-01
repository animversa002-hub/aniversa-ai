from flask import Flask, render_template, request, jsonify, redirect, url_for, session
from core.brain import ZeroTwoBrain

app = Flask(__name__)

# Session ke liye secret key
app.secret_key = "zerotwo_secret_key"

brain = ZeroTwoBrain()


# Home page
@app.route("/")
def home():

    if "user" in session:
        return render_template("index.html", user=session["user"])

    return redirect(url_for("login"))



# Mobile Login
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        mobile = request.form["mobile"]

        if mobile:
            session["user"] = mobile
            return redirect(url_for("home"))

        return "Mobile number required"

    return render_template("login.html")



# Logout
@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect(url_for("login"))



# Chat system
@app.route("/chat", methods=["POST"])
def chat():

    data = request.json

    user = data["message"]

    reply = brain.think(user)

    return jsonify({
        "reply": reply
    })



if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )