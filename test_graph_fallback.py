from unittest.mock import patch

from src.graph.workflow import news_research_graph

state = {
    "question": "Test fallback routing",
    "articles": [],
    "context": "",
    "answer": "",
    "error": ""
}

with patch(
    "src.graph.nodes.retrieve_relevant_news",
    return_value=[]
):
    result = news_research_graph.invoke(state)

print("Retrieved articles:", len(result["articles"]))
print("Final answer:", result["answer"])

assert len(result["articles"]) == 0
assert "could not find relevant news" in result["answer"].lower()

print("\nFallback test passed!")