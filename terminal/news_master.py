
import os
from config import load_google_llm, newsContext
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
import json

# Step 1: Define response schema
class NewsEnhanced(BaseModel):
    title: str = Field(..., description="Original title of the news")
    article: str = Field(..., description="Original article or description")
    ai_summary: str
    sentiment_analysis: str
    key_topics: list[str] = Field(..., description="3-5 extracted topics")
    credibility_assessment: str
    pidgin_version: str

parser = PydanticOutputParser(pydantic_object=NewsEnhanced)

# Step 2: Load LLM
llm = load_google_llm()

# Step 3: Ask user for country
query = input("Which country are you interested in getting news from? \n")
news_data = newsContext(query)

# Step 4: Build prompt template
prompt_template = PromptTemplate.from_template(
    """
You are an expert analyst. Given the following news article:

Title: {title}
Content: {article}

Generate the following:
- A 2-sentence AI summary
- Sentiment analysis (positive / negative / neutral)
- 3-5 key topics
- A credibility assessment
- Translate the summary into simple Cameroonian Pidgin English

Return in JSON format exactly as:

{{
    "title": "string",
    "article": "string",
    "ai_summary": "string",
    "sentiment_analysis": "string",
    "key_topics": ["topic1", "topic2"],
    "credibility_assessment": "string",
    "pidgin_version": "string"
}}
    """
)

# Step 5: Process each article
enhanced_news = []
articles = news_data.get("results", [])[:5]  # limit to 5 articles for testing

for art in articles:
    title = art.get("title", "")
    content = art.get("description", "") or art.get("content", "")

    if not title or not content:
        continue  # skip empty ones

    prompt = prompt_template.format(title=title, article=content)
    response = llm.invoke(prompt)

    try:
        parsed_response = parser.parse(response)
        data = parsed_response.dict()
        enhanced_news.append(data)

        # ✅ Print key results in terminal
        print("\n===============================")
        print(f"📰 Title: {data['title']}")
        print(f"📝 AI Summary: {data['ai_summary']}")
        print(f"😊 Sentiment: {data['sentiment_analysis']}")
        print(f"🔑 Key Topics: {', '.join(data['key_topics'])}")
        print(f"✅ Credibility: {data['credibility_assessment']}")
        print(f"🗣️ Pidgin Version: {data['pidgin_version']}")
        print("===============================\n")

    except Exception as e:
        print("⚠️ Parsing failed! Raw response:", response)
        print(f"Error: {e}")

# Step 6: Save results
# with open("enhanced_news.json", "w", encoding="utf-8") as f:
#     json.dump(enhanced_news, f, indent=4, ensure_ascii=False)

# print("🎉 All news saved to enhanced_news.json")

import os

filename = "enhanced_news.json"

# Load existing articles if the file exists
if os.path.exists(filename):
    with open(filename, "r", encoding="utf-8") as f:
        existing_news = json.load(f)
else:
    existing_news = []

# Append new enhanced news
existing_news.extend(enhanced_news)

# Save back to JSON
with open(filename, "w", encoding="utf-8") as f:
    json.dump(existing_news, f, indent=4, ensure_ascii=False)

print("🎉 All news saved to enhanced_news.json (appended to existing data)")



# --- Load the stored enhanced news ---
with open("enhanced_news.json", "r", encoding="utf-8") as f:
    enhanced_news = json.load(f)

print("\n🎯 You can now ask any question about the country based on the news articles.")
# print("Type 'exit' or 'quit' to stop.\n")

while True:
    question = input("❓ Ask a question: ")
    if question.lower() in ["exit", "quit"]:
        print("👋 Exiting Q&A session.")
        break

    # Build context from summaries
    context_text = "\n\n".join(
        [f"Title: {item['title']}\nSummary: {item['ai_summary']}\nKey Topics: {', '.join(item['key_topics'])}" 
         for item in enhanced_news]
    )

    # Build prompt
    qa_prompt = f"""
You are a knowledgeable news analyst. You have the following news summaries about {query}:

{context_text}

Answer the user's question based ONLY on the news provided above. 
Question: {question}
"""

    # Ask the LLM
    answer = llm.invoke(qa_prompt)
    print("\n💡 Answer:", answer)

