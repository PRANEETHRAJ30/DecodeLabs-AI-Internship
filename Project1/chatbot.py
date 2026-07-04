import random

print("=" * 55)
print("🤖 Welcome to DecodeLabs Rule-Based AI Chatbot")
print("=" * 55)
print("Type 'help' to see available commands.")
print("Type 'bye' or 'exit' to quit.\n")


responses = {

    "hello": [
        "Hello! 👋",
        "Hi there!",
        "Hey! Nice to meet you."
    ],

    "hi": [
        "Hi!",
        "Hello!",
        "Hey!"
    ],

    "good morning": [
        "Good Morning! ☀️ Hope you have a wonderful day."
    ],

    "good afternoon": [
        "Good Afternoon!"
    ],

    "good evening": [
        "Good Evening!"
    ],

    "how are you": [
        "I'm doing great!",
        "I'm fine. Thanks for asking!"
    ],

    "who are you": [
        "I am a Rule-Based AI Chatbot created using Python."
    ],

    "your name": [
        "My name is DecodeBot."
    ],

    "what is ai": [
        "AI stands for Artificial Intelligence."
    ],

    "python": [
        "Python is a popular programming language used for AI and Data Science."
    ],

    "machine learning": [
        "Machine Learning enables computers to learn from data."
    ],

    "data science": [
        "Data Science extracts insights from data."
    ],

    "what can you do": [
        "I can answer predefined questions and demonstrate rule-based AI."
    ],

    "decode labs": [
        "DecodeLabs provides industrial training and internship programs."
    ],

    "thanks": [
        "You're welcome!",
        "Happy to help!"
    ],

    "thank you": [
        "You're welcome!"
    ],

    "joke": [
        "Why do programmers prefer Python? Because it doesn't bite! 😄"
    ],

    "help": [
        """
Available Commands

hello
hi
good morning
good afternoon
good evening
how are you
who are you
your name
what is ai
python
machine learning
data science
what can you do
decode labs
thanks
thank you
joke
bye
exit
quit
"""
    ]
}


exit_commands = ["bye", "exit", "quit"]


while True:

    user = input("\nYou : ").lower().strip()

    if user in exit_commands:
        print("\nBot : Goodbye! 👋 Have a great day.")
        break

    response = responses.get(user)

    if response:
        print("Bot :", random.choice(response))
    else:
        print("Bot : Sorry, I don't understand that. Type 'help' to see available commands.")