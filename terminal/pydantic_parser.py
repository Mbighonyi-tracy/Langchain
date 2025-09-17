from typing import List
from config import load_google_llm
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from langchain_core.prompts import PromptTemplate

llm=load_google_llm()

print("llm loaded.........")

#Force llm to give output in a specific format
#SETTING OBJECT
class person(BaseModel):
    name:str=Field(description="full names here")
    age:str=Field(description="age in years")
    description:str=Field(description="a short description about the person")
    albums:List[str]=Field(description="full names here")
    
#DONE WITH OUR TYPES 
#using the object

parser=PydanticOutputParser(pydantic_object=person)

prompt_template=PromptTemplate.from_template(
    """
Base on the nickname of your favourite artist {artist}, give me the real name and 
the age in the following JSON format:

{{
    "name":string
    "age":init
    "description":string
    "albums": Array of strings
}}

"""   
    )

#YOU FAVOURITE ARTIST HERE

fav_ratist=input("please enter the nickname of your favourite artist..:")

prompt=prompt_template.format(
    artist=fav_ratist
)

response=llm.invoke(prompt)
print("response is:", response)
try:
    parsed_result = parser.parse(response)
    print("THE PARSED RESULTNIS:", parsed_result)
    print("THE PARSED RESULTNIS name is:", parsed_result.name)
except Exception as e:
    print("parsing failed! Raw response:", response)
    print("Error:", e)
    
