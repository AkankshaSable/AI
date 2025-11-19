Q.1] )Write a python program to remove punctuations from the given string? 
import string

text = "Hello, World!!"
result = "".join(ch for ch in text if ch not in string.punctuation)
print(result)

Q.2] Write a Python program to implement Simple Chatbot.
def chatbot():
    while True:
        msg = input("You: ").lower()
        if "hi" in msg:
            print("Bot: Hello!")
        elif "name" in msg:
            print("Bot: I'm ChatBot.")
        elif "bye" in msg:
            print("Bot: Bye!")
            break
        else:
            print("Bot: I don't understand.")

chatbot()

