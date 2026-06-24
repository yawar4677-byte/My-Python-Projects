# Rule Based AI Pyhton ChatBot

import datetime
import time

name= input("Swagat hai, enter your name ")
presentHour= datetime.datetime.now().hour

if 5 <= presentHour <= 11:
    print("Good Morning, ", name)
elif 11<= presentHour <= 17:
    print("Good Afternoon, ", name)
elif 17 <= presentHour <= 20:
    print("Good Evening,", name)
else:
    print("Good Night,", name)



print("Welcome to Rule Based ChatBot")
print("You can ask me basic questions, Type 'bye' to exit from the bot")

# ChatBot Memory Creation [dictionary of responses]

responses = {
    "hello": "Hi, welcome. How can I help you?",
    "how are you": "I am very fine. Thank you",
    "who are you": "I am smart AI ChatBot",
    "motivate me": "Keep going. Every bug of your project makes you a better developer",
    "happy": "Great to hear that",
    "thank you": "you are welcome",
    "what is python": "Pyton is a programming language",
    "your name": "My name is Rule Based ChatBot"
}


# Method/Function to get response of ChatBot

def getResponseOfBot(userQuestion):
    userQuestion= userQuestion.lower()

    if "sad" in userQuestion:
        return "Don't worry. Everything will be okay."

    if "happy" in userQuestion:
        return "I am happy to hear that. Keep smiling!"

    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey]

    return "I am still in learning mode"


#  Take user input


while True:
    userInput= input("Please ask your question:")
    reply= getResponseOfBot(userInput)
    time.sleep(5)
    print("Bot Response :", reply)

    if "bye" in userInput.lower():
        break