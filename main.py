#project config

import google.generativeai as genai

genai.configure(api_key = "AIzaSyAEjppFinFtVl7N_pqIWJfxzP1HyoX9SFU")

apple = genai.GenerativeModel("gemini-2.5-flash")

chat = apple.start_chat(history = [])

print("Hi, how can I help you")

while True:
    user_input = input("User: ")

    if user_input.lower() == "kill":
        print("I'm Quitting Bro,Bye")
        break

    response = chat.send_message(user_input)
    print("GEMAI :", response.text)
 
