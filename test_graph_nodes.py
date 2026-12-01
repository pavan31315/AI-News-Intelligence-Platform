from src.graph.nodes import (
    search_news_node,
    analyze_news_node,
    generate_answer_node
)

state = {
    "question": "Which company develops Claude and what is happening with it?",
    "articles": [],
    "context": "",
    "answer": ""
}

print("\n========== LANGGRAPH NODE TEST ==========\n")

state.update(search_news_node(state))
state.update(analyze_news_node(state))
state.update(generate_answer_node(state))

print("\n========== FINAL RESULT ==========\n")
print(state["answer"])