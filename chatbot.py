def chatbot_reply(user):
    user = user.lower().strip()

    if user in ["hi", "hello", "hey"]:
        return "Hello! Welcome to Shalu's AI Chatbot!"

    elif "course" in user:
        return "We offer Artificial Intelligence, Python and Machine Learning courses."

    elif "fee" in user or "fees" in user or "price" in user:
        return "Please contact the course team for the latest fee details."

    elif "timing" in user or "time" in user or "schedule" in user:
        return "Please check the course schedule for class timings."

    elif "certificate" in user:
        return "Please contact the course team for certificate details."

    elif "thank" in user:
        return "You're welcome! Happy learning!"

    elif "help" in user:
        return "You can ask me about courses, fees, timings or certificates."

    elif user in ["bye", "exit", "quit"]:
        return "Thank you! Bye!"

    else:
        return "Sorry, I don't know that yet. Please ask about courses, fees or timings."


print("Welcome to Shalu's AI Chatbot!")
print("Type 'exit' to stop.")

while True:
    user_input = input("You: ")
    reply = chatbot_reply(user_input)
    print("Bot:", reply)

    if user_input.lower().strip() in ["exit", "bye", "quit"]:
        break

