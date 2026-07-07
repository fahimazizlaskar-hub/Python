# ============================
# BASIC PYTHON CHATBOT
# Made for Beginners
# ============================

print("=" * 50)
print("🤖 Welcome to Fahim's ChatBot")
print("Type 'bye' anytime to exit.")
print("=" * 50)

while True:

    user = input("\nYou: ").lower()

    if user == "bye":
        print("Bot: Goodbye! Have a great day.")
        break

    elif user == "hello" or user == "hi":
        print("Bot: Hello! Nice to meet you.")

    elif "how are you" in user:
        print("Bot: I'm doing great! Thanks for asking.")

    elif "your name" in user:
        print("Bot: My name is black.")

    elif "my name is" in user:
        name = user.replace("my name is", "").strip()
        print("Bot: Nice to meet you,", name + "!")

    elif "age" in user:
        print("Bot: I don't have an age. I'm a computer program!")

    elif "time" in user:
        from datetime import datetime
        now = datetime.now()
        print("Bot: Current time is", now.strftime("%I:%M %p"))

    elif "date" in user:
        from datetime import datetime
        today = datetime.now()
        print("Bot: Today's date is", today.strftime("%d-%m-%Y"))

    elif "python" in user:
        print("Bot: Python is one of the easiest programming languages to learn.")

    elif "who made you" in user:
        print("Bot: I was created by Fahim using Python.")

    elif "joke" in user:
        print("Bot: Why do programmers prefer dark mode?")
        print("Bot: Because light attracts bugs! 😂")

    elif "thank you" in user or "thanks" in user:
        print("Bot: You're welcome!")

    elif "wake up" in user:
        print("Bot: Yes boss, I am awake and ready to assist you.")

    elif "color" in user:
        print("Bot: My favorite color is black.")

    else:
        print("Bot: Sorry, I don't understand that yet.")
    



