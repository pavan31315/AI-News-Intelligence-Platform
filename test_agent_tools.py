from src.agents.tools import search_news


query = "Which company develops Claude?"

print("\nSearching news using the agent tool...\n")

result = search_news.invoke({
    "query": query
})

print("Search Results:")
print(result)