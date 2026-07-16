import json
import random
import nltk
from nltk.tokenize import word_tokenize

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

# Test chatbot
print("AI Chatbot is running...")
print("Type 'quit' to exit.\n")

while True:
    message = input("You: ")

    if message.lower() == "quit":
        print("Bot: Goodbye!")
        break

    reply = chatbot_response(message)
    print("Bot:", reply)