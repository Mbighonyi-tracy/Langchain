from config import load_google_llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

#one runnable
#Why -> it receive a prompt and send out output

llm= load_google_llm()
chat_template=ChatPromptTemplate.from_messages([
    ("system", "you are a football analyst, your work is to answer users {question} and straight forward answer"),
    ("user", "Tell me more about {player} playing for {club}")
     
 ])

player_input=input("enter your favourite player: ")
question_input=input(f"what do you want to know about: {player_input}" )
club_input=input(f"enter {player_input} club : ")

parser = StrOutputParser()

chain=chat_template | llm | parser

output=chain.invoke({
    "question": question_input,
    "player": player_input,
    "club": club_input
})
print("the output is:", output)

