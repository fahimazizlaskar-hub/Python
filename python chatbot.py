# ==========================================
# Python Rule-Based Chatbot
# Beginner Friendly
# ==========================================

from datetime import datetime
import random

print("=" * 55)
print("🤖 Welcome to FahimBot")
print("I am a simple rule-based chatbot.")
print("Type 'help' to see available commands.")
print("Type 'bye' to exit.")
print("=" * 55)

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the Python programmer wear glasses? Because they couldn't C.",
    "Why do Java developers wear glasses? Because they don't C#."
]

quotes = [
    "Success comes from consistent effort.",
    "Learning never stops.",
    "Every expert was once a beginner."
]

while True:

    user = input("\nYou: ").strip().lower()

    # Exit
    if user == "bye":
        print("Bot: Goodbye! Have a wonderful day.")
        break

    # Greetings
    elif user in ["hi", "hello", "hey"]:
        print("Bot: Hello! How can I help you today?")

    # How are you
    elif "how are you" in user:
        print("Bot: I'm doing great! Thanks for asking.")

    # Name
    elif "your name" in user:
        print("Bot: My name is FahimBot.")

    # Creator
    elif "who made you" in user:
        print("Bot: I was created using Python.")

    # Time
    elif "time" in user:
        current_time = datetime.now().strftime("%I:%M %p")
        print("Bot: Current time is", current_time)

    # Date
    elif "date" in user:
        today = datetime.now().strftime("%d-%m-%Y")
        print("Bot: Today's date is", today)

    # Python
    elif "python" in user:
        print("Bot: Python is an easy and powerful programming language.")

    # AI
    elif "ai" in user:
        print("Bot: AI stands for Artificial Intelligence.")

    # Joke
    elif "joke" in user:
        print("Bot:", random.choice(jokes))

    # Quote
    elif "quote" in user:
        print("Bot:", random.choice(quotes))

    # Calculator
    elif user.startswith("add"):
        try:
            numbers = user.replace("add", "").split()
            total = sum(map(float, numbers))
            print("Bot: Answer =", total)
        except:
            print("Bot: Example: add 5 10 15")

    elif user.startswith("multiply"):
        try:
            numbers = user.replace("multiply", "").split()
            result = 1
            for n in numbers:
                result *= float(n)
            print("Bot: Answer =", result)
        except:
            print("Bot: Example: multiply 2 3 4")

    # Weather
    elif "weather" in user:
        print("Bot: I can't check live weather yet.")
        print("Bot: You can upgrade me using a Weather API.")

    # Favorite color
    elif "favorite color" in user:
        print("Bot: I like blue.")

    # Favorite food
    elif "favorite food" in user:
        print("Bot: I don't eat food, but pizza looks delicious!")

    # Help
    elif user == "help":
        print("\n========= AVAILABLE COMMANDS =========")
        print("hello")
        print("how are you")
        print("your name")
        print("who made you")
        print("date")
        print("time")
        print("python")
        print("ai")
        print("joke")
        print("quote")
        print("favorite color")
        print("favorite food")
        print("add 5 10 15")
        print("multiply 2 3 4")
        print("weather")
        print("bye")
        print("======================================")

    # My name is...
    elif user.startswith("my name is"):
        name = user.replace("my name is", "").strip().title()
        print(f"Bot: Nice to meet you, {name}!")

    # Thank you
    elif "thank" in user:
        print("Bot: You're welcome!")

    # Default reply
    else:
        print("Bot: Sorry, I don't understand that.")
        print("Bot: Type 'help' to see what I can do.")
        