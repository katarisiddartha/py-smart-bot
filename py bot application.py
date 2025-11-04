# Simple Interactive Chatbot

print("🤖 Hello! I'm PyBot — your friendly chatbot.")
name = input("What's your name? ")

print(f"Nice to meet you, {name}! How are you feeling today?")

user = input("> ")

if "good" in user.lower() or "fine" in user.lower() or "happy" in user.lower():
    print("That's wonderful to hear! 😊")
    print("What made your day so good?")
    reason = input("> ")
    print("Ah, that sounds lovely! I'm glad you shared that with me.")
elif "sad" in user.lower() or "bad" in user.lower() or "tired" in user.lower():
    print("I'm sorry you're feeling that way, friend. 🌧️")
    print("Do you want to talk about what's bothering you?")
    ans = input("(yes/no): ").lower()
    if ans == "yes":
        print("I'm here to listen. Tell me what’s on your mind.")
        problem = input("> ")
        print("That sounds tough. Remember, no storm lasts forever. ☀️")
    else:
        print("That’s okay. Sometimes silence is a form of healing.")
else:
    print("Hmm, that’s an interesting mood. Care to tell me more?")
    more = input("> ")
    print("Thanks for sharing that, truly.")

print("\nWould you like me to tell you a quote before you go? (yes/no)")
quote_choice = input("> ").lower()

if quote_choice == "yes":
    import random
    quotes = [
        "“The best way to predict the future is to invent it.” – Alan Kay",
        "“In the middle of difficulty lies opportunity.” – Albert Einstein",
        "“Do not wait to strike till the iron is hot, but make it hot by striking.” – William Butler Yeats",
        "“Every sunset brings the promise of a new dawn.” – Ralph Waldo Emerson"
    ]
    print(random.choice(quotes))
else:
    print("Alright, maybe next time. 😊")

print(f"\nIt was nice chatting with you, {name}. Have a beautiful day ahead! 🌻")
