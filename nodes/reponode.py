from langgraph.graph import StateGraph
from langchain.messages import SystemMessage,HumanMessage
from blueprint import GraphState
from llmmodel import model,modell

REPO_PROMPT = (
    "You are a senior software engineer. "
    "Design a clean, production-ready repository folder structure "
    "for the given project."
)


def repo_node(state: GraphState) -> GraphState:
    messages = [
        SystemMessage(content=REPO_PROMPT),
         HumanMessage(content=f"""
                      Project specification:
                      {state['specification']}

                      Tasks:
                      {state['tasks']}
"""
)
    ]
    
    response = modell.invoke(messages)
    state["repo_structure"] = response.dict() 
    return state



