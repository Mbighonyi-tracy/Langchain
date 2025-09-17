from openai import embeddings
import requests
from pprint import pprint
import os
from dotenv import load_dotenv

from langchain_google_genai import GoogleGenerativeAIEmbeddings


def environmental_variables():
    import os
    from dotenv import load_dotenv, find_dotenv

    load_dotenv(find_dotenv())
    GOOGLE_API_KEY=os.getenv("GOOGLE_API_KEY")
    OPENAI_API_KEY= os.getenv("OPENAI_API_KEY")
    GROQ_API_KEY= os.getenv("GROQ_API_KEY")
    print("My API key loading")
    print( GOOGLE_API_KEY, OPENAI_API_KEY, GROQ_API_KEY)
    
    
    #load google llm
def load_google_llm():
    from langchain_google_genai import GoogleGenerativeAI
    #loading our keys
    environmental_variables()
    google_llm=GoogleGenerativeAI(
        #pass our configuraation here
        model="gemini-2.5-flash",
        temperature=0.9
        
    )
    return google_llm


def load_google_chat_model():
    from langchain_google_genai import ChatGoogleGenerativeAI
    #loading our keys
    environmental_variables()
    google_chat_model=ChatGoogleGenerativeAI(
        #pass our configuraation here
        model="gemini-2.5-flash",
        temperature=0.9
        
    )
    return google_chat_model

        
    
# LOADING DATA FROM AN EXTERNAL MODEL
   #CONFIGURE WEATHER API ENDPOINTS
   
class WeatherAPILoader:
    # Create a constructor function
    def __init__(self, city, api_key):
        # initialise our  properties
        self.city = city
        self.api_key = api_key
    # Create a method that load the data and the data is life data
    def load(self):
        #we need to pass information in our url
        # api key
        url=f"https://api.openweathermap.org/data/2.5/weather?q={self.city}&appid={self.api_key}&units=metric"

        #make a request and store it to a response
        # json==dictionary in python
        response=requests.get(url).json()
        return response
    

# WRITE A FUNCTION THAT CAN BE USED ANY WHERE IN THE APP
def weatherContext(city):
# initialise or create an instant of our class
    environmental_variables()
    weatherData=WeatherAPILoader(city="Bambili", api_key= os.getenv("WEATHER_API_KEY"))    


    response=weatherData.load()
    pprint(response) # PRINT DATA IN A FORMATED MANNER
    return response


# weatherContext(city="Bambili")


#RAG
def load_embeddings():
    environmental_variables()
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",  # Correct model name
        google_api_key=os.getenv("GOOGLE_API_KEY"),
    )
    # Sample texts for embedding
    sample_texts = [
        "the weather is beautiful today.",
        "it is a sunny and pleasant day outside.",
        "i love programming in python.",
        "machine learning is fascinating."
    ]

    print("Generating embeddings for sample text...")
    print("_" * 50)

    # Call embed_documents on the embeddings object
    embeddings_docs = embeddings.embed_documents(sample_texts)
    print(embeddings_docs)
    # return embeddings_docs
    return embeddings
    


## LANGCHAIN EXERCISE

class newsAPILoader:
    # Create a constructor function
    def __init__(self, country, language, api_key):
        # initialise our  properties
        self.country=country
        self.language=language
        self.api_key = api_key
    # Create a method that load the data and the data is life data
    def load(self):
        #we need to pass information in our url
        # api key
        url=f"https://newsdata.io/api/1/news?apikey={self.api_key}&q={self.country}&language={self.language}"

        #make a request and store it to a response
        # json==dictionary in python
        response=requests.get(url).json()
        return response
    
    

def newsContext(country):
    environmental_variables()

    newsData=newsAPILoader(country=country, language="en", api_key= os.getenv("NEWS_API_KEY") ) 


    response=newsData.load()
    pprint(response) # PRINT DATA IN A FORMATED MANNER
    return response


# newsContext(country="Cameroon")

