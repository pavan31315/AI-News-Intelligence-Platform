from src.graph.state import NewsResearchState


initial_state: NewsResearchState = {
    "question": "What is happening with Anthropic?",
    "articles": [],
    "answer": ""
}

print("LangGraph State Test")
print("--------------------")

print("Question:", initial_state["question"])
print("Articles:", initial_state["articles"])
print("Answer:", initial_state["answer"])

print("\nState created successfully!")