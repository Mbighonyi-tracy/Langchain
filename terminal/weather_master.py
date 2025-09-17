from config import load_google_llm, weatherContext
from langchain_core.prompts import ChatPromptTemplate
# IMPORTED THE BRAIN AND THE WEATHER DATA (tool)
llm=load_google_llm()

city=input("Where are you curently at? ")
my_tool=weatherContext(city)

# print(f"MY LLM: {llm}")
# print(f"MY TOOL: {my_tool}")

messages=[
    ("system", "You are a weather master that answers user questions based on: {context}, i want you to advice user on what to wear, what to eat, how to prepare for the day, based on the context given, be flexible and always answer user's query, but only answer about waether queries of their ask and never go off topic. please your response should be presice and never more than 100 tokens")
]

chat_template=ChatPromptTemplate.from_messages(messages)
# USE THE TOOL AND THE BRAIN TO BUILD AN APPLICATION WITH
while True:
    user_input=input("User 👧: ")
    if user_input.lower() in ["exit", "quit", "q"]:
        print("Exiting the chat. Goodbye!")
        break
    messages.append(("human", user_input))
    prompt=chat_template.format_messages(
        context=my_tool
    )
    print("loading...")
    response=llm.invoke(prompt)
    messages.append(("ai", response))
    print(f"Weather Master 🤖: {response}")
    
   