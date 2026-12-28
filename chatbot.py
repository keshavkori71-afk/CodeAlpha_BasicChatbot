
def chatbot_response(message):
    message = message.lower().strip().rstrip("!?.")

    if message in ["hello", "hi", "hey"]:
        return "Hi! Welcome. How can I help you?"

    elif message in ["how are you", "how are you?"]:
        return "I'm fine, thanks! How about you?"

    elif message == "what is your name":
        return "I'm CodeAlpha Chatbot, your virtual assistant!"

    elif message == "what can you do":
        return "I can answer basic predefined questions."

    elif message in ["bye", "goodbye", "exit"]:
        return "Goodbye! Have a great day!"

    else:
        return "Sorry, I don't understand that. Try another message."


def main():
    print("================================")
    print("   Welcome to CodeAlpha Chatbot")
    print("================================")
    print("Type 'bye' to exit the chatbot.")

    while True:
        try:
            user_message = input("\nYou: ")
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye! Have a great day!")
            break
        response = chatbot_response(user_message)
        print("Bot:", response)
        if user_message.lower().strip().rstrip("!?.") in ["bye", "goodbye", "exit"]:
            break


if __name__ == "__main__":
    main()
