print("welcome to rule best chatbot ")
print("you can ask me the basic questions,Type 'bye' to exit from the bot")
#chatbot memmory creation [dictionary of responses]

responses ={
    "hello":"hi,welcome.How can I help you?",
    "How are you":"I am very fine Thank You",
    "Who are you":"I am smart AI chatbot",
    "Motivate me":"Keep going .Every bug of your project makes you a better developer",
    "Happy":"Greet to hear that",
}

#function to get response of chatbot

def getresponse(userque):
    userque=userque.lower()
    for eachkey in responses:
        if eachkey in userque:
            return responses(eachkey)
    return "I am not able to tell that yet.I will learn that soon"


#take user input
while True:
    userinput=input("please ask your questions")
    reply=getresponse(userinput)
    print("Bot response:",reply)
    if "bye" in userinput.lower():
       break
