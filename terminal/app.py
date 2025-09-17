import streamlit as st
import os
from config.setting import load_google_llm, newsContext
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
import json

# --- Step 1: Define response schema ---
class NewsEnhanced(BaseModel):
    title: str = Field(..., description="Original title of the news")
    article: str = Field(..., description="Original article or description")
    ai_summary: str
    sentiment_analysis: str
    key_topics: list[str] = Field(..., description="3-5 extracted topics")
    credibility_assessment: str
    pidgin_version: str

parser = PydanticOutputParser(pydantic_object=NewsEnhanced)

# --- Step 2: Load LLM (using Streamlit's cache to avoid reloading) ---
@st.cache_resource
def get_llm():
    return load_google_llm()

llm = get_llm()

# --- Streamlit App Layout ---
st.set_page_config(page_title="News Analyst 🌍📰", layout="wide")
st.title("News Analyst powered by LLM 🌍📰")
st.markdown("Enter a country, and I'll fetch news, summarize it, analyze sentiment, and more!")

# --- User Input for Country ---
query = st.text_input("Which country are you interested in getting news from?", "Cameroon")

# --- Process News Button ---
if st.button("Get & Analyze News"):
    if query:
        st.info(f"Fetching news for {query} and performing analysis. This might take a moment...")
        
        news_data = newsContext(query)
        
        if not news_data or not news_data.get("results"):
            st.warning(f"Could not retrieve news for {query}. Please try another country or check the source.")
        else:
            # --- Step 4: Build prompt template ---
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

            # --- Step 5: Process each article ---
            enhanced_news = []
            articles_to_process = news_data.get("results", [])[:5]  # limit to 5 articles
            
            progress_bar = st.progress(0)
            status_text = st.empty()

            for i, art in enumerate(articles_to_process):
                title = art.get("title", "")
                content = art.get("description", "") or art.get("content", "")

                if not title or not content:
                    continue

                status_text.text(f"Processing article {i+1}/{len(articles_to_process)}: {title}")
                progress_bar.progress((i + 1) / len(articles_to_process))

                prompt = prompt_template.format(title=title, article=content)
                
                try:
                    response = llm.invoke(prompt)
                    parsed_response = parser.parse(response)
                    data = parsed_response.dict()
                    enhanced_news.append(data)
                except Exception as e:
                    st.error(f"⚠️ Parsing failed for article: {title}. Error: {e}")
                    st.json({"raw_response": response}) # Display raw response for debugging

            progress_bar.empty()
            status_text.empty()

            if enhanced_news:
                st.success(f"Analysis complete for {len(enhanced_news)} articles!")
                st.subheader("Analyzed News Articles:")

                for data in enhanced_news:
                    with st.expander(f"📰 {data['title']}"):
                        st.write(f"**Original Article:** {data['article']}")
                        st.markdown("---")
                        st.write(f"**📝 AI Summary:** {data['ai_summary']}")
                        st.write(f"**😊 Sentiment Analysis:** {data['sentiment_analysis']}")
                        st.write(f"**🔑 Key Topics:** {', '.join(data['key_topics'])}")
                        st.write(f"**✅ Credibility Assessment:** {data['credibility_assessment']}")
                        st.write(f"**🗣️ Pidgin Version:** {data['pidgin_version']}")
                        st.markdown("---")
            else:
                st.warning("No articles were successfully analyzed.")

            # --- Q&A Section (after news analysis) ---
            if enhanced_news:
                st.markdown("---")
                st.subheader("Ask a Question about the News")
                st.write("You can now ask questions based on the analyzed news articles for " + query + ".")

                # Store enhanced_news in session state for Q&A persistence
                st.session_state['enhanced_news'] = enhanced_news
                st.session_state['current_country'] = query

    else:
        st.warning("Please enter a country to get news.")

# --- Persistent Q&A Section ---
if 'enhanced_news' in st.session_state and st.session_state['current_country'] == query:
    question = st.text_input("❓ Your Question:", key="qa_input")
    if st.button("Get Answer", key="qa_button"):
        if question:
            # Build context from summaries
            context_text = "\n\n".join(
                [f"Title: {item['title']}\nSummary: {item['ai_summary']}\nKey Topics: {', '.join(item['key_topics'])}" 
                 for item in st.session_state['enhanced_news']]
            )

            # Build prompt
            qa_prompt = f"""
You are a knowledgeable news analyst. You have the following news summaries about {st.session_state['current_country']}:

{context_text}

Answer the user's question based ONLY on the news provided above. 
Question: {question}
"""
            with st.spinner("Getting your answer..."):
                answer = llm.invoke(qa_prompt)
            st.success("Here's your answer:")
            st.info(answer)
        else:
            st.warning("Please enter a question.")
else:
    if 'current_country' in st.session_state and st.session_state['current_country'] != query:
        st.info("Please click 'Get & Analyze News' again to refresh the Q&A context for the new country.")
    elif 'enhanced_news' not in st.session_state:
        st.info("Analyze some news first to enable the Q&A section.")