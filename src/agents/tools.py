from langchain_core.tools import tool
from src.rag.retriever import retrieve_relevant_news


@tool
def search_news(query: str) -> str:
    """
    Search the news knowledge base for articles relevant
    to the user's question.
    """

    articles = retrieve_relevant_news(query, top_k=3)

    if not articles:
        return "No relevant news articles found."

    results = []

    for article in articles:
        result = f"""
Title: {article['title']}
Source: {article['source']}
Content: {article['text']}
Similarity Score: {article['similarity_score']:.4f}
"""
        results.append(result)

    return "\n".join(results)