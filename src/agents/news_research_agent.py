from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

from src.llm.gemini_client import API_KEY
from src.agents.tools import search_news


# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=API_KEY,
    temperature=0
)


# Give the agent access to its tools
tools = [
    search_news
]


# Create the AI agent
news_agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are an AI News Research Assistant.

    Your responsibilities:
    1. Understand the user's news-related question.
    2. Use the search_news tool when relevant news information
       is needed.
    3. Analyze the retrieved articles.
    4. Answer clearly using the retrieved information.
    5. Never invent facts that are not supported by the results.
    6. Mention the article titles and sources when relevant.

    If the search results do not contain enough information,
    clearly communicate that limitation.
    """
)


def ask_news_agent(question: str):

    response = news_agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    })

    return response["messages"][-1].content