from config import load_google_chat_model

chat_model=load_google_chat_model()
print(f"my chat model is: {chat_model}")


#terminal model
print("PERSONAL TUTOR ASSISTANT")
print("_"*70)

#docstring
"""
    i created the message array, which will help AI to format the chat
    
"""

message=[
    ("system", "you are a helpfull assistant and you play the roll of a personal tutor. be nice and polite"),
]

#chat loop
while True:
    user_input=input("user😊: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting  chat.........")
        break
    message.append(("user", user_input))
    response=chat_model.invoke(message)
    for part in chat_model.stream(user_input):
        print(part.content, end="", flush=True)
   