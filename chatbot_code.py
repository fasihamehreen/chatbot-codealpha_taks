def chatbot():
    print("Chatbot: Hello! I'm your Python chatbot.You can ask me some basic Questions!")
    print("Like a joke,my name or who made me etc")
    print("Type 'Hello' to start.")
    print("Type 'bye' to exit.")
    while True:
        user_input = input("You: ").lower()
        
        if user_input == "hello":
            print("Chatbot: Hi! How may i assist you?")
        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks!")
        elif user_input == "What's your name?":
            print("Chatbot: I'm Python chatbot. How can i help you?")
        elif user_input == "What can you do?":
            print("Chatbot: I can answer basic questions. Try me!")
        elif user_input == "Ok, Tell me a joke?":
            print("Why do programmers hate nature? It has bugs!")
        elif user_input == "Hahaha It's Interesting!!":
            print("Thank You! How can i assist you?")
        elif user_input == "What is Python?":
            print("Chatbot:Python is a popular programming language")
        elif user_input == "Who made you?":
            print("Chatbot:I was made using Python code")
        elif user_input == "Ok bye":
            print("Good Bye! Have a Nice Day!")
            break
        else:
            print("Chatbot: I don't understand that.")
chatbot()