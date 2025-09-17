from langchain_community.document_loaders import PyPDFLoader,TextLoader
from pprint import pprint
from config import load_embeddings
from langchain.text_splitter import CharacterTextSplitter
# importing the vector stores
from langchain_community.vectorstores import FAISS, Chroma


embeddings=load_embeddings()

loader=PyPDFLoader('./data/cameroon_history.pdf')
# text_loader=TextLoader('./data/ai.txt')
final_load=loader.load()
# print(f"My final data is: {final_load}")


# LOADED THE FIRST DOCUMENT
# print(f"my first document is: {final_load[0].page_content}")
print(f"my first document is: {final_load}")


# STEP 2: chunking/splitting
text_splitter=CharacterTextSplitter(
    separator="\n\n",
    chunk_size=1000,
    chunk_overlap=200,
    length_function=len,
    is_separator_regex=False
) 

## SPLIT TEXT   

## python compenhension to get the text only
# WHEN YOU WANT TO USE THE CREATE DOCUMENT METHOD INSTEAD OF THE SPLIT DOCUMENTS METHOD
page_contents = [doc.page_content for doc in final_load]
text1 = text_splitter.create_documents(page_contents)

# to get metadata use split do document and not create documents method
text = text_splitter.split_documents(final_load)

chunk1 = text[0]
print(chunk1)


# STEP 3
#EMBEDDINGS AND VECTOR STORE
vector_db=Chroma.from_documents(text,embeddings, persist_directory="./chroma_db")
print("Done storing into the vectore= db")
prompt="Who was the first president of camerron"
response= vector_db.similarity_search(prompt)
print(f"RESPONSE IS: {response}")


# question="when did cameroon get their independence"
