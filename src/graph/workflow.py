from langgraph.graph import StateGraph, START, END

from src.graph.state import NewsResearchState

from src.graph.nodes import (
    search_news_node,
    analyze_news_node,
    generate_answer_node,
    fallback_answer_node
)


def route_after_search(state: NewsResearchState):

    if state.get("articles"):
        return "analyze_news"

    return "fallback_answer"


# Create the graph
builder = StateGraph(NewsResearchState)


# Register workflow nodes
builder.add_node("search_news", search_news_node)
builder.add_node("analyze_news", analyze_news_node)
builder.add_node("generate_answer", generate_answer_node)
builder.add_node("fallback_answer", fallback_answer_node)


# Define workflow connections
builder.add_edge(START, "search_news")

builder.add_conditional_edges(
    "search_news",
    route_after_search,
    {
        "analyze_news": "analyze_news",
        "fallback_answer": "fallback_answer"
    }
)

builder.add_edge("analyze_news", "generate_answer")

builder.add_edge("generate_answer", END)

builder.add_edge("fallback_answer", END)


# Compile the workflow
news_research_graph = builder.compile()


# Public function to execute the workflow
def run_news_research(question: str):

    if not isinstance(question, str) or not question.strip():
        raise ValueError("Question cannot be empty.")

    initial_state = {
        "question": question,
        "articles": [],
        "context": "",
        "answer": "",
        "error": ""
    }

    result = news_research_graph.invoke(initial_state)

    return result
