from datetime import datetime
from zoneinfo import ZoneInfo

print("=" * 50)
print("🤖 Welcome to CodSoft Rule-Based ChatBot")
print("=" * 50)
print("Type 'help' to see all commands.")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower().strip()

    if user in ["hi", "hello", "hey"]:
        print("🤖 ChatBot: Hello! Nice to meet you.")

    elif "how are you" in user:
        print("🤖 ChatBot: I am fine. Thank you! 😊")

    elif "your name" in user or user == "name":
        print("🤖 ChatBot: My name is CodSoft ChatBot.")

    elif "who created you" in user or "creator" in user:
        print("🤖 ChatBot: I was created using Python for the CodSoft Internship Project.")

    elif "about" in user:
        print("🤖 ChatBot: I am a Rule-Based ChatBot developed using Python.")

    elif "time" in user:
        ist_time = datetime.now(ZoneInfo("Asia/Kolkata"))
        print("🤖 ChatBot: Current Indian Time:",
              ist_time.strftime("%I:%M:%S %p"))

    elif "date" in user:
        ist_date = datetime.now(ZoneInfo("Asia/Kolkata"))
        print("🤖 ChatBot: Today's Date:",
              ist_date.strftime("%d-%m-%Y"))

    elif "good morning" in user:
        print("🤖 ChatBot: Good Morning! Have a wonderful day! ☀️")

    elif "good night" in user:
        print("🤖 ChatBot: Good Night! Sweet Dreams! 🌙")

    elif "joke" in user:
        print("🤖 ChatBot: Why do programmers prefer Python? Because it's easy to understand! 😄")

    elif user.startswith("calculate"):
        try:
            expression = user.replace("calculate", "").strip()
            result = eval(expression)
            print("🤖 ChatBot: Answer =", result)
        except:
            print("🤖 ChatBot: Invalid expression.")

    elif "help" in user:
        print("""
=========== AVAILABLE COMMANDS ===========
* hi / hello / hey
* how are you
* your name
* who created you
* about
* time
* date
* good morning
* good night
* tell me a joke
* calculate 10+20
* thanks
* bye
==========================================
""")

    elif "thanks" in user or "thank you" in user:
        print("🤖 ChatBot: You're Welcome! 😊")

    elif user in ["bye", "exit", "quit"]:
        print("🤖 ChatBot: Goodbye! Have a Nice Day! 👋")
        break

    else:
        print("🤖 ChatBot: Sorry! I don't understand that. Type 'help' to see available commands.")