print("Welcome...!!!\nHow can I help you?")

while True:
    user_input = input("You: ").lower()

    if user_input == "hello":
        print("Bot: Hi!")
    elif user_input == "how are you?":
        print("Bot: I'm fine, thanks!")
    elif user_input == "bye":
        print("Thank you..\nGood bye")
        break
    else:
        print("Bot: Sorry, I don't understand that.")