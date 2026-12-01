from src.agents.langgraph_agent import ask_langgraph_agent


questions = [
    "Which company develops Claude and what is happening with it?",
    "What are the latest technology news stories in our database?"
]


for question in questions:

    print("\n" + "=" * 60)
    print("USER QUESTION:")
    print(question)

    print("\nAGENT RESPONSE:")

    answer = ask_langgraph_agent(question)

    if isinstance(answer, list):
        for block in answer:
            if block.get("type") == "text":
                print(block["text"])
    else:
        print(answer)

    print("=" * 60)