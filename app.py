from flask import Flask, render_template, jsonify, request, redirect, url_for, session
from authlib.integrations.flask_client import OAuth
import os, random

app = Flask(__name__, static_folder='static', template_folder='templates')
app.secret_key = "HamzaAISecretKey"

# ---------------- GOOGLE LOGIN SETUP ----------------
oauth = OAuth(app)
google = oauth.register(
    name='google',
client_id = os.getenv("GOOGLE_CLIENT_ID")
client_secret = os.getenv("GOOGLE_CLIENT_SECRET")
    access_token_url='https://accounts.google.com/o/oauth2/token',
    access_token_params=None,
    authorize_url='https://accounts.google.com/o/oauth2/auth',
    authorize_params={'access_type': 'offline', 'prompt': 'consent'},
    api_base_url='https://www.googleapis.com/oauth2/v1/',
    client_kwargs={'scope': 'openid email profile'},
)

@app.route("/login")
def login():
    redirect_uri = url_for('authorize', _external=True)
    return google.authorize_redirect(redirect_uri)

@app.route("/authorize")
def authorize():
    token = google.authorize_access_token()
    user_info = google.get('userinfo').json()
    session['user'] = user_info
    return redirect(url_for("home"))

@app.route("/logout")
def logout():
    session.pop('user', None)
    return redirect(url_for("home"))

# ---------------- MAIN ROUTES ----------------
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "").strip().lower()

    greetings = ["hello", "hi", "salam", "hey", "hy"]
    bye_words = ["bye", "goodbye", "see you", "khuda hafiz"]
    plans = ["basic", "pro", "ultra", "free"]

    if not message:
        reply = "Kuch likho na 😊"
    elif any(word in message for word in greetings):
        reply = random.choice([
            "Hey! Kaise ho? 😊",
            "Hello! Main HaMzA AI hoon, aapka smart assistant 🤖",
            "Hi there! Aapka din kaisa ja raha hai?"
        ])
    elif any(word in message for word in bye_words):
        reply = random.choice([
            "Khuda Hafiz 👋, milte hain phir!",
            "Bye! Take care 😊",
            "Phir milte hain!"
        ])
    elif "plan" in message:
        reply = "Aap kaunsa plan lena chahte hain? Free, Basic, Pro, ya Ultra?"
    elif any(p in message for p in plans):
        if "free" in message:
            reply = "Free Plan: Pakistan ke users ke liye limited time access 🎁"
        elif "basic" in message:
            reply = "Basic Plan: Start your AI journey with limited features 💡"
        elif "pro" in message:
            reply = "Pro Plan: More smart tools & power for professionals ⚙️"
        elif "ultra" in message:
            reply = "Ultra Plan: Full access to HaMzA AI 🔥"
    else:
        reply = random.choice([
            "Hmm... interesting point 🤔",
            "Acha! Thoda aur batao?",
            "Nice baat kahi tumne 😄",
            "Main samajh gaya, aur detail chahiye kya?",
            "Okay, main process kar raha hoon 🧠"
        ])

    return jsonify({"reply": reply})

if __name__ == "__main__":
    print("🚀 HaMzA AI Server running at: http://127.0.0.1:5000/")
    app.run(host="0.0.0.0", port=5000, debug=True)
