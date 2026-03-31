from langgraph.graph import StateGraph
from langchain.messages import SystemMessage,HumanMessage
from blueprint import GraphState
from llmmodel import model
import os


def file_writer_node(state: GraphState) -> GraphState:
    files = state["build_repo"]
    base_path = "./output_project"

    for file_path, content in files.items():
        full_path = os.path.join(base_path, file_path)

        
        os.makedirs(os.path.dirname(full_path), exist_ok=True)

        
        if file_path.endswith("/") or os.path.isdir(full_path):
            continue

        with open(full_path, "w") as f:
            f.write(content)

    print(f"Created {len(files)} files in {base_path}")
    return state
