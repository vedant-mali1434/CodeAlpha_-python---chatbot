
print("Welcome to My Chatbot!")

name = input("What is your name? ")

print("Hello", name)
print("I am your Python Chatbot.")

while True:
    message = input("You: ").lower()

    if message == "hello":
        print("Bot: Hello! How are you?")

    elif message == "how are you":
        print("Bot: I am fine. Thank you!")

    elif message == "your name":
        print("Bot: My name is Python Chatbot.")

    elif message == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand.")
