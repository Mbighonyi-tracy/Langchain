# #part one
# from config import  load_google_llm
# llm=load_google_llm()
# print(f"my llm model is:{llm}")

# #how to use the llm
# response=llm.invoke("who is the goat of football? in less than 20 words")
# print(f"my response is :{response}")

# #prompt=> "programming language for llms"





#part two using load_google_chat_model 
from config import  load_google_chat_model

llm=load_google_chat_model()
print(f"my llm model is:{llm}")

#how to use the llm
response=llm.invoke("who is the goat of football? in less than 20 words")
print(f"my response is :{response}")


#prompt=> "programming language for llms"