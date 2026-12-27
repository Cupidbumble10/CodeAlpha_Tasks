def get_reply(message):
    if message == "hello":
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that."


def chatbot():
    print("Chatbot: Hello! Type 'bye' to exit.")
    while True:
        user_input = input("You: ").strip().lower()
        reply = get_reply(user_input)
        print("Chatbot:", reply)
        if user_input == "bye":
            break


chatbot()