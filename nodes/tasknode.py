from langgraph.graph import StateGraph
from langchain.messages import SystemMessage,HumanMessage
from blueprint import GraphState
from llmmodel import model
TASK_PROMPT = (
    "You are a senior software engineer. "
    "Create a clear, ordered list of development tasks "
    "needed to build the project."
)

def task_node(state: GraphState) -> GraphState:
    messages = [
        SystemMessage(content=TASK_PROMPT),
        HumanMessage(content=state["specification"])
    ]

    response = model.invoke(messages)

    state["tasks"] = [{"structure": response.content}]

    
    

    return state