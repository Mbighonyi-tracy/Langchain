
# from config import load_google_llm
# from langchain_core.output_parsers import StrOutputParser
# from langchain_core.prompts import promptTemplate

# parser=StrOutputParser()


# llm=load_google_llm()


# prompt_Template = promptTemplate.from_template(
# """Tell me a joke about {topic} in less than 20 words"""
    
# )

# prompt=prompt_Template.format(
#     topic="chicken"
# )

# response=llm.invoke(prompt)

# formated_output=parser.parse(response)

# print(f"response is: {response}")
# print("formated output is: {formated_output}")

# print(f"my llm is: {llm}")


##formatted response

# from config import load_google_llm
# from langchain_core.output_parsers import  JsonOutputParser
# # from langchain_core.prompts import promptTemplate

# parser=JsonOutputParser()


# llm=load_google_llm()

# prompt= """
# please you are now acting as a professional football analyst, for a given fooball {payer_name},
# provide info in the following JSON format

# {
# "name":"messi",
#  "age":"35",
#  "position":"forward"

# }
# for example: leonel messi
# the image url should be fetched from real sites like pixels or unsplash
# """


# response=llm.invoke(prompt)
# formated_response=parser.parse(response)
# print(f"not well response is: {response}")
# print(f"the formatted response is: {formated_response}" )


##formatted response using prompt template

from config import load_google_llm
from langchain_core.output_parsers import  JsonOutputParser
from langchain_core.prompts import PromptTemplate

parser=JsonOutputParser()


llm=load_google_llm()

prompt_template=PromptTemplate.from_template(
    
"""please you are now acting as a professional football analyst, for a given fooball {player},
provide info in the following JSON format.

{{
"name":"messi",
 "age":"35",
 "position":"forward"

}} 

for example: leonel messi
the image url should be fetched from real sites like pixels or unsplash
"""
)

player_name=input("please enter a player name:")
prompt=prompt_template.format(
    player=player_name,
)


response=llm.invoke(prompt)
formated_response=parser.parse(response)

print(f"not well response is: {response}")
print(f"the formatted response is: {formated_response}" )


