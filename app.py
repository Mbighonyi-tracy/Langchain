#step 1: IMPORTING LIBRARIES AND LOADING API KEYS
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


#streaming........

for part in llm.stream("please, with statistics, explain who is better, messi or ronaldo?"):
    print(part, end="", flush=True)