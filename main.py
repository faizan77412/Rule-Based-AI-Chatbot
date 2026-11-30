#Rule based AI python ChatBot

import datetime
import time

name= input("Swagat h, enter your name : ")
presentHour= datetime.datetime.now().hour

if 5 <= presentHour <= 11:
    print("Good morning, ", name)
elif 11 <= presentHour <= 17:
    print("Good afternoon, ", name)
elif 17 <= presentHour <= 20:
    print("Good evening, ", name)
else:
    print("Good night, ", name)


print("Asalamualikum! Welcome to Your Chatbot")
print("You can ask me basic question, type 'bye' to exit from the bot:")

# Chatbot Memory Creation [ dictionary of responses]

responses = {
    "hello": "Hi, welcome. How can I help you?",
    "how are you": "I am very fine. Thank you",
    "who are you": "I am a smart AI chatbot",
    "motivate me": "keep going. Every bug of your project makes you a better developer",
    "happy": "Great to hear that",
    "what are functions": "Go and study chapter 7",
    "i love you": "i love you to  the moon and back",
}

# Method/Function to get response of ChatBot

def getResponseofBot(userQuestion):
    userQuestion = userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey]

    return "I am not able to tell that yet. I will learn that soon"

# Take user input
while True:
    userInput = input("Please ask your question:")
    if "bye" in userInput.lower():
        break
    reply = getResponseofBot(userInput)
    print("Bot Response :", reply)