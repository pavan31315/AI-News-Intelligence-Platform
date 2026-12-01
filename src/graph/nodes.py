from src.graph.state import NewsResearchState
from src.rag.retriever import retrieve_relevant_news
from src.llm.gemini_client import generate_response


def search_news_node(state: NewsResearchState):

    print("\nExecuting Search News Node...")

    try:
        articles = retrieve_relevant_news(
            query=state["question"],
            top_k=3
        )

        print("Articles retrieved:", len(articles))

        return {
            "articles": articles,
            "error": ""
        }

    except Exception as error:
        print("Search failed:", error)

        return {
            "articles": [],
            "error": str(error)
        }


def analyze_news_node(state: NewsResearchState):

    print("\nExecuting Analysis Node...")

    context = ""

    for article in state["articles"]:
        context += f"""
Title: {article['title']}
Source: {article['source']}
Content: {article['text']}
Similarity: {article['similarity_score']:.4f}
"""

    print("Article context prepared successfully.")

    return {
        "context": context
    }


def generate_answer_node(state: NewsResearchState):

    print("\nExecuting Answer Node...")

    prompt = f"""
You are an AI News Research Assistant.

Answer the user's question using ONLY the news context below.

Do not invent facts or unsupported information.

NEWS CONTEXT:
{state["context"]}

USER QUESTION:
{state["question"]}

Provide a clear and concise answer.
Mention relevant article sources.
"""

    answer = generate_response(prompt)

    print("Answer generated successfully.")

    return {
        "answer": answer
    }


def fallback_answer_node(state: NewsResearchState):

    print("\nExecuting Fallback Answer Node...")

    if state.get("error"):
        answer = (
            "The news search could not be completed. "
            "Please try again later."
        )
    else:
        answer = (
            "I could not find relevant news articles "
            "in the available knowledge base."
        )

    return {
        "answer": answer
    }
