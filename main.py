import datetime

# Chatbot Memory Creation [ dictionary of responses ]
responses = {
    "hello": "Hi, welcome. How can I help you?",
    "how are you": "I am very fine. Thank you",
    "who are you": "I am a smart AI chatbot created to assist you",
    "motivate me": "Keep going. Every bug in your project makes you a better programmer!",
    "happy": "Great to hear that! Stay positive.",
    "functions kya hote hai": "Jakar chapter 7 padho, wahan sab kuch detail mein hai.",
    "python": "Python is a versatile programming language used for web development, data science, AI, and more.",
    "name": "I don't have a personal name, but you can call me Chatty!",
    "weather": "I can't check the live weather yet, but it's always a good day to code!",
    "help": "You can ask me about Python, functions, or just say hello!",
    "time": f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}.",
    "joke": "Why do programmers prefer dark mode? Because light attracts bugs!",
    "sad": "I'm sorry to hear that. Coding a small project might cheer you up!"
}

# Method/Function to get response of ChatBot
def getResponseBot(userQuestion):
    userQuestion = userQuestion.lower()
    
    # Check for keywords in the user's question
    for key in responses:
        if key in userQuestion:
            return responses[key]
    
    # If key not found
    return "I am not able to tell that. I am still in the process of learning. I will learn that soon."

def get_greeting():
    current_hour = datetime.datetime.now().hour
    if 5 <= current_hour < 12:
        return "Good morning"
    elif 12 <= current_hour < 17:
        return "Good afternoon"
    else:
        return "Good evening"

# Main program
if __name__ == "__main__":
    greeting = get_greeting()
    print(f"Chatbot: Namaste! {greeting}.")
    
    # Optional: Get user name
    name = input("Before we begin, may I know your name? ")
    print(f"Chatbot: Namaste! {name}, how can I help you today? Type 'bye' to exit.")

    while True:
        userInput = input(f"{name}: ")
        
        # Exit condition
        if userInput.lower() == "bye":
            print(f"Bot: Namaste {name}! Have a great day!")
            break
            
        # Get response
        reply = getResponseBot(userInput)
        # Prepending 'Namaste' to the response as requested
        print(f"Bot: Namaste! {reply}")