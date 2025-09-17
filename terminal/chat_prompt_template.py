from langchain_core.prompts import ChatPromptTemplate
from config import load_google_chat_model
chat_model=load_google_chat_model()

#.form_template

chart_prompts=ChatPromptTemplate.from_messages([
    ("system", "you are an {expert} in {domain} please break down any question the user is going to ask you in a clear and cionsice manner with real world apoligies"),
    ("user", "please {expert} help me with my questions"),
    ("ai","sure {name}, i can do just that"),
    ("user", "{user_input}")
    
])

prompt=chart_prompts.format_messages(
    expert="gen ai engineer",
    domain="artificialnintelligence",
    name="Tracy",
    user_input="please explain transformers to me, as if i was a 5 years old child and it should not more than 300 words"
)
print("loading.......")
response=chat_model.invoke(prompt)
for part in chat_model.stream(prompt):
     print(part, end="", flush=True)
print(response)
     
   