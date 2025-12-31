import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, END

# Load Environment
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in .env")

# LLM (Gemini)
llm = ChatGoogleGenerativeAI(
    model="models/gemini-2.5-flash",
    google_api_key=GOOGLE_API_KEY,
    temperature=0.4
)

# State Definition
from typing import TypedDict

class AgentState(TypedDict):
    """
    Shared state across agents
    """
    query: str
    plan: str
    research: str
    final_answer: str

# Agents
def planner_agent(state: AgentState):
    prompt = f"""
    You are a planning agent.
    Break the user query into clear steps.

    User Query:
    {state['query']}
    """
    plan = llm.invoke(prompt).content
    state["plan"] = plan
    return state


def research_agent(state: AgentState):
    prompt = f"""
    You are a research agent.
    Use the plan below to gather information.

    Plan:
    {state['plan']}
    """
    research = llm.invoke(prompt).content
    state["research"] = research
    return state


def final_agent(state: AgentState):
    prompt = f"""
    You are a final answer agent.
    Create a clear, concise final response.

    Research:
    {state['research']}
    """
    final_answer = llm.invoke(prompt).content
    state["final_answer"] = final_answer
    return state


# LangGraph Workflow
workflow = StateGraph(AgentState)

workflow.add_node("planner", planner_agent)
workflow.add_node("researcher", research_agent)
workflow.add_node("final", final_agent)

workflow.set_entry_point("planner")

workflow.add_edge("planner", "researcher")
workflow.add_edge("researcher", "final")
workflow.add_edge("final", END)

app = workflow.compile()

# Run (Chat Loop)
if __name__ == "__main__":
    print("\n Multi-Agent AI System (LangGraph + Gemini)")
    print("Type 'exit' or 'quit' to stop.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("\n Goodbye! See you soon.")
            break

        result = app.invoke({
            "query": user_input
        })

        print("\n PLAN:\n", result["plan"])
        print("\n RESEARCH:\n", result["research"])
        print("\n FINAL ANSWER:\n", result["final_answer"])
        print("\n" + "-" * 60 + "\n")
