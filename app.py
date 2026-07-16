from flask import Flask, render_template, request
import json
import random
from nltk.tokenize import word_tokenize

app = Flask(__name__)

# Load intents
with open("dataset/intents.json", "r") as file:
    data = json.load(file)

def chatbot_response(user_input):
    user_words = word_tokenize(user_input.lower())

    for intent in data["intents"]:
        for pattern in intent["patterns"]:
            pattern_words = word_tokenize(pattern.lower())

            if any(word in user_words for word in pattern_words):
                return random.choice(intent["responses"])

    return "Sorry, I didn't understand that."

@app.route("/", methods=["GET", "POST"])
def home():
    response = ""

    if request.method == "POST":
        user_message = request.form["message"]
        response = chatbot_response(user_message)

    return render_template("index.html", response=response)

if __name__ == "__main__":
    app.run(debug=True)