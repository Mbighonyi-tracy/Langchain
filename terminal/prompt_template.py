from langchain import PromptTemplate
from config import load_google_llm

llm=load_google_llm()

prompt_template=PromptTemplate.from_template(
    # "please base on the topic: {topic}, explain the concept of the user as if he/she is 12"
    "Guven by book {title} and the {author} summarise it in clean cioncise manner "
    
)

#where should we accept this input

print("WELCOME TO MY LEARNING APP")
print("_"*50)

# recieve info from the user
user_title=input("please enter your favourite book title:")
user_author=input("enter the author of the book...:")
prompt=prompt_template.format(
    title=user_title,
    author=user_author
    
)

# print output to users

print("loading.......")
response=llm.invoke(prompt)
print(response)

for part in llm.stream(prompt):
     print(part, end="", flush=True)
   