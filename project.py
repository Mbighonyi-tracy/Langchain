#step 1: IMPORTING LIBRARIES AND LOADING API KEYS
import datetime
import os
from dotenv import load_dotenv, find_dotenv
#import oue LLM
from langchain_google_genai import GoogleGenerativeAI

load_dotenv(find_dotenv())
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

print("API Keys loaded successfully.")
print(f"OpenAI API Key: {OPENAI_API_KEY}")
print(f"Google API Key: {GOOGLE_API_KEY}")
print(f"GROQ API Key: {GROQ_API_KEY}")

#step 2 : CONECTING LLM
llm = GoogleGenerativeAI(model="gemini-2.5-pro", temperature=0.7, api_key=GOOGLE_API_KEY)
res=llm.invoke("signed a balled of langchain")
print(f"Response: {res}")

# WRITE A SIMPLE PROJECT CALLED DAILLY JURNAL
#mood and the event of the day: so aai will give you a reflection and what we need to do to improve our day
#they are going to br stories in a text form

def daily_journal():
    #project need
    print("welcome to dialy journal App😍")
    print("_"*50)
    #get input fron the user
    mood=input("what happened today? \n")
    event=input("how was your mood today? \n")
    
    prompt=f"help me reflect on my day. Today, {mood}. i felt {event}. provide a brief reflection and say how i can improve my tomorrow"
    
    print("Reflection from AI...")
    print("_"*50)
    for part in llm.stream(prompt):
        print(part, end="", flush=True)
    with open("daily_journal.txt", "a") as f:
        f.write(f"\n{datetime.date.today()}\n")
        f.write(f"\nDay reflection:\nMood: {mood}\nEvent: {event}\n")
        f.write("AI Reflection:\n")
        for part in llm.stream(prompt):
            f.write(part)
        
        f.write("\n"+"_"*50+"\n")

# CALL YOUR FUNCTION
daily_journal()
