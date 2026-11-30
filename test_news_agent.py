from src.agents.news_research_agent import ask_news_agent


question = "Which company develops Claude and what is happening with it?"

print("\nStarting AI News Research Agent...\n")

answer = ask_news_agent(question)

print("Agent Answer:")
print(answer)