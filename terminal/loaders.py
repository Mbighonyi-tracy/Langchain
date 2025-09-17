# ##LOADING DATA FROM EXTERNAL SOURCES
# ##FOR PDF
# from langchain_community.document_loaders import PyPDFLoader
# loader=PyPDFLoader('./data/ai.pdf')
# load_data=loader.load()
# print(f"my loaded data is: {load_data}")

#FOR TXT
# from langchain_community.document_loaders import TextLoader
# text_loader=TextLoader('./data/ai.txt')
# final_text=text_loader.load()
# print("My final text is: ", final_text)


#EXERCISE TO CREATE A CHAT BOARD
from langchain_community.document_loaders import TextLoader
from langchain_core.prompts import PromptTemplate

from config import load_google_chat_model
from config import load_google_llm
chat_model=load_google_chat_model()
llm=load_google_llm()

text_loader=TextLoader('./data/ai.txt')
final_text=text_loader.load()
print("My final text is: ", final_text)


prompt_template= PromptTemplate.from_template(
    "you are a helpfull assistant and you play the roll of a personal tutor from data in {context}."
    
)

prompt=prompt_template.format()(
    context=final_text
)


messages=[
    ('sytem', "you are a helpfull assistance to help users with user answers"),
    ("user", prompt)
]
while True:
    user_input = input("Ask any question about ai: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting chat.........")
        break

    #messages.append(("user", user_input))
    response = chat_model.invoke(messages)
    
    print(f"AI: {response}")
    #messages.append(("assistant", response.content))