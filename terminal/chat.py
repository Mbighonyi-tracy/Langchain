# from config import load_google_chat_model

# chat_model=load_google_chat_model()
# print(f"my chat model is: {chat_model}")

# #how to use the chat model

# messages=[
#     ("system", "you are a helpfull assistant that translates english to french"),
#     ("user", "translate the following english text to french: 'it feels good to be a girl in the tech industry' ")
# ]

# response=chat_model.invoke(messages)
# print(f"my chat response is: {response}")




#STREAMING
#task: we want to stream this response
from config import load_google_chat_model

chat_model=load_google_chat_model()
print(f"my chat model is: {chat_model}")

#how to use the chat model

messages=[
    ("system", "you are a helpfull assistant and you want to play the role of a football analyst"),
    ("user", "which country won the first ever football world cup ")
]

response=chat_model.invoke(messages)

for part in chat_model.stream("who won the balln dor 2002?, it should atleast 100 words"):
    print(part.content, end="", flush=True)
print(f"my chat response is: {response.content}")
    
