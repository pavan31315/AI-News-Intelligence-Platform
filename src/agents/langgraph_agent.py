from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.prebuilt import ToolNode, tools_condition

from src.llm.gemini_client import API_KEY
from src.agents.tools import search_news


# 1. Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=API_KEY
)


# 2. Register available tools with Gemini
tools = [search_news]

llm_with_tools = llm.bind_tools(tools)


# 3. Define the AI agent node
def agent_node(state: MessagesState):

    print("\nExecuting Gemini Agent...")

    response = llm_with_tools.invoke(state["messages"])

    if response.tool_calls:
        print("Gemini requested a tool:", [
            call["name"] for call in response.tool_calls
        ])
    else:
        print("Gemini generated a final response.")

    return {
        "messages": [response]
    }


# 4. Create the graph
builder = StateGraph(MessagesState)


# 5. Register nodes
builder.add_node("agent", agent_node)
builder.add_node("tools", ToolNode(tools))


# 6. Define workflow connections
builder.add_edge(START, "agent")

builder.add_conditional_edges(
    "agent",
    tools_condition
)

builder.add_edge("tools", "agent")


# 7. Compile the graph
news_agent_graph = builder.compile()


# 8. Public function to ask the agent questions
def ask_langgraph_agent(question: str):

    if not isinstance(question, str) or not question.strip():
        raise ValueError("Question cannot be empty.")

    result = news_agent_graph.invoke({
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    })

    return result["messages"][-1].content