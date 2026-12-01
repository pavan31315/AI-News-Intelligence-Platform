from src.graph.workflow import run_news_research


question = "Which company develops Claude and what is happening with it?"

print("\n========== AI NEWS LANGGRAPH WORKFLOW ==========\n")

result = run_news_research(question)


print("\n========== WORKFLOW RESULT ==========\n")

print("Question:", result["question"])

print("\nFinal Answer:")
print(result["answer"])

print("\nSources:")

for article in result["articles"]:
    print("-", article["title"])
    print("  Source:", article["source"])

print("\nWorkflow completed.")
