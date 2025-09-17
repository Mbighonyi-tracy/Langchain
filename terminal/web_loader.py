from langchain_community.document_loaders import WebBaseLoader

urls_data=[
    "https://en.wikipedia.org/wiki/Artificial_intelligence",
    "https://en.wikipedia.org/wiki/Machine_learning", 
    "https://en.wikipedia.org/wiki/Deep_learning",
    "https://en.wikipedia.org/wiki/Generative_AI"  
    
]

loader=WebBaseLoader(urls_data)
docs=loader.load()

# Load over the data

for page in docs:
    print(f"SCRAPE CONTENT FOR {page.metadata} IS: ", page.page_content[:300], "\n\n")
    print("="*50)